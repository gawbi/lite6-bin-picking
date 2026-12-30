"""Fill a copy of the research-note template (261026_JHW.pptx) with this week's Lite6 work, plus three slides
summarizing week 1 (Isaac Sim 6.2 install, joint control, self-collision, Euler settings) -> 261116_KGB.pptx.

Keeps the template's fonts, sizes, table and layout: only texts and pictures change. Run with the docs venv
(week-1 pictures come from make_week1_images.py):
    ~/lite6_project/.venv_docs/bin/python make_research_note.py
Ends with a rough text-fit check; render with LibreOffice to see the slides.
"""

import copy
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.util import Emu, Inches, Pt

DOCS = Path(__file__).resolve().parent
NOTE_DIR = DOCS.parent / "research_note"  # the template copy and the filled note live here side by side
TEMPLATE = NOTE_DIR / "261026_JHW.pptx"
OUT = NOTE_DIR / "보완본" / "261116_KGB.pptx"  # 12/13 보완본; originals in docs/backup_261213_before_depth
IMG = DOCS / "research_note_images"

PROJECT = "한성대 인턴십 - 빈피킹"
OBJECTIVE = [
    "(세부 목적 정리)",
    "lite6_project를 Isaac Sim 6.2.0 + Isaac Lab 3.0.0으로 이식",
    "Lite6 그리퍼 URDF → USD 변환",
    "Yellow crate STL → USD 변환 및 물리 속성 부여",
    "Isaac Sim + MoveIt 2 연동 실행 (EE pose 명령)",
]
AUTHOR = "김광빈"
DATE = "2026.11.16"


def shape(slide, suffix):
    return next(s for s in slide.shapes if s.name.endswith(suffix))


def set_paragraphs(text_frame, lines, style_of):
    """Replace all paragraphs; each new line copies the template paragraph style_of(i) and keeps its first run."""
    templates = [copy.deepcopy(p._p) for p in text_frame.paragraphs]
    body = text_frame._txBody
    for p in list(text_frame.paragraphs):
        body.remove(p._p)
    for i, line in enumerate(lines):
        p = copy.deepcopy(templates[style_of(i)])
        runs = p.findall("{http://schemas.openxmlformats.org/drawingml/2006/main}r")
        for extra in runs[1:]:
            p.remove(extra)
        if runs:
            runs[0].find("{http://schemas.openxmlformats.org/drawingml/2006/main}t").text = line
        else:  # an empty template paragraph has no run: make one styled like its end-of-paragraph mark
            run = p.add_r()
            run.text = line
            end = p.find("{http://schemas.openxmlformats.org/drawingml/2006/main}endParaRPr")
            if end is not None:
                rpr = copy.deepcopy(end)
                rpr.tag = "{http://schemas.openxmlformats.org/drawingml/2006/main}rPr"
                run.insert(0, rpr)
                p.remove(end)
                p.append(end)
        body.append(p)


def set_text(sh, text):
    set_paragraphs(sh.text_frame, [text], lambda i: 0)


def replace_picture(slide, pic, image_path):
    """New image in the old picture's box, scaled to fit inside it (aspect kept) and centered."""
    _, rid = slide.part.get_or_add_image_part(str(image_path))
    pic._element.blipFill.blip.rEmbed = rid
    pic.crop_left = pic.crop_right = pic.crop_top = pic.crop_bottom = 0
    w, h = Image.open(image_path).size
    box_l, box_t, box_w, box_h = pic.left, pic.top, pic.width, pic.height
    scale = min(box_w / w, box_h / h)
    pic.width, pic.height = int(w * scale), int(h * scale)
    pic.left = box_l + (box_w - pic.width) // 2
    pic.top = box_t + (box_h - pic.height) // 2


def fill_table(slide):
    table = next(s for s in slide.shapes if s.has_table).table
    set_text_cell = lambda r, c, t: set_paragraphs(table.cell(r, c).text_frame, [t], lambda i: 0)
    set_text_cell(0, 1, PROJECT)
    set_paragraphs(table.cell(1, 1).text_frame, OBJECTIVE, lambda i: min(i, 1))
    set_text_cell(2, 1, AUTHOR)
    set_text_cell(3, 1, DATE)
    for mark in table._tbl.findall(".//{http://schemas.openxmlformats.org/drawingml/2006/main}highlight"):
        mark.getparent().remove(mark)  # the template's yellow "fill this in" highlight


