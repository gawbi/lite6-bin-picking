"""Pictures for the 11/16~11/22 research note (261123_KGB.pptx): the bin-picking flow chart and two code pictures.

    ~/lite6_project/.venv_docs/bin/python make_week2_images.py      (needs graphviz `dot` on PATH)
"""

import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

PROJECT = Path(__file__).resolve().parent.parent
OUT = PROJECT / "docs" / "research_note_images"
FONT = "NanumGothic"
MONO = "/usr/share/fonts/truetype/nanum/NanumGothicCoding.ttf"

DONE = 'fillcolor="#dcefdc", color="#2e7d32"'
CAMERA = 'fillcolor="#ffe0b2", color="#e65100", penwidth=3, fontname="NanumGothic Bold"'
TODO = 'fillcolor="#eeeeee", color="#9e9e9e"'

FLOW = f"""
digraph G {{
  graph [rankdir=TB, nodesep=0.25, ranksep=0.22, fontname="{FONT}", bgcolor=white, pad=0.2];
  node  [shape=box, style="rounded,filled", fontname="{FONT}", fontsize=12, width=3.6, margin="0.12,0.06"];
  edge  [fontname="{FONT}", fontsize=11, arrowsize=0.7];

  start [label="시작\\n크레이트 안에 부품이 쌓여 있음", fillcolor=white, color="#555555"];
  home  [label="로봇 대기 자세\\n(카메라 시야 밖)", {DONE}];
  cam   [label="카메라 촬영 (RGB + Depth)\\nIsaac Sim 카메라 -> ROS 2 토픽", {CAMERA}];
  seg   [label="Instance segmentation\\n부품마다 mask (N개)", {TODO}];
  pc    [label="mask 안의 point cloud만 추출", {TODO}];
  pose  [label="6D pose 추정 (N × 6DOF)\\nCAD 기반", {TODO}];
  post  [label="후처리\\nICP 보정, 타당성 검사, pick 순서", {TODO}];
  tf    [label="카메라 좌표 -> 로봇 좌표\\n(hand-eye calibration)", {TODO}];
  grasp [label="Grasp 선택\\n(CAD로 미리 만든 grasp)", {TODO}];
  move  [label="MoveIt 2 경로 계획\\nPre-grip -> Grip 위치로 이동", {DONE}];
  close [label="그리퍼 닫기 -> 들어 올리기", {TODO}];
  place [label="Drop 위치로 이동 -> 그리퍼 열기\\n(내려놓는 방식은 아직 미정)", {TODO}];
  d1    [label="남은 후보가 있고\\n실패가 없나?", shape=diamond, style=filled, fillcolor=white, width=2.4, margin=0.02];
  d2    [label="크레이트가\\n비었나?", shape=diamond, style=filled, fillcolor=white, width=1.8, margin=0.02];
  end   [label="종료", fillcolor=white, color="#555555", width=1.2];

  start -> home -> cam -> seg -> pc -> pose -> post -> tf -> grasp -> move -> close -> place -> d1;
  d1 -> grasp [label=" 예: 다음 부품\\n (다시 찍지 않음)", constraint=false];
  d1 -> d2 [label=" 아니오"];
  d2 -> end [label=" 예"];
  d2 -> cam [label=" 아니오: 다시 촬영", color="#e65100", fontcolor="#e65100", penwidth=2, constraint=false];
}}
"""

LEGEND = [("#dcefdc", "#2e7d32", "시뮬레이션에서 동작 확인 (MoveIt 2 EE pose 이동)"),
          ("#ffe0b2", "#e65100", "이번에 넣을 단계: 카메라 촬영"),
          ("#eeeeee", "#9e9e9e", "아직 안 함 (비전, 좌표 변환, 그리퍼 개폐)")]


