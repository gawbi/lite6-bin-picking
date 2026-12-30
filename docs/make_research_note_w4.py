"""Research note for 12/01 ~ 12/07 -> research_note/261207_KGB.pptx, on the mentor's template (261026_JHW.pptx).

Same layout and helpers as make_research_note_w3.py. Pictures are prepared here from:
    ~/my_lite6_lab/real2sim/out (12/01 camera, part measurement, Isaac Sim picking, tolerance test)
      board_window.jpg was drawn beforehand with board_distance.measure() on capture 20261201_160459 (needs cv2)
    ~/my_lite6_lab/binpick_stl/gear_part.stl (part CAD), ~/Downloads/IMG_2894.jpeg (phone photo of the part)
    ~/화낙로봇 (FANUC line in Isaac Sim, 12/01 ~ 12/03: film/ pictures, README numbers, pose_fit.py)
    ~/로키드안경 (Agora x Rokid hackathon, Voice Factory, 12/06: 캡처/발표슬라이드, 캡처/발표영상, server.py)
    ~/lite6_project/.venv_docs/bin/python make_research_note_w4.py
Items only the user knew (12/02 ~ 12/07, Qwen arm, hackathon 2nd place) were filled in with the user on 12/07; no red cells remain.
"""

import copy
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

HOME = Path.home()
DOCS = Path(__file__).resolve().parent
NOTE_DIR = DOCS.parent / "research_note"
TEMPLATE = NOTE_DIR / "261026_JHW.pptx"
OUT = NOTE_DIR / "보완본" / "261207_KGB.pptx"  # 12/13 보완본; originals in docs/backup_261213_before_depth
IMG = DOCS / "research_note_images" / "w4"
R2S = HOME / "my_lite6_lab" / "real2sim"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
TABLE_GRID = "{5940675A-B579-460E-94D1-54222C63F5DA}"
RED = RGBColor(0xC0, 0x00, 0x00)
TODO = "(직접 작성)"
APPENDIX = []  # 12/13: non-task pages, moved to the back
MONO = "/usr/share/fonts/truetype/nanum/NanumGothicCoding.ttf"

PROJECT = "한성대 인턴십 - 빈피킹"
OBJECTIVE = [
    "(세부 목적 정리)",
    "RealSense 고정, 보드 기준으로 부품 위치와 회전 측정",
    "실측 장면을 Isaac Sim에 옮겨 새 손끝으로 집기 시뮬레이션",
    "허용 오차 확인, 실제 로봇 이동 준비 (그리퍼 케이블, hand-eye)",
    "화낙 로봇 공장 라인 시뮬레이션 (CNC, 용접, 빈피킹, 출하)",
    "해커톤 2위: 안경 음성으로 공장 로봇을 움직이는 Voice Factory (1인 출전)",
]
AUTHOR = "김광빈"
DATE = "2026.12.07"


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