def delete_slide(prs, index):
    ids = prs.slides._sldIdLst
    entry = list(ids)[index]
    prs.part.drop_rel(entry.rId)
    ids.remove(entry)


def move_slide(prs, old, new):
    ids = prs.slides._sldIdLst
    entry = list(ids)[old]
    ids.remove(entry)
    ids.insert(new, entry)


def duplicate_slide(prs, src):
    """Appends a copy of src's shapes. The copied pictures still point at src's image rels: replace_picture each one."""
    new = prs.slides.add_slide(src.slide_layout)
    for el in src.shapes._spTree.iterchildren():
        if el.tag.endswith(("}sp", "}pic")):
            new.shapes._spTree.append(copy.deepcopy(el))
    return new


def copy_picture(slide, pic):
    """A second picture on the slide: a copy of pic with its own shape id."""
    el = copy.deepcopy(pic._element)
    el.nvPicPr.cNvPr.id = slide.shapes._next_shape_id
    slide.shapes._spTree.append(el)
    return slide.shapes[-1]


def week1_slide(src, title, lines, pictures):
    """Copy of the version-port slide: title, text lines (a line ending in ':' is a heading), then full-width pictures
    at the given tops (inches), each as tall as its aspect needs."""
    slide = duplicate_slide(prs, src)
    title_box = next(s for s in slide.shapes if s.has_text_frame and "버전 이식" in s.text_frame.text)
    set_text(title_box, title)
    title_box.left, title_box.width = Inches(0.3), Inches(6.9)
    text = next(s for s in slide.shapes if s.has_text_frame and "변경 사항" in s.text_frame.text)
    lines = [x for i, l in enumerate(lines) for x in ([""] if i and l.endswith(":") else []) + [l]]
    set_paragraphs(text.text_frame, lines, lambda i: 0 if lines[i].endswith(":") else 1)
    first = next(s for s in slide.shapes if s.shape_type == 13)
    for k, (image, top) in enumerate(pictures):
        pic = first if k == 0 else copy_picture(slide, first)
        w, h = Image.open(IMG / image).size
        pic.left, pic.top, pic.width = Inches(0.17), Inches(top), Inches(7.17)
        pic.height = int(pic.width * h / w)
        replace_picture(slide, pic, IMG / image)
    if not pictures:  # the copied picture still points at the source slide's image
        first._element.getparent().remove(first._element)
    return slide


prs = Presentation(TEMPLATE)
s1, s2, s3, s4, s5, s6, s7, s8 = prs.slides

# 1: overview
fill_table(s1)
set_paragraphs(shape(s1, ";20;p1").text_frame, [
    "배경 & 목적 & 코드 업데이트 상세 내용",
    "이번 주에는",
    " 슬랙으로 공유된 lite6_project(Isaac Sim 6.0.0 + Isaac Lab 3.0.0-beta 기준)를 제 환경인 Isaac Sim 6.2.0 + "
    "Isaac Lab 3.0.0에 맞게 이식하였습니다. Isaac Lab 3.0.0에서 삭제된 --headless 인자는 스크립트에 직접 추가하였고, "
    "deprecated된 AppLauncher는 launch_simulation으로 교체하였습니다. 또한 ARM(linux-aarch64) 기준으로 고정된 "
    "Isaac Sim 경로를 x86_64 환경에 맞게 바꾸고, 종료할 때 발생하던 rclpy 오류를 수정하였습니다.",
    " 에셋은 lite6_gripper.urdf를 URDF importer로 USD로 변환하였고, yellow_crate.stl은 setting guide를 따라 USD로 "
    "변환하였습니다. STL이 mm 단위여서 0.001배(0.38 × 0.24 × 0.105 m)로 맞추고 Rigid Body, Mass, Convex "
    "Decomposition Collider를 부여하였습니다.",
    " 마지막으로 Isaac Sim → MoveIt 2 → moveit2_action → ee_6d.py 순서로 실행하여 입력한 EE pose로 로봇이 이동하는 "
    "것을 확인하였고, 전체를 한 번에 실행하는 run_all.sh를 작성하였습니다.",
], lambda i: [0, 1, 2][i] if i < 3 else 3)  # template: only the first numbered item has space before it
replace_picture(s1, shape(s1, ";22;p1"), IMG / "pipeline_overview.png")
caption1 = shape(s1, ";23;p1")
set_text(caption1, "Isaac Sim + MoveIt 2 연동")
# the capture has a dark top bar that hides the caption where the template's white picture did not: move both down
caption1.top = Inches(6.78)
pic1 = shape(s1, ";22;p1")
pic1.top, pic1.height = Inches(7.15), Inches(2.62)
pic1.width = int(pic1.height * 1440 / 746)
pic1.left = (prs.slide_width - pic1.width) // 2

