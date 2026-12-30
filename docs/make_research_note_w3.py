"""Research note for 11/24 ~ 11/30 -> research_note/261201_KGB.pptx, on the mentor's template (261026_JHW.pptx).

Same layout and helpers as make_research_note_w2.py. Pictures are prepared here from:
    ~/my_lite6_lab (11/24 real Lite6, camera, point cloud, camera placement, mounts)
    ~/로키드안경 (Isaac Sim factory robots driven by voice, fire response)
    ~/큐웬로봇, ~/rebot (Qwen robot-arm planner study, reBot B601 setup)
    ~/lite6_project/.venv_docs/bin/python make_research_note_w3.py
"""

import copy
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

HOME = Path.home()
DOCS = Path(__file__).resolve().parent
NOTE_DIR = DOCS.parent / "research_note"
TEMPLATE = NOTE_DIR / "261026_JHW.pptx"
OUT = NOTE_DIR / "보완본" / "261201_KGB.pptx"  # 12/13 보완본; originals in docs/backup_261213_before_depth
IMG = DOCS / "research_note_images" / "w3"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
TABLE_GRID = "{5940675A-B579-460E-94D1-54222C63F5DA}"
RED = RGBColor(0xC0, 0x00, 0x00)
TODO = "(직접 작성)"
DRAFT = "(초안, 본인 말로 고쳐 주세요)"   # 12/13: drafts from the documented events, red like TODO
APPENDIX = []
MONO = "/usr/share/fonts/truetype/nanum/NanumGothicCoding.ttf"

PROJECT = "한성대 인턴십 - 빈피킹"
OBJECTIVE = [
    "(세부 목적 정리)",
    "실제 Lite6 연결, 상태 읽기, 그리퍼 진단",
    "RealSense 연결, 점구름 처리, 카메라 배치 검토",
    "Isaac Sim 공장 로봇 시뮬레이션 (음성 명령, 화재 대응)",
    "Qwen 기반 로봇팔 계획기 공부 (퓨처렉스 연구 준비)",
]
AUTHOR = "김광빈"
DATE = "2026.12.01"


# ---- pictures ----
def crop(src, box, name):
    Image.open(src).convert("RGB").crop(box).save(IMG / name)


def fit(src, name, max_side=1600):
    im = Image.open(src).convert("RGB")
    im.thumbnail((max_side, max_side))
    im.save(IMG / name)


def code_picture(path, first, last, out, title):
    """Lines first..last (1-based) as a light editor-style picture with line numbers (same as make_week2_images)."""
    lines = Path(path).read_text().splitlines()[first - 1:last]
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
    img.save(IMG / out)


CONTROL = """
digraph G {
  graph [rankdir=TB, nodesep=0.5, ranksep=0.65, fontname="NanumGothic", bgcolor=white, pad=0.25];
  node  [shape=box, style="rounded,filled", fontname="NanumGothic", fontsize=13, margin="0.18,0.1", color="#555555", fillcolor="#f5f5f5"];
  edge  [fontname="NanumGothic", fontsize=11, arrowsize=0.8];

  voice  [label="음성 AI (맥북, Agora)\\n말 -> 도구 호출, 답 -> 음성"];
  hud    [label="로키드 안경 HUD\\n로봇 위치, 주문, 화재 표시"];
  server [label="관제 서버 (server.py)\\nMCP 도구 5개: 상태, 이동, 주문, 전체 정지, 이상 표시\\n화재 중에는 이동, 주문 거절 + 모든 답에 화재 안내", fillcolor="#e3f2fd", color="#1565c0", penwidth=2];
  sim    [label="Isaac Sim 6.2 공장 (sim.py)\\nAMR, 스테이션 A B C, 팔 2대, 컨베이어\\n화재와 소방 로봇 Spot (firefighter.py)", fillcolor="#eeeeee"];
  fire   [label="불 내기\\nFire 버튼 또는 /fire_alarm", fillcolor="#ffebee", color="#c62828"];

  {rank=same; voice; hud;}
  voice -> server [label=" HTTPS (ngrok)\\n MCP 도구 호출 ", color="#1565c0", fontcolor="#1565c0", penwidth=2];
  server -> voice [label=" 답변 문장 ", color="#e65100", fontcolor="#e65100", style=dashed];
  server -> hud [label=" GET /status (JSON, 롱폴링) ", color="#e65100", fontcolor="#e65100", style=dashed];
  server -> sim [label=" 명령 (ROS 2, 1초에 20번)\\n /cmd_vel  AMR 속도\\n /work_enable  팔, 컨베이어 작업 허가 ", color="#1565c0", fontcolor="#1565c0", penwidth=2];
  sim -> server [label=" 상태 (ROS 2)\\n /odom  AMR 위치\\n /cargo  상자 상태\\n /fire  화재 단계 ", color="#e65100", fontcolor="#e65100", penwidth=2];
  fire -> sim [color="#c62828", penwidth=2];
  {rank=same; sim; fire;}
}
"""


