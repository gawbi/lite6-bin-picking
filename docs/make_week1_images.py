"""Pictures for the week-1 slides of the research note, cut from last week's captures (2026-11-05~06).

Sources stay where last week's tests wrote them; this only crops, pairs and labels them:
    ~/Simulation/report_captures/*.png, *.mp4         full-screen captures of the Isaac Sim window
    ~/Simulation/robots/lite6/tests/euler_captures/   viewport captures from lite6_euler_compare.py
Run with the docs venv (needs ffmpeg on PATH):
    ~/lite6_project/.venv_docs/bin/python make_week1_images.py
"""

import subprocess
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

CAPTURES = Path.home() / "Simulation" / "report_captures"
EULER = Path.home() / "Simulation" / "robots" / "lite6" / "tests" / "euler_captures"
OUT = Path(__file__).resolve().parent / "research_note_images"
FONT = "/usr/share/fonts/truetype/nanum/NanumGothic.ttf"
VIEWPORT = (50, 56, 1000, 584)  # Isaac Sim viewport inside the 1440x900 screen captures


def video_frame(name, second):
    png = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", str(second), "-i", str(CAPTURES / name),
                          "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True, check=True)
    return Image.open(BytesIO(png.stdout)).convert("RGB")


def label(img, text, size=26):
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(FONT, size)
    box = draw.textbbox((14, 10), text, font=font)
    draw.rectangle((0, 0, max(box[2] + 8, 180), box[3] + 6), fill=(255, 255, 255))  # hides the viewport buttons
    draw.text((14, 10), text, fill=(30, 30, 30), font=font)
    return img


def row(images, gap=6):
    w, h = images[0].size
    sheet = Image.new("RGB", (len(images) * w + (len(images) - 1) * gap, h), (255, 255, 255))
    for i, im in enumerate(images):
        sheet.paste(im, (i * (w + gap), 0))
    return sheet


def column(images, gap=6):
    w, h = images[0].size
    sheet = Image.new("RGB", (w, len(images) * h + (len(images) - 1) * gap), (255, 255, 255))
    for i, im in enumerate(images):
        sheet.paste(im, (0, i * (h + gap)))
    return sheet


def robot_crop(img, x0=230, x1=830):
    """The robot stands in the middle of the viewport; the rest is empty floor. The label covers the overlay buttons."""
    left, top, right, bottom = VIEWPORT
    return img.crop((left + x0, top, left + x1, bottom))


def euler(name, box=(170, 30, 810, 555)):  # 30: viewport toolbar
    return Image.open(EULER / f"{name}.png").convert("RGB").crop(box)


OUT.mkdir(parents=True, exist_ok=True)

# Slide: install + joint control. Left: the saved USD reopened, right: the ready pose the joint tests start from.
row([label(robot_crop(Image.open(CAPTURES / "lite6_closeup.png").convert("RGB")), "URDF → USD 변환 결과"),
     label(robot_crop(Image.open(CAPTURES / "lite6_gui_final.png").convert("RGB")), "준비 자세 (joint 제어 시작점)")]
    ).save(OUT / "week1_lite6.png")

# Slide: self-collision. Frames of the self-collision-on ROS 2 run: folded home, then joint2=0.5 commanded into the base.
row([label(robot_crop(video_frame("lite6_ros2_selfcol.mp4", 20)), "접힌 자세"),
     label(robot_crop(video_frame("lite6_ros2_selfcol.mp4", 27)), "joint2 0.5rad 명령: 그리퍼가 베이스에 닿음")]
    ).save(OUT / "week1_selfcol.png")

# Slide: Euler settings. Same input (180, 30, 45) under both settings, then the yaw sweep at roll 180, pitch 30.
row([label(euler("single_r180_p30_y45_extrinsic"), "extrinsic (xyz): world 축 기준"),
     label(euler("single_r180_p30_y45_intrinsic"), "intrinsic (XYZ): 끝단 축 기준")]).save(OUT / "week1_euler_pair.png")
# the sweep crops to the wrist and its axes: the point is where the blue (tool z) axis points
column([row([label(euler(f"sweep_r180_p30_y{yaw}_{setting}", (380, 150, 820, 530)), f"{setting}, yaw {yaw}°", 34)
             for yaw in (0, 20, 40, 60)])
        for setting in ("extrinsic", "intrinsic")]).save(OUT / "week1_euler_sweep.png")

for name in ("week1_lite6", "week1_selfcol", "week1_euler_pair", "week1_euler_sweep"):
    size = Image.open(OUT / f"{name}.png").size
    assert size[0] > 900 and size[1] > 400, (name, size)
    print(name, size)
