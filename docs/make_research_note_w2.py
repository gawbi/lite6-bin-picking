"""Research note for 11/16~11/20 -> research_note/261123_KGB.pptx, built on the mentor's template (261026_JHW.pptx).

Slides: overview, daily log, what was done (2), bin-picking flow chart with the camera step, rough plan,
plan vs. result + 느낀 점 (left for me to write), simulation pictures, code pictures, the team's flow chart.
Pictures come from make_week2_images.py and last week's research_note_images. Run with the docs venv:
    ~/lite6_project/.venv_docs/bin/python make_research_note_w2.py
"""

import copy
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

DOCS = Path(__file__).resolve().parent
NOTE_DIR = DOCS.parent / "research_note"
TEMPLATE = NOTE_DIR / "261026_JHW.pptx"
OUT = NOTE_DIR / "보완본" / "261123_KGB.pptx"  # 12/13 보완본; originals in docs/backup_261213_before_depth
IMG = DOCS / "research_note_images"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
TABLE_GRID = "{5940675A-B579-460E-94D1-54222C63F5DA}"  # "No Style, Table Grid": thin black lines, no fills
RED = RGBColor(0xC0, 0x00, 0x00)
TODO = "(직접 작성)"

PROJECT = "한성대 인턴십 - 빈피킹"
OBJECTIVE = [
    "(세부 목적 정리)",
    "lite6_project 6.2 이식, Isaac Sim + MoveIt 2 연동",
    "빈피킹 공정 흐름 정리 (카메라 촬영 단계 추가)",
    "3D 카메라 기반 6D pose 알고리즘 조사",
    "ROS 2 입문 강의, FANUC 티칭 펜던트 학습",
]
AUTHOR = "김광빈"
DATE = "2026.11.23"


# ---- helpers (same as make_research_note.py) ----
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
        runs = p.findall(A + "r")
        for extra in runs[1:]:
            p.remove(extra)
        if runs:
            runs[0].find(A + "t").text = line
        else:
            run = p.add_r()
            run.text = line
            end = p.find(A + "endParaRPr")
            if end is not None:
                rpr = copy.deepcopy(end)
                rpr.tag = A + "rPr"
                run.insert(0, rpr)
                p.remove(end)
                p.append(end)
        body.append(p)
    for para in text_frame.paragraphs:  # placeholders I still have to fill stand out in red
        if TODO in para.text:
            for run in para.runs:
                run.font.color.rgb = RED


def set_text(sh, text):
    set_paragraphs(sh.text_frame, [text], lambda i: 0)


def replace_picture(slide, pic, image_path):
    _, rid = slide.part.get_or_add_image_part(str(image_path))
    pic._element.blipFill.blip.rEmbed = rid
    pic.crop_left = pic.crop_right = pic.crop_top = pic.crop_bottom = 0
    w, h = Image.open(image_path).size
    box_l, box_t, box_w, box_h = pic.left, pic.top, pic.width, pic.height
    scale = min(box_w / w, box_h / h)
    pic.width, pic.height = int(w * scale), int(h * scale)
    pic.left = box_l + (box_w - pic.width) // 2
    pic.top = box_t + (box_h - pic.height) // 2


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
    new = prs.slides.add_slide(src.slide_layout)
    for el in src.shapes._spTree.iterchildren():
        if el.tag.endswith(("}sp", "}pic")):
            new.shapes._spTree.append(copy.deepcopy(el))
    return new


def copy_picture(slide, pic):
    el = copy.deepcopy(pic._element)
    el.nvPicPr.cNvPr.id = slide.shapes._next_shape_id
    slide.shapes._spTree.append(el)
    return slide.shapes[-1]


def add_caption(slide, text, left, top, width):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(0.25))
    box.text_frame.text = text
    run = box.text_frame.paragraphs[0].runs[0]
    run.font.size, run.font.name = Pt(9), "Dotum"