def control_diagram():
    import subprocess
    png = subprocess.run(["dot", "-Tpng", "-Gdpi=170"], input=CONTROL.encode(), capture_output=True, check=True).stdout
    raw = IMG / "control_raw.png"
    raw.write_bytes(png)
    chart = Image.open(raw).convert("RGB")
    font = ImageFont.truetype("/usr/share/fonts/truetype/nanum/NanumGothic.ttf", 30)
    legend = [((21, 101, 192), "명령"), ((230, 81, 0), "상태"), ((198, 40, 40), "화재")]
    sheet = Image.new("RGB", (chart.width, chart.height + 70), "white")
    sheet.paste(chart, (0, 0))
    d = ImageDraw.Draw(sheet)
    x = 40
    for col, text in legend:
        y = chart.height + 30
        d.line((x, y, x + 60, y), fill=col, width=6)
        d.text((x + 72, y - 18), text, fill=(40, 40, 40), font=font)
        x += 230
    sheet.save(IMG / "control.png")
    raw.unlink()


def make_pictures():
    control_diagram()
    IMG.mkdir(parents=True, exist_ok=True)
    lab, rokid = HOME / "my_lite6_lab", HOME / "로키드안경" / "캡처"
    crop(lab / "scene/render.png", (0, 40, 1040, 560), "cam_rgbd.png")               # colour + depth panels
    fit(lab / "pointcloud/result.png", "pointcloud.png")
    crop(lab / "camera_study/out_mount/overview.png", (0, 0, 1920, 595), "cam_layout.png")
    crop(lab / "mounts/preview_wrist_stand.png", (0, 0, 840, 470), "mounts.png")
    fit(rokid / "1_기본씬_AMR이동/final_moving.png", "rokid_amr.png")
    fit(rokid / "4_스테이션_화재_출동/B_spraying.png", "rokid_fire.png")
    fit(rokid / "6_마지막_화면.png", "rokid_all.png")
    code_picture(HOME / "로키드안경/server.py", 290, 311, "code_rokid.png",
                 "로키드안경/server.py  (음성 AI가 부르는 MCP 도구: 주문 한 건 접수)")
    code_picture(lab / "pointcloud/segment_parts.py", 68, 80, "code_pc.png",
                 "segment_parts.py  (점 줄이기 -> RANSAC 책상 제거 -> DBSCAN 부품 덩어리)")


# ---- helpers (same as make_research_note_w2.py) ----
def shape(slide, suffix):
    return next(s for s in slide.shapes if s.name.endswith(suffix))


def set_paragraphs(text_frame, lines, style_of):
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
    for para in text_frame.paragraphs:
        if TODO in para.text or DRAFT in para.text:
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


def add_caption(slide, text, left, top, width):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(0.25))
    box.text_frame.text = text
    run = box.text_frame.paragraphs[0].runs[0]
    run.font.size, run.font.name = Pt(9), "Dotum"