# 2: results
fill_table(s2)
text2 = next(s for s in s2.shapes if s.has_text_frame and "결과" in s.text_frame.text)
# template slide 2 styles: 0 heading, 1 plain line, 2 first bullet (space before), 3 next bullets, 6 plain line, 8/9 bullets
set_paragraphs(text2.text_frame, [
    "결과",
    "EE pose 명령 실행 결과",
    "EE pose 명령 2개 모두 목표에 도달 (TCP 오차 0.4~0.6mm, 0.08° 이내)",
    "Isaac Sim 로봇 끝단과 MoveIt 끝단의 차이 1.7~2.1mm: 시뮬레이션이 명령을 정상 추종",
    "에셋 물리 검증 7개 항목 통과 (크레이트 크기, 안착, 내부 충돌, 그리퍼 관절 구성과 추종)",
    "run_all.sh로 4개 터미널(Isaac Sim, MoveIt, 제어 노드, EE 명령) 동시 실행 확인",
    "남은 문제",
    # these lines sit beside the picture (it starts 3.59 in from the left): keep them short
    "크레이트 질량 0.5kg은 가정값 (실측 필요)",
    "lite6.usd의 link_eef 질량 없음 경고 (영향 없음)",
    "lab(isaaclab.sh)은 Isaac Lab 3.1에서 삭제 예정",
], lambda i: [0, 1, 2, 3, 3, 3, 6, 8, 9, 9][i])
replace_picture(s2, next(s for s in s2.shapes if s.shape_type == 13), IMG / "gripper.png")
set_text(next(s for s in s2.shapes if s.has_text_frame and s.text_frame.text.startswith("Result:")), "Result: Successful")

# 3: the two EE pose commands
pics = sorted((s for s in s3.shapes if s.shape_type == 13), key=lambda s: s.top)
replace_picture(s3, pics[0], IMG / "ee_target_0.png")
replace_picture(s3, pics[1], IMG / "ee_target_1.png")

# 4: version port
title4 = next(s for s in s4.shapes if s.has_text_frame and "견적" in s.text_frame.text)
set_text(title4, "버전 이식 (Isaac Sim 6.0.0 → 6.2.0)")
title4.left, title4.width = Inches(0.6), Inches(6.3)
spec4 = next(s for s in s4.shapes if s.has_text_frame and "사양" in s.text_frame.text)
set_paragraphs(spec4.text_frame, [
    "변경 사항:",
    "- --headless 인자 삭제 → 스크립트에 직접 추가",
    "- AppLauncher deprecated → add_launcher_args + launch_simulation으로 교체",
    "- Isaac Sim 경로: linux-aarch64 고정 → x86_64 환경 경로",
    "- Ctrl+C 종료 시 rclpy 오류 → rclpy.try_shutdown()",
], lambda i: min(i, 1))
spec4.width = Inches(7.2)
replace_picture(s4, next(s for s in s4.shapes if s.shape_type == 13), IMG / "version_diff.png")

# 6: crate
title6 = shape(s6, ";57;p5")
set_text(title6, "Yellow crate STL → USD")
title6.left, title6.width = Inches(1.0), Inches(5.5)  # one line: the template box wraps this title
footer6 = shape(s6, ";55;p5")
footer6.top = Inches(6.2)
set_text(footer6, "0.38 × 0.24 × 0.105 m (STL mm → m), Rigid Body, Convex Decomposition Collider, "
                  "Mass 0.5 kg (가정값). 떨어뜨린 상자가 크레이트 안쪽 바닥까지 들어가는 것으로 Collider 확인")