def text_lines(text, width_in, pt=10):
    """Rough wrapped line count: Korean glyphs ~1 em wide, other characters ~0.55 em."""
    width_pt = sum(pt if "가" <= ch <= "힣" or ch in "→×" else 0.55 * pt for ch in text)
    return max(1, -(-int(width_pt) // int(width_in * 72 - 10)))


# ---- slide builders ----
def page(title, lines=()):
    """Copy of the template's camera-quote slide: centered title, Dotum text lines (a line ending in ':' is a
    heading). Returns the slide and the first free y (inches) below the text; the template picture is removed."""
    slide = duplicate_slide(prs, src_page)
    title_box = next(s for s in slide.shapes if s.has_text_frame and "견적" in s.text_frame.text)
    set_text(title_box, title)
    title_box.left, title_box.width = Inches(0.3), Inches(6.9)
    text = next(s for s in slide.shapes if s.has_text_frame and "사양" in s.text_frame.text)
    pic = next(s for s in slide.shapes if s.shape_type == 13)
    pic._element.getparent().remove(pic._element)
    if not lines:
        text._element.getparent().remove(text._element)
        return slide, 1.55
    lines = [x for i, l in enumerate(lines) for x in ([""] if i and l.endswith(":") else []) + [l]]
    set_paragraphs(text.text_frame, lines, lambda i: 0 if lines[i].endswith(":") else 1)
    text.width = Inches(7.2)
    text.height = Inches(0.2 * sum(text_lines(l, 7.0) for l in lines) + 0.1)
    return slide, 1.43 + text.height / 914400 + 0.25


def pictures_row(slide, names, top, height, captions=None, left=0.17, width=7.17, gap=0.1):
    """Pictures side by side, all `height` tall unless the row would be wider than `width` (then all shrink)."""
    sizes = [Image.open(IMG / n).size for n in names]
    widths = [height * w / h for w, h in sizes]
    scale = min(1.0, (width - gap * (len(names) - 1)) / sum(widths))
    x = left + (width - (sum(widths) * scale + gap * (len(names) - 1))) / 2
    for k, (name, w) in enumerate(zip(names, widths)):
        slide.shapes.add_picture(str(IMG / name), Inches(x), Inches(top), Inches(w * scale), Inches(height * scale))
        if captions:
            add_caption(slide, captions[k], x, top + height * scale + 0.02, w * scale)
        x += w * scale + gap
    return top + height * scale + (0.3 if captions else 0.1)


def table(slide, rows, top, col_widths, font_pt=10):
    """rows[0] is the header. A cell's '\\n' starts a new paragraph."""
    shp = slide.shapes.add_table(len(rows), len(rows[0]), Inches(0.3), Inches(top), Inches(sum(col_widths)),
                                 Inches(0.3 * len(rows)))
    tbl = shp.table
    tbl._tbl.tblPr.find(A + "tableStyleId").text = TABLE_GRID
    tbl._tbl.tblPr.set("bandRow", "0")
    tbl._tbl.tblPr.set("firstRow", "0")
    for c, w in enumerate(col_widths):
        tbl.columns[c].width = Inches(w)
    for r, row in enumerate(rows):
        tbl.rows[r].height = Inches(max(sum(text_lines(l, col_widths[c] - 0.12, font_pt) for l in text.split("\n"))
                                        for c, text in enumerate(row)) * 0.19 + 0.08)
        for c, text in enumerate(row):
            cell = tbl.cell(r, c)
            cell.margin_left = cell.margin_right = Inches(0.06)
            cell.margin_top = cell.margin_bottom = Inches(0.03)
            tf = cell.text_frame
            tf.word_wrap = True
            for i, line in enumerate(text.split("\n")):
                para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                run = para.add_run()
                run.text = line
                run.font.size, run.font.name = Pt(font_pt), "Dotum"
                run.font.bold = r == 0
                run.font.color.rgb = RED if TODO in line else RGBColor(0, 0, 0)
            if r == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(0xE7, 0xE6, 0xE6)
    return shp


prs = Presentation(TEMPLATE)
s1, s2, s3, src_page, s5, s6, s7, s8 = prs.slides

# 1: overview (same layout as last week)
tbl = next(s for s in s1.shapes if s.has_table).table
set_paragraphs(tbl.cell(0, 1).text_frame, [PROJECT], lambda i: 0)
set_paragraphs(tbl.cell(1, 1).text_frame, OBJECTIVE, lambda i: min(i, 1))
set_paragraphs(tbl.cell(2, 1).text_frame, [AUTHOR], lambda i: 0)
set_paragraphs(tbl.cell(3, 1).text_frame, [DATE], lambda i: 0)
for mark in tbl._tbl.findall(".//" + A + "highlight"):
    mark.getparent().remove(mark)
set_paragraphs(shape(s1, ";20;p1").text_frame, [
    "배경 & 목적 & 이번 주 진행 내용",
    "이번 주(11/16 ~ 11/20)에는",
    " 슬랙으로 받은 lite6_project를 제 환경(Isaac Sim 6.2)에 맞게 고쳐서 MoveIt 2와 함께 돌려 봤습니다. 목표 자세를 "
    "넣으면 로봇이 1mm 안으로 도착합니다.",
    " 화요일에는 공장에서 FANUC 로봇을 티칭 펜던트로 직접 움직여 봤고 ROS 2 입문 강의는 며칠에 나눠 들었습니다. "
    "노드와 토픽은 아직 헷갈리는 개념이라서 조금 더 공부를 진행해야 할 것 같습니다.",
    " 멘토님 과제인 6D pose 조사를 하면서 빈피킹에서 카메라를 언제 찍어야 하는지 고민했고 그 내용으로 흐름도와 다음 주 "
    "계획을 만들었습니다. 카메라 세팅은 아직 못 해서 다음 주에 가장 먼저 할 예정입니다. 흐름도와 계획에 피드백을 "
    "주시면 그 부분을 더 공부해서 반영하겠습니다.",
], lambda i: [0, 1, 2][i] if i < 3 else 2)  # every numbered item takes the first one's style: space above each
pic1 = shape(s1, ";22;p1")
replace_picture(s1, pic1, IMG / "pipeline_overview.png")
caption1 = shape(s1, ";23;p1")
set_text(caption1, "Isaac Sim + MoveIt 2 연동")
caption1.top = Inches(6.95)
pic1.top, pic1.height = Inches(7.3), Inches(2.45)
pic1.width = int(pic1.height * 1440 / 746)
pic1.left = (prs.slide_width - pic1.width) // 2

# 12/13 보완: the week in four lines
page("이번 주 요약: 질문 -> 답 -> 근거", [
    "질문 :",
    "- 빈피킹을 시작하려면 부품의 6D pose를 어떤 방식으로 구하고, 카메라는 언제 찍어야 하나?",
    "답 :",
    "- 상용 빈피킹은 대부분 2D에서 부품을 먼저 찾고 그 부분의 3D 점을 CAD에 맞춤(PPF로 대략, ICP로 미세 조정). 회사에서 쓸 수 있는 "
    "공개 방법은 WAPR 정도이고, 2D 분할은 라이선스가 자유로운 RF-DETR-Seg, SAM 2.1 쪽",
    "- 카메라는 한 번 찍고 여러 개를 이어 집고, 실패하거나 후보가 없을 때만 다시 찍는 흐름으로 정리",
    "근거 :",
    "- 상용 구조, BOP 2024 결과, BPC 2025 상위 방법과 라이선스 조사 (한 내용 ②), AI_vision_proj_v4 p.22 ~ 23 (흐름도)",
    "아직 모르는 것 :",
    "- 조사만 했고 데모를 돌리지 않아, 우리 부품(평평한 금속, 대칭)에서 어느 방법이 되는지는 모름. 다음 단계는 Open3D 예제로 "
    "같은 부품을 맞춰 보고 위치 오차를 재는 것",
    "- 한 번 찍고 여러 개를 집으면 집는 동안 이웃 부품이 움직일 수 있음. 얼마나 움직이는지 재기 전에는 몇 개까지 묶을지 정할 수 없음 "
    "(12/11 로터 셀에서 시뮬로 확인: 서로 60mm 넘게 떨어진 로터만 묶음)",
])

# 2: daily log
slide, y = page("날짜별 보고 (11/16 ~ 11/20)")
table(slide, [
    ["날짜", "한 일"],
    ["11/16 (월)\n재택",
     "lite6_project를 Isaac Sim 6.2.0 + Isaac Lab 3.0.0으로 이식 (수정 파일 6개)\n"
     "그리퍼 URDF, 크레이트 STL을 USD로 변환\n"
     "Isaac Sim + MoveIt 2 연동 실행, 한 번에 띄우는 run_all.sh 작성\n"
     "연구노트(261116_KGB) 작성 후 멘토님께 공유, 6D pose 후보 조사 시작"],
    ["11/17 (화)\n회사",
     "공장 방문 (이승준, 유정현 멘토님 동행), FANUC 로봇을 티칭 펜던트로 직접 움직여 봄\n"
     "티칭 펜던트 교재 공부 (시스템 구성, JOG 이동, 동작 명령, 좌표계, 제어 명령)\n"
     "ROS 2 입문 강의(핑크랩 R2R) 시작. 하루에 끝낼 분량이 아니라 11/18, 11/20에 나눠서 진행\n"
     ".bashrc에 jazzy alias와 ROS_DOMAIN_ID=13 설정"],
    ["11/18 (수)", "ROS 2 입문 강의 이어서 공부"],
    ["11/19 (목)",
     "6D pose 조사 정리 (상용 구조, 대회 결과, 라이선스)\n"
     "1주차, 2주차 보고서와 ROS 2 강의 노트를 노션에 정리"],
    ["11/20 (금)", "ROS 2 입문 강의 이어서 공부 (2-3 ~ 5-2, P-1 ~ P-9)"],
], y, [1.2, 5.7])

# 3-4: what was done
slide, y = page("한 내용 ①: 6.2 이식, USD 변환, MoveIt 2 연동", [
    "버전 이식 (Isaac Sim 6.0.0 -> 6.2.0) :",
    "- 6.2에서 바뀐 API와 ARM 기준 경로를 고쳐서 실행되게 함 (파일 6개)",
    "- 고치기 전에 원본을 git으로 백업",
    "에셋 USD 변환 :",
    "- 그리퍼 URDF, 크레이트 STL을 USD로 변환",
    "- 크레이트 STL이 mm 단위라 m로 크기를 맞춤",
    "Isaac Sim + MoveIt 2 연동 :",
    "- Isaac Sim, MoveIt, moveit2_action, ee_6d.py 순서로 실행",
    "- 목표 자세 2개 모두 오차 1mm 안으로 도착",
])
y = pictures_row(slide, ["ee_target_0.png", "ee_target_1.png"], y, 2.4,
                 ["EE pose 명령 (0.25, 0, 0.20, 180, 0, 0)", "EE pose 명령 (0.20, 0.15, 0.25, 180, 0, 45)"])
pictures_row(slide, ["crate.png", "gripper.png"], y + 0.1, 2.0, ["크레이트 USD", "그리퍼 USD"])

page("한 내용 ②: 6D pose 조사, ROS 2 공부", [
    "6D pose 알고리즘 조사 (멘토님 과제) :",
    "- 상용 빈피킹 소프트웨어는 대부분 2D 이미지에서 부품을 먼저 찾고 그 부분의 3D 점을 CAD와 맞춰 위치와 방향을 구함 "
    "(PPF로 대략 맞추고 ICP로 미세 조정)",
    "- BOP는 6D pose 방법들을 같은 데이터로 비교하는 공개 대회. 2024년 결과에서는 처음 보는 부품을 2D로 찾는 단계가 "
    "가장 약한 부분이었음",
    "- BPC 2025는 산업용 부품으로 하는 빈피킹 인식 대회. 상위 방법 중 코드가 공개되고 회사에서 쓸 수 있는 건 "
    "WAPR(CAD만 있으면 추가 학습 없이 pose를 구하는 방법) 정도였음",
    "- 라이선스도 봐야 함. YOLO(Ultralytics)는 AGPL이라 회사에서 쓰려면 유료 라이선스가 필요하고 RF-DETR-Seg와 "
    "SAM 2.1은 Apache-2.0이라 상업 사용이 자유로움",
    "- 아직 데모는 안 돌려 봄. 다음 주에 Open3D 예제(점 주변 모양으로 대략 맞추고 ICP로 다듬는 방식)부터 해 볼 예정",
    "ROS 2 입문 강의 (핑크랩 민형기 강사님 R2R, 11/17, 11/18, 11/20) :",
    "- 2-3 ~ 5-2, P-1 ~ P-9 (영상 26개)를 따라 치며 실습, 노션에 노트 정리",
    "- 강의는 Humble 기준이라 .bashrc에 jazzy alias를 만들고 ROS_DOMAIN_ID=13을 함께 설정",
    "- 처음에 ros2 node list가 비어 있었는데 그 터미널에서 도메인을 설정하지 않은 것이 원인",
    "그 밖의 공부 :",
    "- 멘토님 PPT 4개를 공부 자료로 정리, AI_vision_proj_v4부터 학습 중",
    "- 1주차 Euler 실험(extrinsic, intrinsic)을 회전 순서와 행렬 곱 순서로 다시 정리 중",
])

# 5-6: factory visit and the teach pendant textbook (photos from 11/17)
slide, y = page("한 내용 ③: 공장 방문, FANUC 티칭 펜던트 (11/17)", [
    "공장 방문 (이승준, 유정현 멘토님 동행) :",
    "- 공장에 설치된 FANUC 로봇과 작업 공간을 둘러봄",
    "- 티칭 펜던트로 FANUC 로봇을 직접 JOG 이동해 봄",
    "티칭 펜던트 교재 공부 (오후) :",
    "- JOG로 로봇을 움직여 위치(점)를 저장하고 그 점들을 J(관절)나 L(직선) 명령으로 이어서 프로그램을 만든다는 게 "
    "가장 기억에 남음",
])
y = pictures_row(slide, ["factory_robot.jpg", "factory_pendant.jpg"], y, 2.3, ["공장의 FANUC 로봇", "FANUC 티칭 펜던트"])
pictures_row(slide, ["tp_keys.jpg", "tp_jog.jpg", "tp_motion_format.jpg"], y + 0.05, 2.7,
             ["교재: 티칭 펜던트 조작 키", "교재: 로봇의 JOG 이동", "교재: 동작 명령 형식"])

# 7: flow chart
slide, y = page("빈피킹 공정 흐름도 (카메라 촬영 단계 추가)", [
    "- 지금 시뮬레이션은 EE pose를 직접 입력해서 로봇을 움직임 (초록)",
    "- 대기 자세 다음에 카메라 촬영을 넣고 찍은 RGB + Depth로 부품 pose를 구해 MoveIt 2에 넘기는 구조로 바꿀 계획 (주황)",
    "- 한 번 찍고 여러 개를 연속으로 집고 실패하거나 후보가 없을 때만 다시 찍음 (AI_vision_proj_v4 p.22 ~ 23)",
])
w, h = Image.open(IMG / "binpick_flow.png").size
fh = 10.15 - y
slide.shapes.add_picture(str(IMG / "binpick_flow.png"), Inches((7.5 - fh * w / h) / 2), Inches(y),
                         Inches(fh * w / h), Inches(fh))

# 6: rough plan
slide, y = page("대략적인 계획 (11/23 ~ 12/14)", [
    "- 회사 일정표에 맞춘 대략적인 계획 (카메라 종류와 위치는 멘토님께 확인 필요)",
])
table(slide, [
    ["주", "할 일"],
    ["11/23 주", "부품(펌프 커버, 사이드 플레이트) CAD를 받아 USD로 바꾸고 카메라와 함께 Isaac Sim에 넣기\n시뮬레이션에서 비전 데이터 뽑기\n"
                "6D pose 예제 실행, 그리핑 각도 정하기"],
    ["11/30 주", "시뮬레이션에서 피킹\n실제 사진 50장 정도로 비전 모델 보정"],
    ["12/07 주", "실제 비전 결과로 연구실 Lite6 움직이기 (엔드이펙터가 부품까지 가면 합격)\n"
                "공장 로봇으로 바꿔서 시뮬레이션 전체 확인"],
    ["12/14 ~", "마도 공장에서 시뮬레이션 결과 확인"],
], y, [1.0, 5.9])

# 7: plan vs. result, and what I felt
slide, y = page("계획 대비 진행 (11/16 주)")
tshp = table(slide, [
    ["계획 (11/16 주)", "결과"],
    ["lite6_project 6.2 이식, 그리퍼와 크레이트 USD, MoveIt 2 연동", "완료"],
    ["빈피킹 부품(펌프 커버, 사이드 플레이트) USD 변환", "못 함 (부품 CAD 파일을 아직 못 받음)"],
    ["카메라 설정", "못 함 (받은 자료에 설정 절차가 없음)"],
    ["그리퍼 열고 닫기 시험", "못 함"],
    ["공장 방문", "11/17 방문, FANUC 로봇 티칭 펜던트 실습"],
    ["AI_vision_proj_v4 공부, 질문", "진행 중"],
    ["6D pose 알고리즘 조사", "논문, 대회, 라이선스 정리 (데모는 아직)"],
    ["ROS 2 입문 강의", "완료 (영상 26개)"],
    ["Euler 강의", "진행 중"],
], y, [4.3, 2.6])
table_bottom = y + sum(r.height for r in tshp.table.rows) / 914400
felt = slide.shapes.add_textbox(Inches(0.3), Inches(table_bottom + 0.3), Inches(6.9), Inches(2.5))
felt.text_frame.word_wrap = True
FELT = [  # my own words; the remaining lines are still to write
    "ROS 2를 처음 배울 때 노드가 무엇인지 감은 왔는데 막상 설명하려니 어려웠습니다. 다시 정리해 보니 노드는 역할 "
    "하나를 맡아서 다른 노드와 메시지를 주고받는 프로그램이었습니다. 빈피킹에서도 카메라 노드가 사진을 보내고 비전 "
    "노드가 그 사진을 받는 식으로 이어질 것 같습니다. 이번 주에 도메인 번호를 맞추지 않아 노드가 보이지 않았던 일을 "
    "겪으면서, 메시지가 오가지 않을 때는 도메인 번호와 토픽 이름, 메시지 타입부터 확인해야 한다는 것도 알게 되었습니다.",
    "공장에서 FANUC 로봇을 티칭 펜던트로 직접 움직여 봤는데 버튼을 누르면 바로 움직여서 생각보다 쉬웠습니다. 다만 "
    "시뮬레이션과 달리 실제 로봇이라 움직일 때마다 조심스러웠습니다. 티칭 펜던트는 사람이 점을 하나씩 미리 가르쳐 두는 "
    "방식이고 MoveIt은 목표 자세만 주면 실행할 때 경로를 계산한다는 차이가 있었습니다. 부품 위치가 매번 바뀌는 "
    "빈피킹에서는 미리 가르쳐 둔 점만으로는 어렵기 때문에 카메라로 위치를 찾아야 한다는 것을 알게 되었습니다.",
    "빈피킹에서는 부품을 하나 집을 때마다 사진을 새로 찍는 게 당연하다고 생각했습니다. 공부해 보니 하나를 집어도 멀리 "
    "떨어진 부품은 그대로라서 사진 한 장으로 여러 개를 집을 수 있고, 부품이 빽빽할 때는 로봇이 내려놓는 동안 다음 "
    "사진을 찍어 시간을 줄일 수 있었습니다. 언제 다시 찍느냐에 따라 부품 하나를 처리하는 시간이 달라진다는 걸 알게 "
    "되었고 다음 주에 시뮬레이션에 카메라를 넣으면 직접 비교해 보고 싶습니다.",
]
for i, line in enumerate(["느낀 점"] + [f"- {f}" for f in FELT]):
    para = felt.text_frame.paragraphs[0] if i == 0 else felt.text_frame.add_paragraph()
    run = para.add_run()
    run.text = line
    run.font.name, run.font.size, run.font.bold = "Dotum", Pt(13 if i == 0 else 11), i == 0
    run.font.color.rgb = RED if TODO in line else RGBColor(0, 0, 0)
    para.space_before = Pt(6 if i < 2 else 14)

# code picture (the simulation pictures now sit on the first "한 내용" slide)
slide, y = page("코드 사진: 6.2 이식 변경, 실행 스크립트")
y = pictures_row(slide, ["version_diff.png"], y, 3.2, ["lite6_map.py / lite6_motion_sim.py 버전 이식 변경"])
pictures_row(slide, ["code_run_all.sh.png"], y + 0.1, 3.0, ["run_all.sh: 4개 프로그램을 터미널 탭으로 실행"])

# team flow chart (template slide 8): my items in the legend
for suffix in (";71;p11", ";72;p11", ";73;p11"):
    sp = shape(s8, suffix)._element
    sp.getparent().remove(sp)
for suffix, text in ((";76;p11", "완료  Isaac Sim 6.2 이식, MoveIt 2 연동, USD 변환, 6D pose 조사"),
                     (";77;p11", "진행예정  Isaac Sim 카메라 추가, 6D pose 예제 실행")):
    label = shape(s8, suffix)
    set_text(label, text)
    label.width = Inches(6.2)
    for run in label.text_frame.paragraphs[0].runs:
        run.font.size = Pt(12)

# order: overview, new slides..., team flow chart; template slides 2,3,5,6,7 have no counterpart
for idx in (6, 5, 4, 3, 2, 1):  # 0-based: s7, s6, s5, src_page, s3, s2
    delete_slide(prs, idx)
move_slide(prs, 1, len(prs.slides) - 1)  # s8 (now 2nd) to the end
# typed arrows instead of the → glyph, and no middle dots anywhere in the text
for slide in prs.slides:
    frames = [sh.text_frame for sh in slide.shapes if sh.has_text_frame]
    frames += [c.text_frame for sh in slide.shapes if sh.has_table for row in sh.table.rows for c in row.cells]
    for tf in frames:
        for para in tf.paragraphs:
            for run in para.runs:
                run.text = run.text.replace("→", "->").replace(" · ", ", ").replace("·", ", ")
prs.save(OUT)
print("saved", OUT, len(prs.slides), "slides")