def text_lines(text, width_in, pt=10):
    width_pt = sum(pt if "가" <= ch <= "힣" or ch in "→×" else 0.55 * pt for ch in text)
    return max(1, -(-int(width_pt) // int(width_in * 72 - 10)))


def page(title, lines=()):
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


make_pictures()
prs = Presentation(TEMPLATE)
s1, s2, s3, src_page, s5, s6, s7, s8 = prs.slides

# 1: overview
tbl = next(s for s in s1.shapes if s.has_table).table
set_paragraphs(tbl.cell(0, 1).text_frame, [PROJECT], lambda i: 0)
set_paragraphs(tbl.cell(1, 1).text_frame, OBJECTIVE, lambda i: min(i, 1))
set_paragraphs(tbl.cell(2, 1).text_frame, [AUTHOR], lambda i: 0)
set_paragraphs(tbl.cell(3, 1).text_frame, [DATE], lambda i: 0)
for mark in tbl._tbl.findall(".//" + A + "highlight"):
    mark.getparent().remove(mark)
set_paragraphs(shape(s1, ";20;p1").text_frame, [
    "배경 & 목적 & 이번 주 진행 내용",
    "이번 주(11/24 ~ 11/30)에는",
    " 화요일에 처음으로 실제 Lite6에 노트북을 연결해 로봇 상태를 읽었고, RealSense를 연결해 점구름에서 책상과 부품을 "
    "나눠 봤습니다. 그리퍼가 열리지 않는 문제는 로봇이 내는 신호까지는 정상인 것을 확인했고 끝단 커넥터 전압 측정만 "
    "남았습니다.",
    " Isaac Sim으로 공장 장면(AMR, 스테이션 3곳, 팔 2대)을 만들고 음성 명령이 MCP 서버와 ROS 2를 거쳐 로봇을 "
    "움직이게 했습니다. 로봇에 불이 나면 Spot이 출동해 끄는 상황도 넣었습니다.",
    " 나중에 퓨처렉스 연구에 쓰려고 말 한마디로 규칙을 바꾸는 Qwen 기반 로봇팔 계획기를 공부하며 환경 점검과 동작 "
    "명세까지 만들었습니다. 그리퍼 측정과 카메라 고정 나사는 멘토님께 여쭤보고 이어서 진행하겠습니다.",
], lambda i: [0, 1, 2][i] if i < 3 else 2)
pic1 = shape(s1, ";22;p1")
replace_picture(s1, pic1, IMG / "rokid_fire.png")
caption1 = shape(s1, ";23;p1")
set_text(caption1, "Isaac Sim 공장 장면: 팔 화재에 Spot 출동")
caption1.top = Inches(6.95)
caption1.width = Inches(6.5)                      # the template box is narrow; keep the caption on one line
caption1.left = (prs.slide_width - caption1.width) // 2
pic1.top, pic1.height = Inches(7.3), Inches(2.45)
pic1.width = int(pic1.height * 1280 / 720)
pic1.left = (prs.slide_width - pic1.width) // 2

# 12/13 보완: the week in four lines
page("이번 주 요약: 질문 -> 답 -> 근거", [
    "질문 :",
    "- 실제 Lite6와 RealSense를 시뮬에서처럼 다룰 수 있나? 그리퍼는 왜 열리지 않나?",
    "답 :",
    "- 로봇 상태 읽기, 카메라 연결, 점구름에서 책상 제거와 부품 나누기는 됨",
    "- 그리퍼는 컨트롤러의 끝단 출력까지 명령대로 바뀌므로, 원인을 출력 뒤(커넥터, 케이블, 그리퍼)로 좁힘",
    "근거 :",
    "- 끝단 출력값이 명령대로 바뀜(열기 [1, 0], 닫기 [0, 1]). 출력을 켜도 꺼도 손가락이 똑같이 자유롭게 움직임 (②쪽)",
    "- 점구름: RANSAC 평면 제거 + DBSCAN으로 떨어진 부품은 나뉘고 붙은 부품은 한 덩어리가 됨 (①쪽)",
    "아직 모르는 것 :",
    "- 끝단 커넥터 핀 전압을 재지 않아서 '신호가 그리퍼까지 가지 않는다'는 아직 추정 (12/01에 끝단 케이블 단선 의심을 찾음, 261207 노트)",
    "- 붙은 부품을 하나씩 나누는 2D 단계가 없어서, 지금 점구름 처리로는 부품이 붙어 있으면 자세를 구할 수 없음",
    "이번 노트의 구성 :",
    "- 빈피킹 과제와 직접 관계없는 공장 로봇 시뮬레이션과 Qwen 로봇팔 공부는 뒤쪽 '부가 활동'으로 옮김",
])

# 2: daily log
slide, y = page("날짜별 보고 (11/24 ~ 11/30)")
table(slide, [
    ["날짜", "한 일"],
    ["11/24 (화)",
     "실제 Lite6 연결 (유선 192.168.1.x), 상태 보고 포트로 state, 에러, 관절각, 설정값 읽기\n"
     "RealSense D435if 연결 (USB 3), ROS 2 카메라 노드 실행, K 행렬 확인\n"
     "그리퍼가 열리지 않는 문제 진단 (출력 신호 정상, 케이블과 핀 점검)\n"
     "멘토님 Studio 설정을 건드리지 않는 개인 실험 페이지 작성 (상태 보기, 그리퍼, 팔 조그)\n"
     "Isaac Sim으로 카메라 위치 비교, 카메라 고정 브래킷 설계\n"
     "점구름에서 책상 평면 제거와 부품 덩어리 나누기 실습, Studio 파이썬 예제 읽기"],
    ["11/27 (금)",
     "Qwen 로봇팔에 쓸 reBot B601 설정: LeRobot 0.6.2 호환 패치, 리더 암 텔레옵, 영점 캘리브레이션"],
    ["11/28 (토)",
     "Isaac Sim 공장 장면 구성 (창고, AMR, 스테이션 A, B, C, 싣고 내리는 팔 2대, 컨베이어)\n"
     "음성 AI가 부르는 MCP 서버와 ROS 2 연결 (/cmd_vel, /odom, /work_enable)"],
    ["11/29 (일)",
     "화재 시나리오 (불 모양 조정, Spot 출동, 분사, 복귀), 주문과 화재가 겹칠 때 동작 확인\n"
     "Qwen 로봇팔 계획기 코드 뼈대 작성"],
    ["11/30 (월)",
     "Qwen 로봇팔: 환경 점검 스크립트, 동작 명세(actions.md), 물체 카드와 집안 규칙 문서\n"
     "공장 로봇 시뮬레이션 코드 정리"],
], y, [1.2, 5.7])

# 3: real Lite6 and the camera
slide, y = page("한 내용 ①: 실제 Lite6 연결, RealSense, 점구름 (11/24)", [
    "실제 로봇 연결 :",
    "- 노트북 유선을 로봇과 같은 대역(192.168.1.x)으로 맞춰 연결",
    "- 상태 보고 포트(30001, 30002)를 읽기만 해서 state, 에러, 관절각, 토크, 설정값 확인 (설정은 바꾸지 않음)",
    "- 설정을 바꾸면 state 5가 되어 명령이 안 먹고 set_state(0)이 다시 필요함 (UFactory 예제 0003과 같은 이유)",
    "RealSense D435if :",
    "- USB 2로 잡히면 해상도와 fps가 제한됨. 다시 꽂아 USB 3(5000Mbps)로 연결",
    "- ROS 2 카메라 노드 실행, K 행렬(fx 604.7, cx 326.3 등)로 픽셀을 3D 점으로 바꿈",
    "- 썬더볼트 포트의 USB 컨트롤러 오류로 카메라가 끊긴 것을 커널 로그로 찾음",
    "점구름 처리 :",
    "- 작업 영역 자르기 -> 점 줄이기 -> RANSAC으로 책상 평면 제거 -> DBSCAN으로 부품 덩어리 나누기",
    "- 붙어 있는 부품은 한 덩어리로 합쳐짐. 2D로 부품을 하나씩 나누는 단계가 왜 필요한지 직접 확인",
])
y = pictures_row(slide, ["cam_rgbd.png"], y, 2.2, ["RealSense 컬러와 depth (파랑 가까움, 빨강 멂)"])
pictures_row(slide, ["pointcloud.png"], y + 0.05, 2.4, ["점구름: 작업 영역 -> 파랑 = 책상 평면 -> 색마다 부품 덩어리 하나"])

# 4: gripper diagnosis and my own test page
slide, y = page("한 내용 ②: 그리퍼 진단, 개인 실험 페이지 (11/24)", [
    "개인 실험 페이지 :",
    "- 멘토님 Studio 설정은 건드리지 않고 노트북에서만 여는 페이지를 따로 만들어 진행",
    "- 상태 보기(1초마다), 그리퍼 출력 버튼, 공식 SDK 함수 버튼, 실제 팔 조그(60초 잠금 해제, 5mm, 범위 제한)",
    "- 설정을 바꾸는 함수는 코드에서 막고, 끌 때 출력을 0으로 되돌림",
    "그리퍼가 열리지 않는 문제 :",
    "- 신호 경로(버튼 -> 컨트롤러 -> 끝단 출력 -> 케이블 -> 그리퍼)를 나눠 가운데 값부터 확인",
])
tshp = table(slide, [
    ["확인한 것", "결과"],
    ["로봇 상태, 명령 결과", "에러 0, state 2, code 0"],
    ["끝단 출력값 (명령 뒤 다시 읽음)", "명령대로 바뀜 (열기 [1, 0], 닫기 [0, 1])"],
    ["끝단 종류 설정 xArm Gripper -> Lite Gripper 임시 변경 (저장 안 함, 바로 원복)", "변화 없음"],
    ["케이블 양쪽, 커넥터 핀, 전원을 끄고 다시 연결", "이상 없음"],
    ["출력을 켰을 때와 껐을 때 손가락을 손으로 움직여 봄", "똑같이 자유롭게 움직임"],
    ["결론", "신호가 그리퍼 모터까지 가지 않음. 끝단 커넥터 1-5번 핀 전압 측정 필요 (멘토님과)"],
], y, [4.1, 2.8])
note_top = y + sum(r.height for r in tshp.table.rows) / 914400 + 0.15
note = slide.shapes.add_textbox(Inches(0.3), Inches(note_top), Inches(6.9), Inches(0.5))
note.text_frame.word_wrap = True
note.text_frame.text = ("확인 중 RS485 읽기 요청에 대답하는 장치가 없어 C19(끝단 통신 에러)가 한 번 났고 Clear Error로 "
                        "복구함. 읽기 요청도 공용 장비를 멈출 수 있다는 것을 배움.")
for run in note.text_frame.paragraphs[0].runs:
    run.font.size, run.font.name = Pt(10), "Dotum"

# 5: camera placement and mounts
slide, y = page("한 내용 ③: 카메라 배치 비교, 고정 방법 (11/24)", [
    "Isaac Sim으로 카메라 위치 비교 :",
    "- 실제 카메라와 같은 화각으로 후보 위치마다 렌더링해 보이는 부품 수, 로봇 팔에 가리는 비율, depth 최소 거리(0.3m)를 비교",
    "- 프레임에 달 수 있는 자리 기준으로 RealSense는 왼쪽 위 막대(팔에 가리는 비율 11%), C270은 앞-왼쪽 기둥 0.45m가 가장 좋았음",
    "고정 방법 :",
    "- 프레임에 높이 다는 건 어려워서 RealSense는 로봇 손목에 다는 방식(eye-in-hand)으로 바꿈",
    "- 손목에 이미 있는 카메라 판에 M3 나사 2개로 다는 게 가장 간단 (나사 필요). 안 맞을 때를 위해 손목 링 STL도 설계",
    "- 그리퍼 몸통 지름(75mm)은 UFactory 공식 3D 모델에서 재서 링 크기를 정함. C270은 개인 거치대로 고정 예정",
])
y = pictures_row(slide, ["cam_layout.png"], y, 2.3, ["카메라 위치 (파랑 RealSense, 빨강 C270)"])
pictures_row(slide, ["mounts.png"], y + 0.05, 2.0, ["손목 링 STL과 그리퍼 몸통에 끼운 모습 (검정 = D435)"])

# 6: Isaac Sim factory robots (Rokid)
slide, y = page("부가 활동 ①: Isaac Sim 공장 로봇 (음성 명령, 화재 대응)", [
    "구성 :",
    "- 음성 AI(Agora) -> MCP 서버(도구 5개) -> ROS 2 -> Isaac Sim 6.2 공장",
    "- 공장: 창고, AMR 1대, 스테이션 A, B, C, 싣고 내리는 팔 2대, 컨베이어, 팔레트",
    "- 주문 한 건: AMR이 B에서 상자를 싣고 C에 내림 (약 26 ~ 29초)",
    "화재 대응 :",
    "- AMR이나 팔에 불이 나면 소화기를 멘 Spot이 출동 -> 분사 -> 복귀",
    "- 불이 난 동안에는 이동, 주문 명령을 거절하고 모든 응답 끝에 화재 안내를 붙임",
    "- Spot 걷기 정책이 물리 주기 1/500초를 요구해서 fps가 70 ~ 100에서 32 ~ 40으로 떨어짐",
    "안경 화면(HUD)용 상태 :",
    "- GET /status(JSON)로 로봇 위치, 주문, 화재 단계를 안경 화면에 보여 줄 수 있게 함",
    "한계 :",
    "- AMR과 Spot은 직선으로만 이동(장애물 회피 없음), 상자는 물리로 집지 않고 위치를 붙여 옮기는 연출",
])
pictures_row(slide, ["rokid_amr.png", "rokid_all.png"], y, 1.9,
             ["AMR이 B 스테이션에서 상자를 싣고 이동", "화재 후 복귀한 Spot과 주문 처리 중인 장면"])
APPENDIX.append(slide)

# 6-2: control structure of the factory robots
slide, y = page("부가 활동 ①-2: 공장 로봇 관제 구조", [
    "- 명령: 음성 -> MCP 도구 -> ROS 2로 AMR 속도와 팔 작업 허가를 1초에 20번 보냄. 끊기면 팔이 0.5초 안에 멈춤",
    "- 상태: 위치, 상자, 화재 단계를 모아 음성 답변과 안경 화면(/status, 롱폴링)으로 보냄. /odom이 2초 끊기면 연결 끊김으로 봄",
    "- 화재: Fire 버튼이나 /fire_alarm으로 발생 -> Spot 출동, 분사, 복귀 단계를 /fire로 알림 -> 그동안 이동과 주문을 거절",
    "- 정리: 로봇끼리는 ROS 2, 바깥(음성, 안경)과는 HTTP로 나눔. MQTT는 쓰지 않았고, 실제 공장 관제 시스템과 연결한다면 "
    "/status 내용을 MQTT로 보내는 다리를 붙이는 방식을 생각할 수 있음",
])
w, h = Image.open(IMG / "control.png").size
fh = min(10.1 - y, 7.0 * h / w)
slide.shapes.add_picture(str(IMG / "control.png"), Inches((7.5 - fh * w / h) / 2), Inches(y), Inches(fh * w / h), Inches(fh))
APPENDIX.append(slide)

# 7: Qwen robot arm planner (study for FutureX)
slide, y = page("부가 활동 ②: Qwen 로봇팔 계획기 공부 (퓨처렉스 연구 준비)", [
    "목표 :",
    "- 다시 학습하지 않고 말 한마디로 규칙을 바꾸는 가정 돌봄 로봇팔",
    "- 예: \"아침약 줘\" -> 말한 사람과 시간대에 맞는 약통을 트레이에서 꺼내 그 사람 바구니에 줌. 규칙 문서만 고치면 "
    "행동이 바뀜",
    "구성 :",
    "- 음성(Agora) -> 서버 -> 검색(AutoRAG: 물체 카드, 집안 규칙, 동작 목록) -> Qwen 계획(JSON) -> 코드 검증 -> 로봇 "
    "실행 -> 카메라로 성공 확인",
    "- 검증을 통과하지 못한 계획은 실행하지 않고, 정지 명령은 검색과 계획을 건너뛰고 바로 실행",
    "- 로봇은 Seeed reBot B601(6축 + 평행 그리퍼). 집기와 놓기는 학습된 정책이 아니라 리더 암으로 기록한 자세로 이동",
    "진행 :",
    "- 환경 점검 스크립트 (Qwen 모델, JSON Schema 모드, Qwen-VL, AutoRAG, LeRobot 순서로 확인)",
    "- 동작 명세(actions.md), 물체 카드 3개, 집안 규칙 문서 작성",
    "- reBot B601: LeRobot 0.6.2 호환 패치, 리더 암 텔레옵, 영점 캘리브레이션 (11/27)",
    "- 테스트는 의존성(jsonschema, python-dotenv)을 설치한 뒤 실행 예정",
    "빈피킹과 이어지는 점 :",
    "- 검색 -> 계획 -> 검증 -> 실행 -> 확인 구조가 빈피킹의 촬영 -> 인식 -> 잡기 선택 -> 이동 -> 확인과 같은 모양",
    "- 규칙으로 짠 동작 순서를 말로 바꾸는 연구로 이어 갈 수 있음",
])
APPENDIX.append(slide)

# 8: plan vs. result, and what I felt
slide, y = page("계획 대비 진행 (11/23 주)")
tshp = table(slide, [
    ["계획 (11/23 주)", "결과"],
    ["부품(펌프 커버, 사이드 플레이트) CAD -> USD, Isaac Sim에 넣기", "못 함 (CAD 아직 못 받음). 대신 실제 부품을 RealSense로 찍어 점구름으로 확인"],
    ["카메라 설정", "실제 RealSense 연결 완료, Isaac Sim에서 카메라 배치 비교"],
    ["시뮬레이션에서 비전 데이터 뽑기", "카메라 배치용 렌더링까지 (학습용 데이터셋은 아직)"],
    ["6D pose 예제 실행", "점구름 전처리(책상 제거, 덩어리 나누기)까지. CAD 맞추기(ICP)는 아직"],
    ["그리핑 각도 정하기", "못 함 (그리퍼가 동작하지 않아 진단 중)"],
    ["(추가) 실제 Lite6 연결, 팔 조그", "완료"],
], y, [3.5, 3.4])
table_bottom = y + sum(r.height for r in tshp.table.rows) / 914400
felt = slide.shapes.add_textbox(Inches(0.3), Inches(table_bottom + 0.3), Inches(6.9), Inches(2.5))
felt.text_frame.word_wrap = True
FELT = [  # 12/13: drafts from what the pages record; the feelings themselves are the author's to write
    f"{DRAFT} 공용 장비라 설정을 바꾸지 않는 개인 페이지부터 만들고 신호 경로를 가운데부터 나눠 봤습니다. 그런데 읽기 요청 하나로도 "
    "C19 에러가 나서, 읽기만 하면 안전하다는 생각이 틀렸다는 것을 알았습니다.",
    f"{DRAFT} 시뮬레이션에서는 없던 USB 속도, 썬더볼트 포트 오류, 그리퍼 고장이 실제 장비에서는 먼저 나왔습니다. 실물 작업은 "
    "이런 시간을 일정에 넉넉히 넣어야 한다고 느꼈습니다.",
    f"{DRAFT} 음성과 LLM으로 로봇을 움직여 보니, AI가 로봇을 직접 움직이기보다 정해진 도구만 부르고 정지와 위험한 동작은 "
    "코드에서 막는 구조가 필요하다고 느꼈습니다.",
]
for i, line in enumerate(["느낀 점"] + [f"- {f}" for f in FELT]):
    para = felt.text_frame.paragraphs[0] if i == 0 else felt.text_frame.add_paragraph()
    run = para.add_run()
    run.text = line
    run.font.name, run.font.size, run.font.bold = "Dotum", Pt(13 if i == 0 else 11), i == 0
    run.font.color.rgb = RED if TODO in line or DRAFT in line else RGBColor(0, 0, 0)
    para.space_before = Pt(6 if i < 2 else 14)

# 9: next week
slide, y = page("다음 주 계획 (12/01 주)", [
    "- 금요일 회의에서 이번 주 진행과 그리퍼 진단 결과를 공유",
])
table(slide, [
    ["분야", "할 일"],
    ["그리퍼", "멘토님과 끝단 커넥터 전압 측정 (출력0을 켰을 때 1-5번 핀 약 24V인지) -> 원인 확정 후 수리나 교체"],
    ["카메라", "M3 나사로 RealSense를 손목에 고정 -> 손목 카메라 hand-eye 보정"],
    ["비전", "점구름 덩어리에 CAD 맞추기(ICP)로 6D pose 구하기, 실제 부품 사진 모으기 시작"],
    ["시뮬레이션", "카메라로 만든 3D 장면을 Isaac Sim에 넣고 피킹 시험 (백그라운드로 실행)"],
    ["Qwen 로봇팔", "텍스트 명령으로 검색 -> 계획 -> 검증 흐름을 모의 모드로 완성 (퓨처렉스 연구 준비)"],
], y, [1.3, 5.6])

# 10: code pictures
slide, y = page("코드 사진: MCP 도구, 점구름 처리")
y = pictures_row(slide, ["code_rokid.png"], y, 3.6, ["음성 AI가 부르는 주문 접수 도구 (로봇 연결, 화재, 중복 주문 확인)"])
pictures_row(slide, ["code_pc.png"], y + 0.1, 2.4, ["점구름: 점 줄이기, 책상 평면 제거, 부품 덩어리 나누기"])

# team flow chart legend
for suffix in (";71;p11", ";72;p11", ";73;p11"):
    sp = shape(s8, suffix)._element
    sp.getparent().remove(sp)
for suffix, text in ((";76;p11", "완료  실제 Lite6 연결, RealSense 연결, 점구름 전처리, 카메라 배치 비교"),
                     (";77;p11", "진행예정  그리퍼 전압 측정, 손목 카메라 hand-eye 보정, 6D pose(ICP)")):
    label = shape(s8, suffix)
    set_text(label, text)
    label.width = Inches(6.2)
    for run in label.text_frame.paragraphs[0].runs:
        run.font.size = Pt(12)

for sl in APPENDIX:  # 12/13: 부가 활동 pages go after the code pictures (the team chart is moved last below)
    move_slide(prs, [s.slide_id for s in prs.slides].index(sl.slide_id), len(prs.slides) - 1)
for idx in (6, 5, 4, 3, 2, 1):
    delete_slide(prs, idx)
move_slide(prs, 1, len(prs.slides) - 1)
for slide in prs.slides:
    frames = [sh.text_frame for sh in slide.shapes if sh.has_text_frame]
    frames += [c.text_frame for sh in slide.shapes if sh.has_table for row in sh.table.rows for c in row.cells]
    for tf in frames:
        for para in tf.paragraphs:
            for run in para.runs:
                run.text = run.text.replace("→", "->").replace(" · ", ", ").replace("·", ", ")
prs.save(OUT)
print("saved", OUT, len(prs.slides), "slides")