def flow_chart():
    png = subprocess.run(["dot", "-Tpng", "-Gdpi=170"], input=FLOW.encode(), capture_output=True, check=True).stdout
    path = OUT / "binpick_flow_raw.png"
    path.write_bytes(png)
    chart = Image.open(path).convert("RGB")
    font = ImageFont.truetype("/usr/share/fonts/truetype/nanum/NanumGothic.ttf", 30)
    row_h, pad = 50, 20
    sheet = Image.new("RGB", (chart.width, chart.height + len(LEGEND) * row_h + pad * 2), "white")
    sheet.paste(chart, (0, 0))
    draw = ImageDraw.Draw(sheet)
    for i, (fill, line, text) in enumerate(LEGEND):
        y = chart.height + pad + i * row_h
        draw.rounded_rectangle((40, y, 100, y + 34), radius=8, fill=fill, outline=line, width=3)
        draw.text((120, y), text, fill=(40, 40, 40), font=font)
    sheet.save(OUT / "binpick_flow.png")
    path.unlink()
    return sheet.size


def code_picture(path, first, last, out, title):
    """Lines first..last (1-based) of a source file as a light editor-style picture with line numbers."""
    lines = path.read_text().splitlines()[first - 1:last]
    font = ImageFont.truetype(MONO, 22)
    line_h, gutter, pad = 30, 64, 16
    width = gutter + pad + max(int(font.getlength(l.expandtabs(4))) for l in lines) + pad
    img = Image.new("RGB", (max(width, 900), 44 + len(lines) * line_h + pad), (250, 250, 250))
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, img.width, 36), fill=(230, 230, 230))
    draw.text((12, 6), title, fill=(60, 60, 60), font=font)
    for i, line in enumerate(lines):
        y = 44 + i * line_h
        draw.text((8, y), f"{first + i:>3}", fill=(160, 160, 160), font=font)
        code = line.expandtabs(4)
        hash_at = code.find("#")
        comment = hash_at >= 0 and code[:hash_at].count('"') % 2 == 0 and code[:hash_at].count("'") % 2 == 0
        head, tail = (code[:hash_at], code[hash_at:]) if comment else (code, "")
        draw.text((gutter + pad, y), head, fill=(30, 30, 30), font=font)
        if tail:
            draw.text((gutter + pad + font.getlength(head), y), tail, fill=(56, 142, 60), font=font)
    img.save(OUT / out)
    return img.size


def photo(name, out, max_side=1600):
    """A phone photo from ~/Downloads (taken 2026-11-17), upright and shrunk so the deck stays small."""
    img = ImageOps.exif_transpose(Image.open(Path.home() / "Downloads" / name)).convert("RGB")
    img.thumbnail((max_side, max_side))
    img.save(OUT / out, quality=85)


# 11/17 12:24 at the factory, 15:30~15:48 pages of the FANUC teach pendant textbook
PHOTOS = {"IMG_2691.jpeg": "factory_robot.jpg", "IMG_2693.jpeg": "factory_robot2.jpg", "IMG_2692.jpeg": "factory_inside.jpg",
          "IMG_2690.jpeg": "factory_pendant.jpg", "IMG_2688.jpeg": "tp_keys.jpg", "IMG_2682.jpeg": "tp_jog.jpg",
          "IMG_2679.jpeg": "tp_motion_format.jpg", "IMG_2680.jpeg": "tp_joint_linear.jpg",
          "IMG_2667.jpeg": "tp_coordinates.jpg", "IMG_2664.jpeg": "tp_wait.jpg"}
for src, dst in PHOTOS.items():
    photo(src, dst)
print("photos", len(PHOTOS))
print("flow", flow_chart())
print("crate", code_picture(PROJECT / "assets/tools/make_crate_usd.py", 25, 56, "code_crate.png",
                            "assets/tools/make_crate_usd.py  (STL mm -> m, Rigid Body, Mass, Convex Decomposition)"))
print("run_all", code_picture(PROJECT / "run_all.sh", 31, 49, "code_run_all.sh.png",
                              "run_all.sh  (Isaac Sim, MoveIt 2, 제어 노드, EE 명령을 탭 4개로 실행)"))