for run in footer6.text_frame.paragraphs[0].runs:
    run.font.size = Pt(11)
replace_picture(s6, next(s for s in s6.shapes if s.shape_type == 13), IMG / "crate.png")

# 7: next step, period left blank
set_text(shape(s7, ";64;p8"), "Next Step")
set_paragraphs(shape(s7, ";65;p8").text_frame, [
    "3D 카메라 + point cloud 기반 빈피킹 물체 6D pose 추정 알고리즘 조사",
    "6D pose 알고리즘 GitHub 예제 실행",
    "AI_vision_proj_v4 자료 학습 및 질문 정리",
    "크레이트 실측 질량 반영, 빈피킹 장면(크레이트 + 부품) 구성",
    "ROS 2 Action Client/Server 구조, MoveIt 2 궤적 제어 실습",
], lambda i: 0)

# 8: the team's flow chart; the overlays marked another member's items, so they go, and the legend lists mine
for suffix in (";71;p11", ";72;p11", ";73;p11"):
    sp = shape(s8, suffix)._element
    sp.getparent().remove(sp)
for suffix, text in ((";76;p11", "완료  Isaac Sim 6.2 이식, MoveIt 2 연동, USD 변환"),
                     (";77;p11", "진행예정  3D 카메라 6D pose 알고리즘 조사")):
    label = shape(s8, suffix)
    set_text(label, text)
    label.width = Inches(5.8)
    for run in label.text_frame.paragraphs[0].runs:
        run.font.size = Pt(12)

# week 1 (2026-11-05~06, the Notion report): three copies of the version-port slide, pictures from make_week1_images.py
week1_slide(s4, "1주차: Isaac Sim 6.2 설치, Lite6 관절 제어", [
    "설치 (통합설치가이드 순서) :",
    "- Isaac Sim 6.2.0 소스 빌드, Isaac Lab 3.0.0, ROS 2 Jazzy 연동",
    "- RTX 50 계열은 open 드라이버만 지원 → nvidia-driver-595-open으로 교체",
    "- 기존 Isaac Sim 5.1은 드라이버 595에서 비정상 종료 → RC카도 6.2로 이전하기로 결정",
    "관절 제어 :",
    "- Lite6 URDF → USD 변환 후 준비 자세에서 joint1~6을 각각 ±0.5rad 이동 (GUI, ROS 2)",
    "- 12개 동작 모두 합격 (기준 0.02rad, 최대 오차 0.0063rad)",
    "- ROS 2는 /isaac_joint_commands로 명령, /isaac_joint_states로 상태 수신",
], [("week1_lite6.png", 3.3)])
week1_slide(s4, "1주차: 자기충돌 개선, 끝단 6D 제어", [
    "자기충돌 :",
    "- 접힌 자세에서 관절을 움직이면 그리퍼가 베이스와 겹침",
    "- 원인: 저장된 USD에 PhysX 자기충돌이 꺼져 있음 (Isaac Lab 옵션은 Newton 설정만 저장)",
    "- 개선: convert_lite6.py에서 PhysX 자기충돌 설정을 USD에 직접 저장",
    "- 결과: 같은 충돌 명령에서 겹침 약 60mm → 0.8mm, 이동 경로 131개 자세 겹침 0건",
    "끝단 6D 제어 (ee_6d.py) :",
    "- world 좌표 x, y, z, roll, pitch, yaw 입력 → IK 노드가 관절 각도 계산",
    "- 도달 가능한 목표 5개 합격 (최대 2.29mm, 0.46°), 도달 불가 목표와 충돌 목표는 거부",
    "- 중력 처짐: 관절 강성 1000 → 5000으로 올려 최대 오차 5.4mm → 2.29mm",
], [("week1_selfcol.png", 3.5)])
week1_slide(s4, "1주차: Euler 설정 비교 (extrinsic, intrinsic)", [
    "ee_6d.py 22~23번째 줄 설정 비교 (자세 20개 시험) :",
    "- extrinsic (xyz): 고정된 world 축 기준으로 회전",
    "- intrinsic (XYZ): 함께 도는 끝단 축 기준으로 회전",
    "- roll만 주면 결과 동일, pitch나 yaw를 더하면 방향이 반대 (위: 입력 180, 30, 45에서 107° 차이)",
    "- yaw만 바꾸면 intrinsic은 joint6만 회전, extrinsic은 팔 전체가 움직임 (아래: 파란 축이 끝단 방향)",
    "- 측정 자세는 직접 계산한 회전 행렬과 2.15mm, 0.51° 이내로 일치",
    "- 기본값은 원본과 같은 intrinsic, 실제 xArm 컨트롤러 규약과 맞는지는 미확인",
], [("week1_euler_pair.png", 3.1), ("week1_euler_sweep.png", 6.2)])