def part_cad():
    """gear_part.stl as a shaded 3D view (matplotlib), for the slide next to the phone photo."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import trimesh
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    mesh = trimesh.load(HOME / "my_lite6_lab/binpick_stl/gear_part.stl")
    light = np.array([0.3, -0.5, 0.8]) / np.linalg.norm([0.3, -0.5, 0.8])
    shade = 0.30 + 0.62 * np.clip(mesh.face_normals @ light, 0, 1)
    colors = np.c_[shade, shade, shade * 1.03, np.ones_like(shade)].clip(0, 1)
    fig = plt.figure(figsize=(5, 4.2), dpi=200)
    ax = fig.add_subplot(projection="3d")
    ax.add_collection3d(Poly3DCollection(mesh.vertices[mesh.faces], facecolors=colors, edgecolor="none"))
    ax.set_xlim(-20, 20), ax.set_ylim(-20, 20), ax.set_zlim(-13, 27)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=38, azim=-60)
    ax.axis("off")
    fig.savefig(IMG / "part_cad.png", bbox_inches="tight", pad_inches=0.02, facecolor="white")
    plt.close(fig)


def make_pictures():
    IMG.mkdir(parents=True, exist_ok=True)
    out = R2S / "out"
    fit(out / "board_window.jpg", "board_window.png")
    yc = Image.open(out / "yaw_check.png").convert("RGB")      # 4 tiles + 1 tile below -> one row of 5
    t = yc.width // 4
    row = Image.new("RGB", (5 * t, t), "white")
    for k, (x, y) in enumerate([(0, 0), (t, 0), (2 * t, 0), (3 * t, 0), (0, t)]):
        row.paste(yc.crop((x, y, x + t, y + t)), (k * t, 0))
    row.save(IMG / "measure.png")
    photo = ImageOps.exif_transpose(Image.open(HOME / "Downloads/IMG_2894.jpeg")).convert("RGB")
    photo.crop((829, 1523, 1949, 2643)).resize((800, 800)).save(IMG / "part_photo.png")
    part_cad()
    fit(out / "pick_sim_first.png", "real_vs_sim.png", 1920)
    sheet = Image.open(out / "pick_sim_sheet.png").convert("RGB")
    sheet.crop((0, 0, 1920, 720)).save(IMG / "grip.png")                 # P0 grasp + release, 3 views each
    sheet.crop((640, 0, 1280, 360)).save(IMG / "cover.png")              # oblique view of the grasp
    fit(out / "tolerance/summary.png", "tolerance.png")
    fit(out / "touch_targets.png", "touch_targets.png")
    fanuc = HOME / "화낙로봇"
    fit(fanuc / "film/look/scout/line_1.png", "fanuc_line.png")
    import subprocess
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "2.5", "-i", str(fanuc / "film/ship/bin_pick.mp4"),
                    "-frames:v", "1", str(IMG / "fanuc_binpick_raw.png")], check=True)  # GraspGenX candidates over the bin
    fit(IMG / "fanuc_binpick_raw.png", "fanuc_binpick.png")
    (IMG / "fanuc_binpick_raw.png").unlink()
    fit(fanuc / "film/coupon/scout/lines_2.png", "fanuc_seam.png")
    fit(fanuc / "film/weld/scout/weave_macro_1.png", "fanuc_weave.png")
    portfolio = HOME / "로키드안경/캡처/발표영상/VoiceFactory_portfolio.mp4"
    for sec, name in ((66, "vf_live"), (139, "vf_fire")):   # live commands + server log; fire waiting for approval
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(sec), "-i", str(portfolio),
                        "-frames:v", "1", str(IMG / f"{name}_raw.png")], check=True)
        fit(IMG / f"{name}_raw.png", f"{name}.png")
        (IMG / f"{name}_raw.png").unlink()
    code_picture(fanuc / "pose_fit.py", 115, 132, "code_icp.png",
                 "화낙로봇/pose_fit.py  (점구름에 CAD를 맞추는 point-to-plane ICP)")
    code_picture(HOME / "로키드안경/server.py", 386, 399, "code_fire.png",
                 "로키드안경/server.py  (사람이 승인해야 소방 로봇이 출동하는 MCP 도구)")
    code_picture(R2S / "part_yaw.py", 78, 102, "code_yaw.png",
                 "part_yaw.py  (위에서 본 모습으로 펴서 열쇠 구멍과 슬릿 무늬 맞추기)")
    code_picture(R2S / "pick_sim.py", 336, 362, "code_tips.png",
                 "pick_sim.py  (새 손끝 충돌체, 로봇 몸체와 장면을 나누는 충돌 그룹)")


# ---- helpers (same as make_research_note_w3.py) ----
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


def below_table(shp):
    """12/13: bottom of a table (inches) plus a gap."""
    return shp.top / 914400 + sum(r.height for r in shp.table.rows) / 914400 + 0.2


def notes_box(slide, lines, y):
    """12/13: more bullets below a table, in the look of the page() text (same as notes() in make_research_note_w5.py)."""
    lines = [x for i, l in enumerate(lines) for x in ([""] if i and l.endswith(":") else []) + [l]]
    box = slide.shapes.add_textbox(Inches(0.3), Inches(y), Inches(6.9), Inches(0.2 * sum(text_lines(l, 7.0) for l in lines) + 0.1))
    box.text_frame.word_wrap = True
    for i, line in enumerate(lines):
        para = box.text_frame.paragraphs[0] if i == 0 else box.text_frame.add_paragraph()
        run = para.add_run()
        run.text = line
        run.font.size, run.font.name, run.font.bold = Pt(10), "Dotum", line.endswith(":")
    assert y + box.height / 914400 <= 10.1, f"notes run off the page: {y + box.height / 914400:.2f}in"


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



if not all((IMG / n).exists() for n in ("vf_live.png", "vf_fire.png", "cover.png", "code_yaw.png")):  # shortcut: the Voice Factory source video is gone, reuse the saved pictures; delete them to rebuild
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
    "이번 주(12/01 ~ 12/07)에는",
    " 화요일에 RealSense를 작업대 위에 고정하고 체커보드로 카메라 위치를 잡았습니다. 트레이 안 부품의 위치와 회전각을 "
    "사진에서 재는 방법을 만들었고, 같은 장면을 연속으로 찍었을 때 0.3 ~ 0.7mm 안으로 같게 나왔습니다.",
    " 잰 장면을 Isaac Sim에 그대로 옮겨서 새 손끝(닫으면 7mm 핀)으로 육각 구멍 안쪽을 잡아 바구니로 옮기는 "
    "시뮬레이션을 했고, 부품 5개 모두 성공했습니다. 위치 오차를 일부러 넣어 보니 믿을 수 있는 한계는 2.7mm였습니다.",
    " 그리퍼는 끝단 케이블에서 선 1 ~ 2가닥이 끊어진 것 같아 멘토님께 수리를 여쭤봤습니다. 수리를 기다리는 동안 "
    "다음 주는 시뮬레이션에서 GraspGen 파지 후보로 부품을 집는 쪽을 먼저 하겠습니다.",
    " 수요일과 목요일에는 화낙 로봇 3대로 CNC 가공, 용접, 빈피킹, 출하까지 도는 공장 라인을 Isaac Sim에 만들었고, "
    "일요일에는 Agora x Rokid 해커톤에 안경에 말 한마디로 공장 로봇을 움직이는 Voice Factory로 혼자 나가 2위를 받았습니다.",
], lambda i: [0, 1, 2][i] if i < 3 else 2)
pic1 = shape(s1, ";22;p1")
replace_picture(s1, pic1, IMG / "cover.png")
caption1 = shape(s1, ";23;p1")
set_text(caption1, "Isaac Sim: 새 손끝으로 부품을 집어 바구니로 옮기는 장면")
caption1.top = Inches(7.45)                     # under the 4-paragraph summary
caption1.text_frame.margin_top = caption1.text_frame.margin_bottom = 0   # template inset pushed the text onto the picture
caption1.width = Inches(6.5)                      # the template box is narrow; keep the caption on one line
caption1.left = (prs.slide_width - caption1.width) // 2
pic1.top, pic1.height = Inches(7.8), Inches(1.95)
pic1.width = int(pic1.height * 1280 / 720)
pic1.left = (prs.slide_width - pic1.width) // 2

# 12/13 보완: the week in four lines
page("이번 주 요약: 질문 -> 답 -> 근거", [
    "질문 :",
    "- 카메라로 잰 부품 위치로 실제처럼 집을 수 있나? 위치 오차를 얼마까지 견디나?",
    "답 :",
    "- 보드 기준으로 잰 부품 위치는 반복해서 0.3 ~ 0.7mm 안으로 같고, 그 위치로 시뮬에서 5개를 모두 집음",
    "- 믿을 수 있는 위치 오차 한계는 2.7mm (핀과 육각 구멍의 이론 여유). 여유를 두고 오차 합 2mm를 목표로 둠",
    "근거 :",
    "- 연속 3장 측정 (②쪽), 집기 5 / 5 (③쪽), 노린 곳 오차 1 ~ 4mm에서 5 / 5, 5mm 3 / 5, 6mm 2 / 5 (④쪽)",
    "아직 모르는 것 :",
    "- 시험마다 5개라 성공률로는 말할 수 없음. 5번 모두 성공해도 실패율이 45%까지일 수 있음(95% 신뢰). 한계를 성공 횟수가 아니라 "
    "이론 여유로 정한 이유",
    "- 카메라-로봇 연결(hand-eye)과 로봇 정밀도를 재지 않아서 오차 예산 2mm 중 측정만 채워져 있음",
    "- depth가 PnP보다 5mm 멀게 나오는 원인을 모르고 사진마다 빼서 씀. 원인 후보와 가릴 실험은 ①-2쪽",
    "이번 노트의 구성 :",
    "- 화낙 공장 라인(⑥)은 빈피킹 셀과 같은 구조라 본문에 두고, 해커톤과 SO-101 실험은 뒤쪽 '부가 활동'으로 옮김",
])

# 2: daily log
slide, y = page("날짜별 보고 (12/01 ~ 12/07)")
table(slide, [
    ["날짜", "한 일"],
    ["12/01 (화)",
     "RealSense D435IF 연결 (케이블 교체, IMU용 udev 규칙), 작업대 위 위치로 고정\n"
     "Zivid 보드(ArUco + 체커보드)로 카메라 위치와 거리 측정, depth 치우침 보정\n"
     "부품 CAD 제작(실측 + 사진) -> USD, 실제 사진과 같은 시점으로 Isaac Sim 렌더링\n"
     "부품 위치, 회전 측정 방식 변경 (위에서 본 무늬 맞추기), 반복 측정 확인\n"
     "그리퍼 끝단 케이블 단선 의심 발견, hand-eye용 보드 터치 도구 작성\n"
     "Isaac Sim 집기 시뮬레이션 (새 손끝, 손가락 물리), 허용 오차 시험\n"
     "멘토님께 보낼 진행 보고 문서 작성\n"
     "화낙 로봇: FANUC URDF 들여오기, 기구학 코드와 시험, CNC, 용접, 화재 장면 시험"],
    ["12/02 (수)",
     "화낙 로봇: Robotiq 2F-140 그리퍼, 제품(베이스 + 리브) 설계, 설비 겉모습, GraspGenX 파지 서버, 음성과 안경 화면 서버"],
    ["12/03 (목)",
     "화낙 로봇: 점구름으로 제품 자세 추정(ICP), 빈피킹 파지 시험, 토치 카메라로 용접선 측정과 보정, 가접, 최종 영상"],
    ["12/04 (금)", "SO-101 로봇팔 피킹 실험 (부가 활동, 뒤쪽 부록)"],
    ["12/06 (일)", "Agora x Rokid 해커톤 Voice Factory (부가 활동, 뒤쪽 부록)"],
    ["12/07 (월)", "Qwen 로봇팔: AutoRAG 검색 색인 만들기 (물체 카드, 집안 규칙, 동작 목록)\n"
                   "실물은 일부러 약통처럼 집기 쉬운 물체로 시험, 시뮬에서는 자동차 공장 부품으로 시험"],
], y, [1.2, 5.7])

# 3: camera and board
slide, y = page("한 내용 ①: 카메라 고정과 보드 기준 측정 (12/01)", [
    "RealSense D435IF :",
    "- 케이블을 바꿔 가며 연결. 지금 케이블은 USB 2라 컬러 1280x720, 10fps로 사용 (USB 3 케이블 필요)",
    "- IMU 장치 권한 때문에 udev 규칙 설치. 화면이 잘려 보여서 해상도를 바꿔 넓게 보고, 작업대 위 위치로 고정",
    "보드 기준 좌표 :",
    "- Zivid 보드(ArUco ID 239, 체커 코너 20개)로 카메라 자세를 구하고 부품, 바구니, 로봇 위치를 모두 보드 기준으로 잼",
    "- 보드 중심까지 524.6mm, 재투영 오차 0.40px. depth가 PnP보다 약 5mm 멀게 나와서(사진마다 4.7 ~ 5.8mm) 사진마다 "
    "잰 만큼 뺌",
    "- 케이블이 가린 코너는 1px 넘게 어긋나서 자동으로 빼고 다시 계산",
    "- 카메라가 2.5px 밀렸을 때도 보드 기준 부품 위치는 0.3mm 안으로 같았음. 그래서 보드는 고정해 둠",
])
pictures_row(slide, ["board_window.png"], y, 3.9,
             ["카메라 화면: 체커보드 코너, 모서리 0/3/16/19, 마커 거리, 아래 줄은 모서리 코너의 카메라 좌표(mm)"])

# 3-2 (12/13 보완): why depth reads 5mm long
slide, y = page("한 내용 ①-2: depth가 5mm 멀게 나온 원인 후보와 가릴 방법", [
    "무엇이 보였나 :",
    "- 보드 중심까지 PnP로 524.6mm인데 depth는 사진마다 4.7 ~ 5.8mm 더 멀게 나옴. 지금은 사진마다 잰 만큼 빼서 씀",
    "- 빼는 값이 거리와 위치마다 같다는 보장이 없음. 카메라를 옮기거나 높이가 다른 부품을 재면 이 보정이 틀릴 수 있음",
    "원인 후보 (아직 시험 전) :",
])
y = below_table(table(slide, [
    ["후보", "이 후보라면 보일 모습", "가릴 방법"],
    ["① 기준점 차이: PnP는 컬러 카메라 중심, depth는 depth 카메라 기준. 정렬(align)이나 공장 외부 파라미터가 어긋남",
     "거리가 바뀌어도 차이가 거의 일정", "보드를 약 350, 525, 700mm에 두고 차이를 잼"],
    ["② depth 비율 오차: 1%만 틀려도 525mm에서 약 5mm", "차이가 거리에 비례", "같은 세 거리 시험에서 차이 / 거리가 일정한지 봄"],
    ["③ PnP 쪽 오차: 초점거리(fx, fy)가 1% 틀리면 PnP 거리도 1% 틀림. depth가 맞을 수도 있음",
     "②와 구별이 안 됨", "자로 잰 거리나 높이를 아는 블록으로 둘 중 어느 쪽이 맞는지 봄. 체커보드로 내부 파라미터를 다시 구함"],
    ["④ 보드 표면: 검은 칸과 인쇄 면 반사가 스테레오 매칭을 흐림", "칸 색에 따라 depth가 다름",
     "흰 칸과 검은 칸의 depth를 따로 평균. 무광 종이를 붙여 비교"],
    ["⑤ 켠 직후 온도 변화: 사진마다 1.1mm 흔들림의 원인일 수 있음", "켠 뒤 시간에 따라 차이가 변함", "켠 직후부터 30분 동안 같은 장면을 반복 측정"],
], y, [2.6, 1.9, 2.4], font_pt=9))
notes_box(slide, [
    "결과에 따라 할 일 :",
    "- 일정하면 상수로 빼도 됨(①). 거리에 비례하면 depth 비율이나 내부 파라미터 보정(②, ③). 색에 따라 다르면 보드 대신 테이블 면으로 보정(④)",
    "- 숫자만 보면 ②가 맞아떨어지지만(1% ≈ 5mm), 시험 전이라 원인으로 쓰지 않음",
    "왜 그때는 빼고 넘어갔나 (고려한 것) :",
    "- 부품이 한 층으로 평평하게 놓여 있어 높이 차가 작았고, 이번 주 목표는 위치와 회전 측정이었음. 높이가 다른 부품을 쌓거나 "
    "6D pose로 넘어가면 이 가정이 깨지므로 그 전에 원인을 가려야 함",
], y)

# 4: part CAD and measurement
slide, y = page("한 내용 ②: 부품 CAD와 위치, 회전 측정 (12/01)", [
    "부품 CAD :",
    "- CAD가 없어서 캘리퍼스 실측(지름 38mm, 두께 14mm)과 윗면 사진으로 직접 만듦. 돌기 10개, 열쇠 구멍 슬릿 10개, "
    "관통 육각 구멍(맞변 12.4mm)",
    "- STL -> USD(강체, 질량 약 81g, 충돌체)로 바꿔 Isaac Sim에 넣음",
    "위치와 회전 측정 :",
    "- 처음에는 어두운 영역의 중심을 썼는데 그림자와 옆면 때문에 3 ~ 4mm 치우침",
    "- 사진을 부품 윗면 높이에서 위에서 본 모습으로 펴고, CAD로 그린 열쇠 구멍과 슬릿 무늬를 정규화 상관으로 맞추도록 "
    "바꿈. 바깥쪽 슬릿은 비스듬히 보이는 옆면 때문에 휘어 보여서 뺌",
    "- 11:40과 13:02 사진이 최대 5.6mm 달라 측정이 흔들린다고 봤는데, 부품별로 겹쳐 보니 그 사이 부품 4개가 실제로 "
    "움직인 것이었음",
    "- 연속 3장으로 다시 재서 위치 0.3 ~ 0.7mm, 슬릿 방향 0.2도 안. 육각 구멍 방향은 아직 불안정",
])
y = pictures_row(slide, ["part_photo.png", "part_cad.png"], y, 1.75, ["실제 부품 윗면 (휴대폰)", "직접 만든 CAD"])
pictures_row(slide, ["measure.png"], y + 0.05, 1.45, ["찾은 결과 (초록 = 슬릿 방향, 노랑 = 육각 구멍)"])

# 5: Isaac Sim picking
slide, y = page("한 내용 ③: Isaac Sim 집기 시뮬레이션 (12/01)", [
    "장면 :",
    "- 카메라로 잰 부품 5개, 트레이, 바구니(지름 189mm, 높이 73mm)를 Isaac Sim에 그대로 옮김",
    "- 로봇 위치는 사진 속 로봇 윤곽에 3D 모델을 맞춰 추정(겹침 82%). 팔이 카메라에 너무 가까워 depth로는 못 잼",
    "새 손끝으로 잡기 :",
    "- 새 손끝 STL을 순정 손가락 자리에 붙임 (가정. 손끝 끝 = 플랜지에서 105.3mm)",
    "- 닫은 7mm 핀을 육각 구멍에 10mm 넣고, 손가락을 하나당 5N으로 벌려 벽을 밀어 마찰로 듦. 바구니 위에서 닫아 놓음",
    "- 5개 모두 성공. 손가락은 5.6 ~ 5.9mm 벌어진 곳에서 벽에 닿았고, 옮기는 동안 손끝 기준 0.2mm 안. 한 개에 약 9.4초",
    "고친 시뮬 문제 :",
    "- 로봇 충돌체가 USD instance 안에 있어서 끄는 코드가 안 들었고, 로봇이 작업대에 4mm 묻혀 밀려 있었음. 충돌 그룹으로 해결",
    "- 부품 자동 충돌체가 육각 구멍을 좁게 만들어서 6조각으로 직접 만듦. 핀 충돌체가 쐐기 모양으로 넓어진 버그도 고침",
])
y = pictures_row(slide, ["real_vs_sim.png"], y, 1.3, ["왼쪽부터 실제 사진, 같은 시점의 시뮬 첫 장면, 두 장을 겹친 것"])
pictures_row(slide, ["grip.png"], y + 0.05, 2.5,
             ["위: 잡아서 들기, 아래: 바구니에 놓기 (실제 카메라 시점, 비스듬한 시점, 손목 근접 카메라)"])

# 6: tolerance test
slide, y = page("한 내용 ④: 허용 오차 시험 (12/01)", [
    "방법 :",
    "- 부품은 측정 위치에 두고 로봇만 1 ~ 6mm 어긋난 곳을 노리게 함 (크기마다 부품 5개, 방향 72도 간격)",
    "결과 :",
    "- 실패는 핀이 부품 윗면에 얹혀 로봇이 8 ~ 10mm 밀려 올라간 경우",
    "- 이론 여유는 2.7 ~ 3.66mm (7mm 핀, 12.4mm 육각). 3 ~ 4mm 성공은 시뮬에서 부품이 옆으로 밀려 들어간 덕분인데, "
    "실제 핀 끝은 평평해서(모따기 없음) 믿기 어려움. 그래서 한계를 2.7mm로 봄",
    "오차 예산 :",
    "- 카메라 측정(0.3 ~ 0.7mm) + 카메라-로봇 연결 + 로봇 정밀도의 합이 2.7mm 안이어야 함. 여유를 두고 2mm 목표",
    "- 카메라-로봇 연결과 로봇 정밀도는 아직 재지 못함",
])
tshp = table(slide, [
    ["노린 곳 오차 (mm)", "1", "2", "2.5", "3", "3.5", "4", "5", "6"],
    ["성공 (5개 중)", "5", "5", "5", "5", "5", "5", "3", "2"],
], y, [1.7] + [0.65] * 8)
y += sum(r.height for r in tshp.table.rows) / 914400 + 0.2
pictures_row(slide, ["tolerance.png"], y, 3.0, ["초록 성공, 빨강 실패. 세로축 = 그 방향으로 핀이 구멍 벽에 닿기까지 이론 여유"])

# 7: gripper cable and hand-eye prep
slide, y = page("한 내용 ⑤: 그리퍼 고장 원인 후보, hand-eye 준비 (12/01)", [
    "그리퍼 :",
    "- 케이블을 치우다가 끝단 케이블 커넥터(8핀)에서 1 ~ 2가닥이 피복 안에서 끊어진 것 같은 것을 발견",
    "- 그리퍼를 움직이는 선은 1번(24V), 2번(GND), 5번(출력0), 6번(출력1). 이 중 하나면 11/24부터 안 움직인 이유가 됨",
    "- 끊어진 선이 옆 핀에 닿으면 합선될 수 있어 출력은 켜지 않았고, 수리는 멘토님께 여쭤봄",
    "hand-eye 준비 :",
    "- 손끝으로 보드 모서리 4곳(C0, C3, C16, C19)을 찍으면, 로봇 위치를 리포트 포트로 읽기만 해서 카메라 -> 로봇 "
    "변환을 계산하는 도구 작성 (touch_board.py)",
    "- 찍을 때와 집을 때 손끝 자세를 같게 하면 손가락 길이를 몰라도 됨. 마지막에 부품 하나로 검증",
    "- URDF로 계산한 플랜지 위치와 실제 컨트롤러 값이 2.6mm 다름. 실물 좌표는 컨트롤러 값을 그대로 씀",
])
pictures_row(slide, ["touch_targets.png"], y, 3.6, ["손끝으로 찍을 코너(빨강)와 부품 번호(초록)"])

# 7-a: FANUC line and its bin-picking eye
slide, y = page("한 내용 ⑥: 화낙 로봇 공장 라인 시뮬레이션 (12/01 ~ 12/03)", [
    "구성 :",
    "- Isaac Sim 6.2에서 소재 하나가 CNC 가공 -> 용접 -> 빈피킹 -> 출하(AMR)까지 가는 라인을 물리로 돌림",
    "- 로봇은 FANUC CRX-20iA/L, CRX-10iA/L, M-10iD/12. 그리퍼는 셋 다 Robotiq 2F-140. 화재가 나면 Spot 출동",
    "- 제품(베이스 + 리브, 소재 80 x 80 x 25mm)은 직접 설계",
    "빈피킹의 눈 :",
    "- 빈 위 카메라의 점구름 -> GraspGenX가 2F-140 파지 후보 800개를 냄(0.3 ~ 0.4초) -> 규칙으로 거르고 보정",
    "- 점구름에 CAD를 맞춰(point-to-plane ICP) 제품 자세를 추정. 자체 시험 47가지 자세를 모두 맞춤 (위치 최대 0.72mm)",
    "- 아무 방향으로 떨어뜨린 제품 집기 30번: 30번 모두 첫 시도에 담음 (GraspGenX 24번, 규칙 6번). 추정한 자세는 실제와 "
    "평균 0.6mm, 최대 1.3mm",
    "라인 전체 (660초, 화재 4건) :",
    "- 가공 6회, 용접 4회, 출하 3개, 화재 4건 모두 진압, 경고 0건. CNC 주기 107초가 라인 속도를 정함",
])
pictures_row(slide, ["fanuc_line.png", "fanuc_binpick.png"], y, 2.0,
             ["라인 전경 (CNC, 로봇, 벨트, 빈, AMR, Spot)", "빈 안 제품과 파지 후보(청록 선)"])

# 7-b: FANUC welding seam
slide, y = page("한 내용 ⑥-2: 화낙 로봇 용접선 측정과 보정 (12/03)", [
    "용접선 찾기 :",
    "- 토치에 단 카메라로 용접선을 찾음. 찾은 선은 실제와 0.1 ~ 0.2mm 차이",
    "- 보호 유리가 더러워져 영상 가운데 45%가 읽히지 않으면 용접선을 내지 않음",
    "300mm 용접 시편 :",
    "- 이음매 단면을 재서 학습 정책이 경로를 보정. 용접 뒤 토치 끝 오차는 좌우 0.06mm, 높이 0.07mm "
    "(보정 없이 가면 0.38mm, 1.43mm)",
    "- 정책은 규칙 전문가의 시연을 행동 복제로 배운 것 (사람 시연 아님)",
    "제품 용접 :",
    "- 용접선마다 뿌리 패스와 위빙 패스. 제품 하나에 73초 (가접 12.5초 포함), 용접 뒤 비드 검사 100%",
    "한계 :",
    "- 빈피킹 외 구간의 소재 위치는 시뮬레이터가 알려 줌. depth 영상에 잡음이 없음. 가공과 용접은 모양만 바뀜(힘, 열 없음)",
    "- 실제 로봇 검증은 없음",
])
pictures_row(slide, ["fanuc_seam.png", "fanuc_weave.png"], y, 2.0,
             ["시편 이음매: 추정 경로(파랑)와 측정한 이음매(빨강)", "필릿 용접 위빙 비드"])

# 7-c: hackathon
slide, y = page("부가 활동 ①: 해커톤 Voice Factory 2위 (12/06)", [
    "결과 :",
    "- Agora x Rokid Physical AI Hackathon Korea 2위. 최대 4인 팀전에 혼자 출전",
    "- 안경 앱, 음성 에이전트, 로봇 서버(MCP 도구 6개), ROS 2 제어, 로봇 세 종류가 있는 Isaac Sim 공장까지 혼자 만듦",
    "무엇을 만들었나 :",
    "- 현장 책임자는 관제 화면 앞에 없음. 그래서 공장이 안경으로 먼저 말을 걸고 사람은 말로 지시함",
    "- Rokid 안경 -> Agora 대화 AI(Deepgram 음성인식, LLM, 음성) -> MCP 서버 -> ROS 2 -> Isaac Sim 공장 "
    "(운반 로봇, 로봇 팔, Spot 소방 로봇)",
    "- 말 한마디로 주문 하나가 끝남: B에서 팔이 상자를 싣고, 운반 로봇이 C로 옮기고, C에서 팔이 내림",
    "- AI는 상위 명령만 내림. 정지는 언제든 되고 소방 로봇은 사람이 승인해야 출동. 화재가 나면 AI가 먼저 알림",
    "- 대회장에서 실제 안경으로 한 명령이 서버 기록에 남음 (16:02 ~ 16:04, 소방 출동 2번, 상태 확인, 이동, 정지, 복귀). "
    "응답은 말이 끝나고 약 3초 (11/29 측정)",
    "인턴십 과제와 연결 :",
    "- 빈피킹과 같은 Isaac Sim + ROS 2 구조. 빈피킹 셀도 '집기 시작, 정지, 상태' 같은 도구로 감싸면 "
    "현장 작업자가 화면 없이 말로 돌리고 멈출 수 있음",
    "- 'AI는 정해진 도구만 부르고, 위험한 동작은 사람 승인'은 실제 공장에 로봇을 넣을 때 필요한 규칙과 같음. "
    "Qwen 로봇팔(검색 -> 계획 -> 검증)도 같은 방식으로 이어 감",
    "- 한계: 시뮬레이션 공장에서만 확인했고 실제 로봇에는 아직 연결하지 않음",
])
pictures_row(slide, ["vf_live.png", "vf_fire.png"], y + 0.1, 2.3,
             ["대회장에서 실제로 한 명령과 서버 기록", "화재 알림 뒤 승인을 기다리는 소방 로봇"])
APPENDIX.append(slide)
slide, y = page("부가 활동 ②: SO-101 로봇팔 피킹 실험 (12/04)", [
    "무엇을 했나 :",
    "- AI 에이전트(Claude Fable)가 일반 카메라 사진을 보고 로봇을 직접 움직여 빈피킹을 할 수 있는지 확인 (DevFest AFK 해커톤 준비 겸)",
    "- 선반 칸의 썬스틱 상자를 집어 바구니에 담기 1회 성공. 다만 사진을 보며 20번 넘게 판단해야 했음",
    "- 물건 강도에 따라 집게와 흡착을 나눠 쓰고, 물건 정보는 AutoRAG로 기록하는 단계별 계획 작성",
    "빈피킹 과제와의 관계 :",
    "- 한 번 집는 데 판단이 20번 넘게 필요해서, 사진을 보고 매번 판단하는 방식은 빈피킹 택트 타임에 맞지 않음. 과제 셀은 깊이 기반 "
    "기하 정합처럼 정해진 계산으로 가고, 언어 모델은 규칙이나 계획처럼 느려도 되는 곳에 두는 쪽이 맞다고 봄",
])
APPENDIX.append(slide)

# 8: plan vs. result
slide, y = page("계획 대비 진행 (12/01 주)")
table(slide, [
    ["계획 (12/01 주)", "결과"],
    ["카메라: RealSense 손목 고정, 손목 카메라 hand-eye", "작업대 위 고정 카메라로 바꿈. 보드 모서리 터치 hand-eye 도구 준비"],
    ["비전: 점구름에 CAD 맞추기(ICP)로 6D pose", "부품이 한 층으로 평평하게 놓여 있어 위에서 본 무늬 맞추기로 대체 (위치 0.3 ~ 0.7mm)"],
    ["시뮬레이션: 카메라 장면을 Isaac Sim에 넣고 피킹", "완료. 새 손끝 손가락 물리로 5개 모두 성공, 허용 오차 2.7mm 확인"],
    ["Qwen 로봇팔: 검색 -> 계획 -> 검증 모의 모드", "AutoRAG 검색 색인 (12/07). 실물은 약통처럼 집기 쉬운 물체로, 시뮬은 자동차 부품으로 나눠 시험 중"],
    ["(추가) 화낙 로봇 공장 라인, 해커톤 Voice Factory", "라인 시뮬레이션 완성 (빈피킹 30/30), 12/06 해커톤 2위"],
], y, [3.3, 3.6])

# 9: next week
slide, y = page("다음 주 계획 (12/08 주)", [
    "- 다음 주 통과 기준: 시뮬에서 GraspGen 파지 후보로 부품을 집어 바구니에 담기",
])
table(slide, [
    ["분야", "할 일"],
    ["GraspGen", "Isaac Sim 장면의 깊이 영상을 GraspGenX에 보내 부품별 파지 후보를 받고, 고른 자세로 집어 보기 "
                 "(화낙 라인에서 쓴 방식). Lite6 그리퍼는 GraspGenX 기본 목록에 없어 먼저 등록"],
    ["비전", "육각 구멍 방향 안정화, 트레이 전체가 화면에 들어오게 정리 (지금 7개 중 5개)"],
    ["Qwen 비전", "시뮬: Qwen으로 카메라 영상 속 자동차 공장 부품 인식. 부품 종류와 놓인 상태 등 변수가 많아서, "
                  "AutoRAG에 부품 정보를 쌓아 부품이 바뀌어도 기억하고 맞게 다루도록 하기\n"
                  "실물: 약통처럼 집기 쉬운 물체로 먼저 전체 흐름 확인"],
], y, [1.3, 5.6])

# 10: code pictures
slide, y = page("코드 사진: 부품 무늬 맞추기, 새 손끝 충돌체")
y = pictures_row(slide, ["code_yaw.png"], y, 3.4, ["1단계: 36가지 각도로 템플릿을 돌려 가며 정규화 상관이 가장 높은 위치와 각도를 찾음"])
pictures_row(slide, ["code_tips.png"], y + 0.1, 3.4, ["핀은 단면 안의 점만으로 볼록 껍질을 만들고, 로봇 몸체는 장면과 안 부딪히게 묶음"])

# 10-2: code pictures from the FANUC line and the hackathon
slide, y = page("코드 사진 ②: 화낙 자세 추정, 해커톤 소방 로봇 승인")
y = pictures_row(slide, ["code_icp.png"], y, 3.2, ["점마다 모델 표면의 가장 가까운 점을 찾아, 그 면에 붙도록 회전과 이동을 최소제곱으로 풂"])
pictures_row(slide, ["code_fire.png"], y + 0.1, 2.6, ["불이 없으면 '화재 없음', 승인 대기 중일 때만 출동 허가. 정지 중이어도 승인하면 출동"])

# team flow chart legend
for suffix in (";71;p11", ";72;p11", ";73;p11"):
    sp = shape(s8, suffix)._element
    sp.getparent().remove(sp)
for suffix, text in ((";76;p11", "완료  카메라 고정, 부품 측정, 집기 시뮬, 허용 오차 시험, 화낙 라인 시뮬, 해커톤 2위"),
                     (";77;p11", "진행예정  GraspGen 파지 후보로 집기, Qwen 부품 인식(AutoRAG)")):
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