# 12/13 보완: the week in four lines, right after the overview
week1_slide(s4, "이번 주 요약: 질문 -> 답 -> 근거", [
    "질문 :",
    "- 공유받은 lite6_project(Isaac Sim 6.0 기준)를 제 환경(Isaac Sim 6.2 + Isaac Lab 3.0)에서 돌리고, 끝단 자세 명령을 믿고 쓸 수 있나?",
    "답 :",
    "- 네 군데(--headless 인자, AppLauncher, Isaac Sim 경로, rclpy 종료)만 고치면 돌아가고, 넣은 끝단 자세에 로봇이 도착함",
    "근거 :",
    "- EE pose 명령 2개: TCP 오차 0.4 ~ 0.6mm, 0.08° 이내. 1주차 끝단 6D 시험 5개: 최대 2.29mm, 0.46°",
    "- Isaac Sim 로봇 끝단과 MoveIt 끝단의 차이 1.7 ~ 2.1mm, 에셋 물리 검증 7항목 통과",
    "아직 모르는 것 :",
    "- 명령 2개와 5개로는 작업 공간 전체의 정확도를 말할 수 없음. 작업 공간을 격자로 나눈 수십 개 자세에서 오차의 평균과 최대를 재야 함",
    "- 1.7 ~ 2.1mm 차이가 움직이는 중의 지연인지 두 모델(URDF와 USD)의 차이인지 나누지 않음. 멈춘 뒤 시간이 지나며 줄면 지연, 그대로면 모델 차이",
    "- 크레이트 질량 0.5kg은 가정값. 실측 전에는 상자를 밀거나 드는 결과를 믿기 어려움",
], [])
delete_slide(prs, 4)  # template slide 5 (PC spec) has no counterpart this week
for k in range(3):  # the week-1 slides go after the crate slide, before Next Step
    move_slide(prs, 7 + k, 5 + k)
move_slide(prs, len(prs.slides) - 1, 1)  # 12/13 summary: second, after the overview
prs.save(OUT)
print("saved", OUT)


# Text-fit check: Korean glyphs ~1.0 em, other characters ~0.55 em, lines 1.2 x the font size.
def estimate_height_in(text_frame, width_in, default_pt=18.0):
    total = 0.0
    for para in text_frame.paragraphs:
        size = next((r.font.size.pt for r in para.runs if r.font.size), default_pt)
        width_pt = sum(size if "가" <= ch <= "힣" or ch in "→·×" else 0.55 * size for ch in para.text)
        lines = max(1, -(-int(width_pt) // int(width_in * 72)))
        total += lines * size * 1.2 / 72
    return total


problems = 0
for n, slide in enumerate(Presentation(OUT).slides, 1):
    for sh in slide.shapes:
        if not sh.has_text_frame or not sh.text_frame.text.strip():
            continue
        tf = sh.text_frame
        width = (sh.width - (tf.margin_left or 0) - (tf.margin_right or 0)) / 914400
        height = estimate_height_in(tf, width)
        room = (sh.height - (tf.margin_top or 0) - (tf.margin_bottom or 0)) / 914400
        # shapes set to grow with their text only matter if they would run past the slide bottom
        limit = room if tf.auto_size != 1 else (prs.slide_height - sh.top) / 914400
        flag = height > limit
        problems += flag
        if flag or n in (1, 2, 4, 6, 7, 8, 9):
            print(f"slide {n} {sh.name[-12:]:12} text {height:.2f} in / room {limit:.2f} in {'OVERFLOW' if flag else 'ok'}")
print("text-fit problems:", problems)
