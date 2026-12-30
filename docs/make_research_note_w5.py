"""Research note for the week of 12/08 -> research_note/261208_KGB.pptx and .pdf, on the mentor's template (261026_JHW.pptx).

Same layout and helpers as make_research_note_w4.py. Covers 12/08 and 12/11: ~/factroy (rotor bin picking cell, tool change
preparation, empty crate stacking; then the merged cell and the work time experiments E1 ~ E4). For later days add rows to the
daily table and pages and bump DATE. OUT stays the week's file.
Pictures come from ~/factroy (previews/, logs/shots, logs/video). Numbers come from ~/factroy/logs/*.csv (12/11: e1_*, e2_*_*, e4_*),
the self-checks of layout.py and vision.py, the output of tools/worktime.py, and the reports written during the sessions.
    ~/lite6_project/.venv_docs/bin/python make_research_note_w5.py
Red "(직접 작성)" cells: last week's planned items whose status only the user knows.
"""

import copy
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

HOME = Path.home()
DOCS = Path(__file__).resolve().parent
NOTE_DIR = DOCS.parent / "research_note"
TEMPLATE = NOTE_DIR / "261026_JHW.pptx"
OUT = NOTE_DIR / "보완본" / "261208_KGB.pptx"  # 12/13 보완본; originals in docs/backup_261213_before_depth
IMG = DOCS / "research_note_images" / "w5"
FACTROY = HOME / "factroy"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
TABLE_GRID = "{5940675A-B579-460E-94D1-54222C63F5DA}"
RED = RGBColor(0xC0, 0x00, 0x00)
TODO = "(직접 작성)"
DRAFT = "(초안, 확인 필요)"   # 12/13: filled from the qwen-robot git log and README; red until the author confirms
MONO = "/usr/share/fonts/truetype/nanum/NanumGothicCoding.ttf"
BOTTOM = 9.85  # inches; the footer line of the template starts just below

PROJECT = "한성대 인턴십 - 빈피킹"
OBJECTIVE = [
    "(세부 목적 정리)",
    "퓨처렉스 로터 빈 피킹 셀을 Isaac Sim에 구성 (FANUC M-20iD/25, 로터 그리퍼, 손목 3D 카메라)",
    "깊이 영상으로 로터 자세를 찾아 집기, 잡음과 캘리브레이션 오차 시험",
    "상자 벽 간섭과 예외 상황 확인",
    "툴 교체 준비, 빈 상자 옮겨 쌓기와 쌓을 수 있는 단 수 확인",
    "피킹, 툴 교체, 쌓기를 합치고 작업 시간이 가장 짧은 공정 찾기",
]
AUTHOR = "김광빈"
DATE = "2026.12.11"


# ---- pictures ----
def fit(src, name, max_side=2000):
    im = Image.open(src).convert("RGB")
    im.thumbnail((max_side, max_side))
    im.save(IMG / name)


def frame(video, sec, name, vf=None):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(sec), "-i", str(FACTROY / "logs/video" / video),
                    *(["-vf", vf] if vf else []), "-frames:v", "1", str(IMG / name)], check=True)


def code_picture(path, first, last, out, title):
    """Lines first..last (1-based) as a light editor-style picture with line numbers (same as make_research_note_w4)."""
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


def make_pictures():
    IMG.mkdir(parents=True, exist_ok=True)
    pre, shots = FACTROY / "previews", FACTROY / "logs/shots"
    for src, name in ((shots / "scan000_cell.png", "cell.png"), (shots / "scan000_rgb.png", "eye_rgb.png"),
                      (shots / "scan000_depth.png", "eye_depth.png"), (pre / "07_gripper_assembly.png", "gripper.png"),
                      (pre / "10_wall_map.png", "wall_map.png"), (pre / "11_corner_jaw.png", "corner_jaw.png"),
                      (pre / "12_toolchange.png", "toolchange.png"), (pre / "15_stand_spots.png", "stand_spots.png"),
                      (pre / "16_stack_clear.png", "stack_clear.png"), (pre / "17_stack_levels.png", "stack_levels.png"),
                      (FACTROY / "logs/video/stack10.png", "stack10.png"), (pre / "19_picking_variants.png", "picking_variants.png"),
                      (pre / "20_levels.png", "levels.png"), (FACTROY / "logs/video/levels_still.png", "levels_grid.png")):
        fit(src, name)
    Image.open(pre / "18_worktime.png").crop((0, 0, 1150, 901)).save(IMG / "worktime_bars.png")   # left half: one pallet per plan (after the 12/11 afternoon fix)
    worktime = Image.open(pre / "18_worktime_before_fix.png")           # page 15 shows the model as it was before the fix
    drop_map = worktime.crop((1150, 0, 1980, 901))                      # right half: the drop spot map
    ImageDraw.Draw(drop_map).rectangle((0, 48, 12, 901), fill="white")  # the left chart's right spine falls inside the cut
    drop_map.save(IMG / "drop_map.png")
    for video, sec, name in (("picking.mp4", 40, "picking.png"), ("edge_cases.mp4", 8, "edge_corner.png"),
                             ("edge_cases.mp4", 60, "edge_standing.png"), ("stack9.mp4", 30, "stack9.png"),
                             ("e1_vs_e4.mp4", 60, "e1_vs_e4.png")):
        frame(video, sec, name)
    # tool change in the smoke run (4x video): the stand corner only. Top row rotor -> crate gripper, bottom row back
    tiles = []
    for sec in (6.4, 6.9, 7.4, 19.0, 19.6, 20.2):
        frame("smoke.mp4", sec, "tile.png", "crop=560:330:380:0")
        tiles.append(Image.open(IMG / "tile.png").convert("RGB"))
    grid = Image.new("RGB", (3 * 560, 2 * 330))
    for k, tile in enumerate(tiles):
        grid.paste(tile, (k % 3 * 560, k // 3 * 330))
    grid.save(IMG / "toolchange_sim.png")
    (IMG / "tile.png").unlink()
    code_picture(FACTROY / "vision.py", 78, 88, "code_pits.png",
                 "factroy/vision.py  (높이 지도에서 주변보다 꺼진 덩어리 = 구멍 후보 찾기)")
    code_picture(FACTROY / "layout.py", 124, 126, "code_hold.png",
                 "factroy/layout.py  hold(): 바깥을 향한 짧은 벽을 위에서 무는 자세")
    code_picture(FACTROY / "stack.py", 274, 286, "code_stack.png",
                 "factroy/stack.py  (상자 하나를 옮기는 순서)")
    code_picture(FACTROY / "stack.py", 201, 218, "code_attach.png",
                 "factroy/stack.py  (실행 중에 고정 관절을 만들고 지워 상자를 붙였다 뗌)")
    code_picture(FACTROY / "sim.py", 561, 594, "code_process.png",
                 "factroy/sim.py  (툴 교체 한 번, 위 단부터 한 단씩 비우는 공정)")
    code_picture(FACTROY / "sim.py", 449, 464, "code_batch.png",
                 "factroy/sim.py  picking(): 한 번 찍은 영상에서 이번에 집을 로터 고르기")


# ---- helpers (same as make_research_note_w4.py) ----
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
                run.font.color.rgb = RED if TODO in line or DRAFT in line else RGBColor(0, 0, 0)
            if r == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(0xE7, 0xE6, 0xE6)
    return shp


def fill(slide, names, y, captions, most=3.6):
    """One row of pictures in what is left of the page. Less than 1.2in left means the page is over-full: split it."""
    height = min(most, BOTTOM - y - 0.3)
    assert height >= 1.2, f"page over-full: {names} would get {height:.2f}in"
    return pictures_row(slide, names, y, height, captions)


def below(shp):
    """Bottom of a table (inches) plus a gap."""
    y = shp.top / 914400 + sum(r.height for r in shp.table.rows) / 914400 + 0.2
    assert y <= BOTTOM + 0.2, f"table runs off the page: {y:.2f}in"
    return y


def notes(slide, lines, y):
    """More bullets below a table, in the look of the page() text. Returns the y below them."""
    lines = [x for i, l in enumerate(lines) for x in ([""] if i and l.endswith(":") else []) + [l]]
    ref = next(s for s in src_page.shapes if s.has_text_frame and "사양" in s.text_frame.text)   # the body text of the template page
    box = slide.shapes.add_textbox(ref.left, Inches(y), Inches(7.2), Inches(0.2 * sum(text_lines(l, 7.0) for l in lines) + 0.1))
    box.text_frame.word_wrap = True
    box.text_frame.margin_left, box.text_frame.margin_right = ref.text_frame.margin_left, ref.text_frame.margin_right
    for i, line in enumerate(lines):
        para = box.text_frame.paragraphs[0] if i == 0 else box.text_frame.add_paragraph()
        run = para.add_run()
        run.text = line
        run.font.size, run.font.name = Pt(10), "Dotum"
    y += box.height / 914400 + 0.2
    assert y <= BOTTOM + 0.2, f"notes run off the page: {y:.2f}in"
    return y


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
    "이번 주(12/08 ~ )에는",
    " 화요일에 퓨처렉스 로터 빈 피킹 셀을 Isaac Sim 6.2에 만들었습니다. FANUC M-20iD/25 손목에 로터 그리퍼와 3D 카메라를 달고, "
    "학습 모델 없이 깊이 영상에서 육각 구멍을 찾아 로터를 집습니다. 깨끗한 깊이 30번, 잡음을 넣은 깊이 70번을 모두 집었고 "
    "추정 오차는 평균 0.05mm, 0.22mm였습니다.",
    " 상자 벽 때문에 집기 어려운 자리를 층별 지도로 그렸고, 모서리 로터와 세워진 로터 같은 예외 6가지를 영상으로 남겼습니다. "
    "1층 51개를 전부 집는 실행은 47번 성공했고, 혼자 남은 모서리 로터 하나를 4번 놓쳤습니다. 원인을 고쳤지만 아직 다시 돌려 보지 못했습니다.",
    " 오후에는 실제 흐름(로터가 든 상자가 여러 단으로 쌓여 들어오고 빈 상자는 따로 쌓음)에 맞춰 툴 교체를 준비했습니다. 거치대, 카메라, "
    "그리퍼가 실제 제품으로 맞물리는지 조사했고, 빈 상자를 옮겨 쌓는 장면을 따로 만들어 7단, 9단, 10단을 돌렸습니다. "
    "세 경우 모두 상자를 다 옮겼고, 지금 배치로 닿는 한계는 11단입니다.",
    " 금요일(12/11)에는 피킹, 툴 교체, 빈 상자 쌓기를 한 프로그램으로 합치고 작업 시간이 가장 짧은 공정을 찾았습니다. "
    "한 번 찍고 로터를 6개까지 집으며 곧게 오르내리는 동작을 빠르게 한 공정이 가장 빨라서, 시뮬에서 성공률을 유지한 채 로터 한 개당 "
    "시간이 51% 줄었고 한 팔레트는 15.7시간에서 8.2시간(모델, 놓는 높이 정정 후)이 됩니다. 상자 3단, 6단, 9단으로도 끝까지 돌려 "
    "시도한 집기 427번이 모두 성공했습니다.",
], lambda i: [0, 1, 2][i] if i < 3 else 2)
pic1 = shape(s1, ";22;p1")
replace_picture(s1, pic1, IMG / "picking.png")
caption1 = shape(s1, ";23;p1")
set_text(caption1, "Isaac Sim: 손목 카메라로 찾은 로터를 집는 장면")
caption1.top = Inches(8.05)   # the 12/11 paragraph made the text one line longer
caption1.text_frame.margin_top = caption1.text_frame.margin_bottom = 0   # template inset pushed the text onto the picture
caption1.width = Inches(6.5)                      # the template box is narrow; keep the caption on one line
caption1.left = (prs.slide_width - caption1.width) // 2
pic1.top, pic1.height = Inches(8.38), Inches(1.42)
pic1.width = int(pic1.height * 1280 / 720)
pic1.left = (prs.slide_width - pic1.width) // 2

# 12/13 보완: the week in four lines, one headline number
page("이번 주 요약: 질문 -> 답 -> 근거", [
    "질문 :",
    "- 퓨처렉스 로터 셀에서 로터 팔레트 하나(6단 x 6상자 x 153개 = 5,508개)를 비우는 데 얼마나 걸리고, 무엇을 바꾸면 가장 많이 줄어드나?",
    "답 (이 노트의 대표 값) :",
    "- 한 번 찍고 서로 떨어진 로터를 6개까지 이어 집고, 곧게 오르내리는 동작을 빠르게 하면 15.7시간 -> 8.2시간 (-48%, 시간 모델)",
    "근거 :",
    "- 시간 모델은 통합 실행(E1b)의 동작 기록으로 보정했고, 실행 시간과의 차이는 2% 이내 (⑫, ⑲쪽)",
    "- 같은 결론을 시뮬로 확인: 꽉 찬 상자에서 공정 안 6가지 비교(E2), 고른 공정 통합 실행(E4), 상자 3, 6, 9단 실행 (⑬ ~ ⑳쪽)",
    "노트에 나오는 다른 비율 :",
    "- E2의 -51%: 꽉 찬 상자에서 로터 한 개당 시간(시뮬). 툴 교체와 빈 상자 옮기기가 빠진 값",
    "- E4의 -33%: 통합 실행 전체 시간(시뮬). 상자마다 로터가 4개뿐이라 한 번 찍고 6개를 다 쓰지 못함",
    "- ⑭쪽의 -50%: 놓는 높이를 고치기 전의 모델 값. 고친 뒤 -48%",
    "아직 모르는 것 :",
    "- 성공률 100%는 시뮬 가정(완벽한 깊이, 강체 로봇, 마찰 0.3) 안에서 공정 안마다 40 ~ 47번으로 얻은 값. 실패율은 7.5% 아래라는 "
    "것까지만 말할 수 있음 ('어디까지 믿을 수 있나 ①')",
    "- 촬영 0.5초와 툴체인저 잠금 0.5초는 가정값. 가정이 틀려도 고른 공정이 가장 빠른지는 '어디까지 믿을 수 있나 ②'",
])

# 2: daily log
slide, y = page("날짜별 보고 (12/08 ~ )")
below(table(slide, [
    ["날짜", "한 일"],
    ["12/08 (화)",
     "퓨처렉스 로터 빈 피킹 셀: 과제 STL 4종(팔레트, 받침대, 펜스, 도어)과 로터, 상자, 그리퍼 부품의 치수 확인, 배치와 도달성 계산\n"
     "로봇(FANUC M-20iD/25) URDF -> USD 변환, 로터 그리퍼의 조와 핀 충돌체, 상자와 로터 자산 제작\n"
     "깊이 기반 비전 작성 (육각 구멍 찾기 -> 평면 맞추기 -> CAD 겹치기), Zivid 유사 잡음 모델\n"
     "피킹 시뮬레이션: 정답 자세, 깨끗한 깊이, 잡음, 카메라 위치 오차, 낮은 마찰, 흐트러진 로터, 1층 51개 전부 집기\n"
     "상자 벽 간섭 지도, 모서리 로터 기울여 집기, 예외 6장면 영상\n"
     "학습용 데이터셋 저장 기능 (컬러, 깊이, 마스크, 정답 자세. 6장으로 확인)\n"
     "툴 교체 준비: 거치대, 카메라(Zivid), 그리퍼 제품 조사. 받은 툴 홀더 컨셉에 두 그리퍼가 앉는지 계산. 거치대 자리 후보 비교\n"
     "빈 상자 옮겨 쌓기: 무는 규칙과 간섭 계산, 쌓기 장면 제작, 7단, 9단, 10단 실행, 쌓을 수 있는 단 수 계산"],
    ["12/09 ~ 12/10", f"{DRAFT} Qwen 로봇팔(큐웬 로봇): 실제 로봇과 카메라 코드, 검증과 재시도, 자세 GUI로 실제 집어 놓기, "
                      "Qwen-VL로 원래 약통인지 확인, AutoRAG + Qwen 비교 평가 (지시문 20개, 7가지 방식)"],
    ["12/11 (금)",
     "피킹, 툴 교체, 빈 상자 쌓기를 한 프로그램(sim.py)으로 합침: 거치대 E, 툴 교체 동작, 한 단씩 비우는 공정, 동작마다 걸린 시간 기록\n"
     "작업 시간 실험: E1 지금 공정 통합 실행, E2 꽉 찬 상자에서 공정 안 6가지, E3 한 팔레트 시간 모델(E1로 보정, 차이 2% 이내), "
     "E4 고른 공정 통합 실행\n"
     "결과: 한 번 찍고 6개 + 빠른 동작이 가장 빠름 (시뮬 로터 한 개당 -51%, 통합 실행 -33%, 한 팔레트 15.7 -> 8.2시간)\n"
     "오후: 상자 3단, 6단, 9단 통합 실행(시도한 집기 427번 모두 성공)과 시간 모델, 9단에서 찾은 문제 세 가지(놓는 높이, 시작 자세, "
     "거치대 경유점) 수정, 시간 모델 다시 계산"],
], y, [1.2, 5.7]))

# 3: the cell
slide, y = page("한 내용 ①: 로터 빈 피킹 셀 구성 (12/08)", [
    "무엇을 만들었나 :",
    "- 퓨처렉스 Bin Picking 과제의 로터 빈 피킹 셀을 Isaac Sim 6.2에 구성. 로봇은 FANUC M-20iD/25이고 손목에 로터 그리퍼와 3D 카메라를 닮",
    "- 과제 STL 4종(팔레트 1100 x 1100mm, 로봇 받침대, 안전 펜스, 도어)과 로터, 노란 상자(380 x 240 x 105mm), 그리퍼 부품 10종의 "
    "치수를 먼저 재고 미리보기 그림으로 남김. 팔레트 위에 상자 8개를 한 단으로 놓고, 집는 상자에는 로터를 한 층 51개씩 3층(153개) 채움",
    "왜 이렇게 했나 (고려한 것) :",
    "- 대상 부품을 로터로 정한 이유: 받은 그리퍼가 로터 전용(닫으면 맞변 7mm 육각 핀을 구멍에 넣고 벌려 잡음)이고 캠링은 CAD가 없음",
    "- 팔레트 자리(로봇 앞 1.05m): 스캔 자세와 집는 자세 130개를 역기구학으로 미리 풀어, 모두 닿고 팔 신장률이 90% 미만인 자리로 정함 "
    "(최대 80.6%). 신장률은 어깨에서 손목까지의 거리를 팔을 다 폈을 때의 길이로 나눈 값. 100%에 가까우면 팔이 일직선이 되어 "
    "곧게 내려가는 동작을 못 하므로 여유를 둠",
    "- 핀을 넣는 깊이 10mm: 핀(20mm)이 로터 두께(14mm)보다 길어서 끝까지 넣으면 아래 로터를 찍거나 두 장을 꿰게 됨",
    "- 로터 충돌체는 육각 구멍을 볼록 기둥 6개로 직접 비움. 자동으로 만든 충돌체는 구멍을 좁혀서 핀이 안 들어감 (지난주 Lite6 시뮬에서 겪은 문제)",
    "- 도어는 2장을 나란히 둠. 도어 한 장의 폭(1025mm)이 팔레트(1100mm)보다 좁아서 한 장으로는 팔레트가 못 들어옴",
    "- 카메라는 처음에 Photoneo로 가정했다가 이승준 연구원께 Zivid라고 들어 바꿈. 기종은 스캔 거리 0.65m에 맞는 Zivid 2+ MR60으로 가정 "
    "(작업 거리 300 ~ 1100mm. 명판 확인 필요)",
    "한계 :",
    "- 상자는 팔레트에 고정된 것으로 둠. 충돌 회피 경로 계획은 없고, 상자 테두리 위 높이로만 다니며 수직으로 드나드는 규칙으로 간섭을 피함",
])
fill(slide, ["cell.png", "gripper.png"], y,
     ["셀 전경: 팔레트 위 상자 8개, 놓는 상자, 펜스", "로터 그리퍼 조립체 (로봇 플랜지에서 핀 끝까지 445mm)"], 2.4)

# 4: vision
slide, y = page("한 내용 ②: 깊이 영상으로 로터 자세 찾기 (12/08)", [
    "방식 :",
    "- 학습 모델 없이 깊이 영상과 CAD만으로 계산하는 기하 알고리즘. GPU 없이 CPU로 동작",
    "- 1) 깊이를 상자 안쪽의 높이 지도로 바꿈 -> 2) 주변보다 6mm 넘게 꺼진 덩어리를 찾음 -> 3) 덩어리에 들어가는 원의 반지름이 "
    "4.5 ~ 9mm인 것만 남김 -> 4) 구멍 둘레 고리의 점으로 평면을 맞춰 높이와 기울기를 구함 -> 5) CAD 윗면 모양을 돌려 가며 겹쳐 "
    "회전과 중심을 0.1mm 단위로 맞춤 -> 6) 점수가 낮거나, 위가 20% 넘게 덮였거나, 15도 넘게 기운 것은 버림",
    "왜 이렇게 했나 (고려한 것) :",
    "- 이 부품은 위를 보는 육각 구멍이라는 뚜렷한 모양이 있고, 그 구멍이 곧 핀을 넣는 자리임. 찾는 특징과 집는 특징이 같아서 규칙만으로 풀 수 있다고 판단",
    "- 학습 데이터가 없는 지금 바로 시작할 수 있고, 틀렸을 때 어느 단계에서 틀렸는지 눈으로 볼 수 있음",
    "- 크기 기준: 육각 구멍에 들어가는 원은 반지름 6.2mm, 로터 세 개 사이의 틈은 3.5mm라서 틈이 구멍으로 잡히지 않음",
    "- 평면을 맞추는 이유: 위층 로터는 아래층 2 ~ 3개에 걸쳐 기울어 있어서, 핀을 수직이 아니라 로터 윗면에 수직인 방향으로 넣어야 함",
    "- 덮인 것과 세워진 것을 버리는 이유: 핀이 들어가지 않거나 위에 얹힌 로터를 같이 건드리게 됨",
    "- 나중에 학습 모델(SAM-6D, FoundationPose 등)로 바꿔 끼울 수 있게 입력(깊이, 카메라 자세)과 출력(자세 목록)을 고정함. "
    "그때 쓸 데이터셋(컬러, 깊이, 마스크, 정답 자세)을 저장하는 기능도 넣음",
    "- 시뮬의 깊이는 완벽해서 실물의 문제를 가림. 그래서 Zivid와 비슷한 잡음(0.6m에서 표준편차 0.3mm)과 결손을 넣는 모델을 만들어 같이 시험",
    "자체 검사 (Isaac Sim 없이, CAD로 합성한 높이 지도) :",
    "- 찾아야 할 41개를 모두 찾음. 최대 오차는 옆 0.13mm, 높이 0.02mm, 기울기 0.05도, 회전 0.67도",
    "한계 :",
    "- 금속 정반사와 상호 반사로 깊이에 구멍이 뚫리는 것은 잡음 모델로 흉내 내지 못함. 실물 스캔에 같은 코드를 돌려 봐야 함",
])
fill(slide, ["eye_rgb.png", "eye_depth.png"], y, ["손목 카메라의 컬러 영상 (스캔 거리 0.65m)", "같은 장면의 깊이 영상"], 2.2)

# 5: picking tests
slide, y = page("한 내용 ③: 피킹 시뮬레이션과 오차 시험 (12/08)", [
    "동작 :",
    "- 상자 위에서 스캔 -> 자세 찾기 -> 조 방향 고르기(육각에 맞는 세 방향 중 벽에 안 걸리는 것) -> 로터 윗면에 수직으로 핀을 10mm 넣기 "
    "-> 조를 벌려 구멍 안쪽을 잡기 -> 벌어진 폭으로 잡았는지 확인 -> 놓는 상자로 옮기기 -> 다시 스캔. 로터 하나에 약 6.9초(시뮬 시간)",
    "왜 이런 순서로 시험했나 :",
    "- 실패했을 때 원인이 비전인지 동작인지 가르려고, 먼저 시뮬레이터의 정답 자세로 동작만 확인하고 그다음에 비전을 붙임",
    "- 그 뒤 실물에서 생길 오차를 하나씩 넣음: 깊이 잡음, 카메라 위치를 틀리게 아는 경우(핸드아이 캘리브레이션 오차), "
    "오일 묻은 금속의 낮은 마찰(0.1), 위에 아무렇게나 떨어진 로터",
    "결과 해석 :",
    "- 닫힌 핀의 대각은 8.08mm, 구멍의 맞변은 12.4mm라서 이론상 옆으로 약 2.2mm까지만 어긋나도 됨. 그런데 시뮬에서는 3.1mm 어긋나도 모두 성공",
    "- 핀이 가벼운 로터(81g)를 밀어서 맞추기 때문. 실물에서는 주변 로터에 물려 안 밀릴 수 있으므로 허용 오차는 이론값 2.2mm로 봄",
    "- 445mm 툴에서는 각도 0.2도 오차가 끝에서 1.55mm가 됨. 핸드아이 캘리브레이션과 툴체인저 재결합 오차가 2.2mm를 나눠 써야 함",
    "주의 :",
    "- 아래 표는 그리퍼 제어 코드를 고치기 전에 돌린 값. 고친 뒤에는 예외 6장면 17회와 1층 51회만 다시 돌림",
    "- 성공률은 집으려 한 것 중의 비율. 세워졌거나 덮여서 비전이 후보에서 뺀 로터는 시도 횟수에 들어가지 않음",
])
below(table(slide, [
    ["시험", "조건", "결과", "추정 오차 (옆 방향)"],
    ["동작만", "정답 자세로 집기, 6회", "6 / 6", "-"],
    ["비전 포함", "깨끗한 깊이, 30회", "30 / 30", "평균 0.05mm, 최대 0.10mm"],
    ["깊이 잡음", "잡음 0.3mm와 결손, 70회", "70 / 70", "평균 0.22mm, 최대 0.66mm"],
    ["카메라 위치 오차", "0.5 ~ 4.5mm 7단계, 각 12회", "모두 12 / 12", "넣은 만큼 어긋남 (4.5mm일 때 옆 3.1mm)"],
    ["낮은 마찰", "마찰계수 0.1, 12회", "12 / 12", "평균 0.04mm"],
    ["흐트러진 로터", "5개를 위에 떨어뜨림, 15회", "15 / 15", "평균 0.05mm"],
], y, [1.4, 2.3, 1.0, 2.2]))   # no room for a picture here; the picking scene is on the cover

# 6: walls and corners
slide, y = page("한 내용 ④: 상자 벽 간섭과 모서리 로터 (12/08)", [
    "왜 따로 봤나 :",
    "- 조 밑면은 핀 끝에서 60mm 위에 있고 상자 깊이는 93.5mm. 그래서 아래층(1 ~ 3층)을 집을 때는 폭 63 ~ 68mm인 조까지 상자 안으로 들어가 벽에 걸림",
    "- 어느 자리의 로터를 어느 방향으로 집을 수 있는지를 층별 지도로 그림. 그리퍼 설계 쪽에 돌려줄 수 있는 결과이기도 함",
    "지도에서 나온 것 :",
    "- 1 ~ 3층은 51개 중 30개는 어느 방향이나 집히고, 벽 옆 19개는 조를 벽과 나란히 돌려야 하고, 모서리 2개는 툴을 기울여야 함. "
    "4 ~ 5층은 기울일 필요가 없고, 6층은 조가 상자 위에 있어 전부 자유",
    "- 모서리 로터는 조를 대각선으로 돌려도 안 됨. 조는 핀 양쪽으로 34mm씩 뻗은 막대라서 돌리면 두 벽에 동시에 가까워짐 (계산상 벽을 8.9mm 넘어감)",
    "- 조를 한 벽과 나란히 두고 툴을 12도 기울이면 들어감. 조가 핀 끝에서 60mm 위라 기울인 만큼 약 11mm 비키기 때문",
    "1층 51개를 전부 집는 실행 :",
    "- 51회 중 47회 성공. 모서리 로터 하나를 12도 기울여 4번 연속 놓침. 기울여 집기는 이웃이 받쳐 줄 때 3번 성공했고 혼자 남았을 때 놓침",
    "- 원인으로 본 것: 얕게 걸린 로터가 들리면서 핀에 맞춰 돌아눕는데, 쥔 뒤 조의 목표 폭이 그보다 작아서 조가 목표에 닿고 힘이 풀림",
    "- 쥔 뒤의 목표 폭을 구멍이 허락하는 최대(2.7mm)보다 작게 두지 않도록, 그리고 놓친 자리는 다시 집지 않도록 고침. 이 수정은 아직 다시 돌려 보지 못함",
    "- 지도의 파랑은 '기울이면 벽에 안 걸린다'는 뜻이고 '확실히 집힌다'는 뜻이 아님",
])
y = fill(slide, ["wall_map.png"], y, ["초록 = 어느 방향이나, 노랑 = 조를 벽과 나란히, 파랑 = 툴을 기울여야 (로터 그리퍼, 삽입 10mm, 벽과의 여유 2mm)"], 2.6)

# 7: edge cases
slide, y = page("한 내용 ⑤: 예외 6장면 (12/08)", [
    "왜 찍었나 :",
    "- 성공률 숫자만으로는 어떤 상황에서 왜 안 되는지가 안 보임. 시뮬레이션이 정답이나 고정값을 몰래 쓰는 자리를 찾아, 그 가정이 깨지는 "
    "상황을 일부러 만들어 영상으로 남김 (6장면, 2분 15초)",
])
y = below(table(slide, [
    ["일부러 만든 상황", "일어난 일"],
    ["1. 모서리 로터 (벽까지 23, 29mm)", "똑바로는 어느 방향도 벽에 걸려 12도 기울여 집음. 성공"],
    ["2. 벽에 더 붙은 모서리 (21, 24mm)", "18도 기울여 성공. 조가 1.09mm만 벌어져 얕게 잡힘"],
    ["3. 세워진 로터", "비전이 후보에서 빼서 그 자리에 계속 남음. 주변 4개는 성공"],
    ["4. 상자가 12mm 밀렸는데 프로그램은 모름", "4회 중 1회는 끝까지 못 내려감(막힘), 3회 성공"],
    ["5. 위층 로터가 남은 곳 옆의 아래층 집기", "2회 성공. 이 배치에서는 손끝 몸통이 위층에 걸리지 않음"],
    ["6. 카메라 위치를 6mm 틀리게 앎", "옆으로 4.1mm 빗나간 채 3회 성공. 핀이 가벼운 로터를 밀어 맞춤"],
], y, [2.9, 4.0]))
slide_text = [
    "해석 :",
    "- 실패가 찍힌 장면은 4번뿐. 실물에서는 스캔할 때마다 상자 테두리를 찾아 기준을 다시 잡아야 함",
    "- 6번은 시뮬이 낙관적이어서 성공한 것. 실물에서는 주변 로터에 물려 안 밀릴 수 있음",
    "- 3번처럼 세워진 로터는 지금 그리퍼로는 못 집음. 건너뛰고 남기는 것까지만 구현했고, 밀어 눕히기나 알람은 아직 없음",
    "찍다가 고친 것 :",
    "- 기울여 넣으면 한쪽 조만 벌어진 채 서는데, 쥔 뒤의 목표를 두 조의 평균에 맞춰서 더 벌어진 조가 되돌아오며 놓쳤음. "
    "더 벌어진 조를 기준으로 붙들게 고침. 기록의 '벌림 1.76mm'는 평균이라 정상처럼 보였지만 실제로는 0과 3.52mm였음",
    "- 상자 STL의 입구 안쪽에 턱(340 x 200mm)이 있어서 비전이 모서리 로터를 못 찾았음. 실물 사진을 보고 모델링 잔재로 판단해 없앰. "
    "실물에 정말 턱이 있다면 턱 밑의 로터는 곧게 뺄 수 없어 결과가 달라지므로 실물 치수 확인이 필요",
]
y = notes(slide, slide_text, y)
fill(slide, ["edge_corner.png", "edge_standing.png"], y, ["1번: 모서리 로터", "3번: 세워진 로터"], 2.0)

# 8: tool change research
slide, y = page("한 내용 ⑥: 툴 교체 준비와 제품 조사 (12/08)", [
    "왜 필요한가 :",
    "- 실제 흐름: 로터가 든 상자가 팔레트에 여러 단으로 쌓여 들어오고, 빈 상자를 두는 팔레트 구역이 따로 있음. "
    "맨 위 단의 로터를 다 비우면 빈 상자를 치워야 아래 단을 집을 수 있음",
    "- 그래서 로터 그리퍼를 거치대에 내려놓고 상자 그리퍼로 바꿔 달아야 함. 두 그리퍼 모두 툴체인저 JTCRA-40으로 붙고, "
    "분리면은 로봇 플랜지에서 263mm. 툴 끝까지는 로터 그리퍼 445mm, 상자 그리퍼 442mm",
    "진행 방식을 이렇게 정한 이유 :",
    "- 피킹 시뮬에 바로 넣지 않고 장면을 따로 만들어 검증한 뒤 합치기로 함. 모르는 것이 셋(임의로 정해야 하는 거치대, 실행 중에 툴을 "
    "붙였다 떼는 방법, 로봇 제어 코드의 구조 변경)이라 한꺼번에 넣으면 실패 원인을 가를 수 없음",
    "- 배치, 로봇 제어, 기구학 코드는 같이 쓰고 장면 스크립트만 따로 둠. 시작 전에 피킹 시뮬을 git으로 보존",
    "- 거치대, 카메라, 그리퍼는 임의로 설계하지 않고 실제 제품을 기준으로 하기로 함. 그래서 만들기 전에 실제로 맞물리는지부터 조사",
])
y = below(table(slide, [
    ["대상", "확인한 것", "그대로 체결되는가"],
    ["그리퍼", "AF316L-20(로터), AF30A-50(상자). 툴체인저 TP와 두 플랜지의 구멍 위치(M6 4개, PCD 63, 핀 2개)가 일치", "됨"],
    ["거치대", "JTCRA-40에 그대로 맞는 시판 거치대를 찾지 못함 (ATI, SCHUNK, Staubli, Zimmer, DESTACO는 자사 체인저 전용). "
               "받은 툴 홀더 컨셉(폭 79mm U슬롯)에 두 그리퍼를 앉혀 계산하니 로터 그리퍼는 플랜지가 지름 80mm라 슬롯으로 빠지고, "
               "상자 그리퍼는 본체가 판과 겹침", "그대로는 안 됨"],
    ["카메라", "브라켓의 카메라 면은 지름 4.5mm 구멍 4개(45 x 22mm). Zivid 2+는 M5 볼트 3개", "변환판 필요"],
], y, [0.9, 4.6, 1.4]))
y = fill(slide, ["toolchange.png"], y, ["툴 교체에서 바뀌는 부분: 회색은 로봇에 남고(카메라 포함), 분리면 오른쪽만 바뀜"], 1.9)

# 9: stand spots
slide, y = page("한 내용 ⑦: 거치대 방식과 자리 (12/08)", [
    "거치대 방식 (제안, 확정 전) :",
    "- 받은 홀더는 플랜지 밑면을 받치는 구조라서, 플랜지 아래의 모든 부분이 받침 구멍보다 좁아야 위에서 내려놓을 수 있음. "
    "상자 그리퍼(플랜지 108mm, 핑거 180mm)는 이 조건을 어김",
    "- ATI의 방식처럼 플랜지를 옆으로 넓혀 거치대의 수직 핀에 위에서 내려 거는 구조로 두 그리퍼를 통일하는 것을 제안. "
    "두 그리퍼 모두 수직으로만 오르내리게 되어 도달성 계산을 그대로 쓸 수 있음. 어느 쪽이든 플랜지 두 장은 다시 그려야 함",
    "- 시뮬의 그리퍼 값이 카탈로그와 다른 것도 확인: 조 스트로크 6mm(카탈로그 9mm), 파지력 20N(5bar에서 약 109N). "
    "바꾸면 피킹을 다시 검증해야 해서 아직 그대로 둠",
    "거치대 자리를 고른 기준 :",
    "- 후보 네 곳을 세 가지로 비교: 팔 신장률, 한 바퀴(홈 -> 로터 그리퍼 거치 -> 상자 그리퍼 체결 -> 홈) 동안 관절이 도는 양, "
    "다른 동선이나 팔레트가 드나드는 길과 겹치는지",
    "- A, D(팔레트 옆): 신장률 68%, 한 바퀴 154도로 가깝지만 로터나 빈 상자를 옮기는 동선과 팔레트가 드나드는 길에 걸림",
    "- B(로봇 뒤 오른쪽): 빈 상자 팔레트 위에 놓여서 쓸 수 없음",
    "- E(로봇 뒤 왼쪽): 신장률 55%, 한 바퀴 336도. 멀리 돌지만 걸리는 것이 없음 -> E를 제안한 상태이고 아직 확정 전",
    "- 가까운 자리보다 걸리지 않는 자리를 앞세운 이유: 충돌 회피 경로 계획이 없어서, 동선이 겹치면 프로그램으로 피할 방법이 없음",
])
fill(slide, ["stand_spots.png"], y, ["위에서 본 셀: 들어오는 팔레트(파랑), 빈 상자 팔레트(초록), 거치대 후보 A, B, D, E(빨강)"], 4.2)

# 10: stacking rules
slide, y = page("한 내용 ⑧: 빈 상자 옮겨 쌓기 - 규칙과 이유 (12/08)", [
    "배치 :",
    "- 한 단은 상자 6개(2 x 3). 빈 상자 팔레트는 들어오는 팔레트를 로봇 둘레로 90도 돌린 자리에 둠. 같은 프로그램을 돌려서 두 팔레트에 쓰기 위함",
    "- 두 팔레트(1.1m)를 로봇에서 같은 거리 1.05m에 직각으로 두면 모서리가 50mm 겹쳐서, 빈 상자 팔레트를 0.10m 밀어 놓음",
    "무는 규칙과 이유 :",
    "- 상자 그리퍼(열린 틈 32mm)는 상자의 짧은 벽을 위에서 내려와 뭄. 핑거를 벽 윗면 아래로 60mm 넣음 (날 길이 68mm보다 깊으면 핑거 몸통이 벽에 닿음)",
    "- 바깥을 향한 짧은 벽만 뭄. 이웃 상자와의 틈은 10mm인데 핑거가 들어가려면 16mm가 필요해서 안쪽 벽은 물 수 없음",
    "- 그래서 한 단은 두 줄이어야 함. 세 줄이면 가운데 줄 상자에는 바깥을 향한 짧은 벽이 없음",
    "- 맨 위 단부터 내려서 빈 팔레트의 맨 아래 단부터 쌓고, 한 단을 다 옮긴 뒤 다음 단으로 감",
    "- 옮길 때는 두 팔레트에서 가장 높은 더미보다 50mm 위로 올라가서 이동. 충돌 회피 경로 계획이 없으므로 "
    "'위로 올라가 옮기고 수직으로 내려간다'는 규칙 하나로 간섭을 피함",
    "- 오르내릴 때는 빠르게 움직이다가 마지막 50mm만 천천히 내려감. 처음에 전 구간을 천천히 했더니 맨 위 단이 상자 하나에 21초 걸렸음",
    "시뮬레이션에서 줄인 것 :",
    "- 상자를 실제로 물지 않고, 무는 자세에 도달하면 고정 관절로 손목에 붙였다가 놓는 자리에서 뗌. 상자 그리퍼가 어느 벽을 어느 핑거로 "
    "무는지 설계 확인 전이고, 이번 목적은 간섭과 도달성 확인이기 때문",
    "- 놓는 자리 오차는 ±3mm로 가정하고 3mm 위에서 떨어뜨림 (설계 자세에서 벽 양쪽 틈은 9.75mm). 빈 상자 1.2kg, 마찰 0.3도 가정값",
    "고친 것 :",
    "- 10단 첫 시험에서 대기 자세(핑거 끝 높이 0.95m)가 10단 더미(윗면 1.17m) 속이라 시작하자마자 상자를 쳐냄. 대기 자세를 더미 위로 옮김",
])
fill(slide, ["stack_clear.png"], y, ["왼쪽: 위에서 본 한 단(무는 벽과 옮기는 순서), 오른쪽: 옆에서 본 옮기는 높이"], 2.6)

# 11: stacking results
slide, y = page("한 내용 ⑨: 쌓기 결과 - 7단, 9단, 10단 (12/08)", [
    "왜 이 세 가지인가 :",
    "- 안전하게 잡은 경우와 최대치에 가까운 경우를 비교하려고, 신장률이 90% 미만인 7단과 닿는 한계(11단)에서 한 단 뺀 10단을 정하고 그 사이의 9단을 추가",
])
y = below(table(slide, [
    ["단 수", "옮긴 상자", "신장률 최대", "상자 하나 평균", "팔레트 하나", "막힘 / 무너짐", "놓인 자리 오차 최대"],
    ["7단", "42 / 42", "87%", "9.7초", "6.8분", "0 / 0", "4.2mm"],
    ["9단", "54 / 54", "93%", "10.5초", "9.5분", "0 / 0", "4.2mm"],
    ["10단", "60 / 60", "96%", "11.0초", "11.0분", "0 / 0", "4.2mm"],
], y, [0.6, 0.9, 1.0, 1.1, 1.0, 1.1, 1.2], 9))
y = fill(slide, ["stack_levels.png"], y, ["왼쪽: 상자마다의 신장률 최댓값, 오른쪽: 상자 하나를 옮긴 시간 (여섯 개마다 한 단씩 내려감)"], 2.55)
fill(slide, ["stack9.png", "stack10.png"], y + 0.05, ["9단을 옮기는 중 (왼쪽이 빈 상자 팔레트)", "10단을 다 옮긴 뒤"], 2.0)

# 12: how many levels
slide, y = page("한 내용 ⑩: 몇 단까지 쌓을 수 있는가 (12/08)", [
    "해석 :",
    "- 세 경우 모두 다 옮겼고, 9단과 10단 사이에 결과가 갑자기 나빠지는 곳은 없음. 단이 하나 늘 때마다 신장률이 약 3%, "
    "상자 하나의 시간이 약 0.5초씩 늘어남 (더 높이 올라갔다 내려와야 해서)",
    "- 꺾이는 곳은 11단. 신장률이 100%가 되어 팔이 일직선이라 수직으로 오르내리는 동작을 못 함. 12단은 닿지 않음",
    "- 수평 거리보다 높이가 먼저 한계에 닿음. 툴이 아래를 향한 채 442mm라서 손목이 더미보다 그만큼 위에 있어야 하기 때문",
    "- 맨 위 단에서 로터를 스캔하고 집는 자세도 계산: 집기 신장률이 9단 91%, 10단 94%, 11단 97%. 단 수를 묶는 것은 집기가 아니라 빈 상자 쌓기",
    "- 그래서 한계는 데이터가 아니라 기준이 정함. '신장률 90% 미만'이면 7단, '닿는 한계에서 2단 뺀다'면 9단. 9단만의 특별한 이유는 찾지 못함",
    "배치를 바꾸면 (자세 계산, 시뮬은 10단까지만) :",
])
y = below(table(slide, [
    ["배치", "9단", "10단", "11단", "12단", "13단"],
    ["지금", "93%", "96%", "100%", "못 닿음", "못 닿음"],
    ["두 팔레트를 0.10m 당김", "90%", "94%", "97%", "못 닿음", "못 닿음"],
    ["받침대를 0.20m 높임", "87%", "90%", "93%", "96%", "못 닿음"],
    ["0.10m 당김 + 받침대 0.20m", "85%", "88%", "91%", "94%", "98%"],
], y, [2.4, 0.9, 0.9, 0.9, 0.9, 0.9]))
rest = [
    "- 효과가 큰 쪽은 높이. 받침대를 0.20m 높이면(또는 그리퍼의 200mm 익스텐션을 빼면) 11단이 지금의 9단과 같은 93%가 됨",
    "한계와 확인할 것 :",
    "- 고정 관절로 붙였다 떼므로 상자가 잘 물리는지는 이 시뮬로 판단할 수 없음. 시뮬의 로봇은 강체라 팔이 펴질수록 커지는 처짐도 없음",
    "- 실물 상자의 높이는 약 90mm (시뮬은 다른 과제에서 가져온 105mm 모델). 더미 높이로만 환산하면 실물은 한 단쯤 더 쌓임: "
    "시뮬 9단(945mm)은 실물 10단(900mm)보다 조금 높고, 시뮬의 한계 11단(1155mm)은 실물 12단(1080mm)과 13단(1170mm) 사이",
    "- 가정값으로 한 계산: 로터 3층을 채운 상자 54개(9단)는 약 730kg, 6층이면 약 1.4톤. 팔레트 정격 하중과 실제로 들어오는 단 수가 "
    "로봇의 여유보다 먼저 한계를 정할 수 있음",
    "- 실물 상자에 포개지는 턱이 없다면, 높은 더미는 로봇이 닿더라도 팔레트를 옮길 때 넘어질 수 있음",
]
notes(slide, rest, y)

# 12/11 pages. Numbers: ~/factroy/logs/e1_*, e2_*, e4_* and the [SIM] summary lines of those runs, tools/worktime.py output
LV = {  # 12/11 afternoon (3, 6, 9 levels and the corrected model): logs/lv*_*, tools/levels.py and tools/worktime.py output (E1b calibration)
    "picks": "214번 모두 성공", "skipped": "2개", "moved": "54개, 막힘 0", "time": "32분 12초",
    "per_level": "215초 (234 -> 218)", "parts": "222 / 1025 / 152 / 532초",
    "steady": "- 단 하나를 비우는 시간이 3분 13초(3단), 3분 26초(6단), 3분 35초(9단)로 거의 같아서 작업 시간은 단 수에 거의 비례함. "
              "더미가 높을수록 조금 느는 것은 오르내리는 거리가 길어지고, 위 단의 툴 교체에 경유점이 들어가기 때문",
    "e3_note": "- 이 쪽과 ⑮쪽의 시간은 로터를 높이 놓던 고치기 전 모델 값. 놓는 높이를 고쳐 다시 계산하면 지금 공정 15.7시간, "
               "고른 공정 8.2시간(-48%)이고 공정 안의 순서는 같음. 다시 계산한 표는 ⑲쪽",
    "recalibrated": "- ⑱쪽의 세 가지를 시간 모델에도 넣고, E1을 고친 프로그램으로 다시 돌린 E1b(550초)로 다시 보정함: 이동 명령마다 도착 대기 7ms. "
                    "동작별 평균은 시뮬과 모델이 1.4% 안으로 같음 (스캔 1.10 / 1.11초, 집기 7.00 / 6.99초, 툴 교체 7.84 / 7.95초, 상자 옮기기 7.90 / 7.87초)",
    "pallet_rows": [
        ["공정 안", "고치기 전", "고친 뒤", "로터 한 개당", "지금보다"],
        ["지금: 집을 때마다 찍기", "14.8시간", "15.7시간", "10.23초", "-"],
        ["한 번 찍고 3개", "12.2시간", "13.1시간", "8.54초", "-17%"],
        ["한 번 찍고 6개", "11.6시간", "12.4시간", "8.11초", "-21%"],
        ["나오면서 찍기", "12.6시간", "13.4시간", "8.76초", "-14%"],
        ["들고 옮길 때 관절 속도 0.9", "13.7시간", "14.5시간", "9.45초", "-8%"],
        ["곧게 오르내리기 빠르게", "11.7시간", "12.6시간", "8.23초", "-20%"],
        ["빠른 동작 모두 (위 두 가지)", "10.6시간", "11.4시간", "7.45초", "-27%"],
        ["한 번 찍고 3개 + 빠른 동작", "8.1시간", "8.8시간", "5.76초", "-44%"],
        ["한 번 찍고 6개 + 빠른 동작", "7.4시간", "8.2시간", "5.34초", "-48%"],
    ],
    "level_rows": [
        ["상자마다 로터 153개 (괄호: 로터 한 개당)", "3단 (2754개)", "6단 (5508개)", "9단 (8262개)"],
        ["지금 공정", "7.7시간 (10.06초)", "15.7시간 (10.23초)", "23.7시간 (10.34초)"],
        ["고른 공정", "4.0시간 (5.23초)", "8.2시간 (5.34초)", "12.4시간 (5.39초)"],
        ["줄어든 비율", "-48%", "-48%", "-48%"],
    ],
    "model_notes": [
        "해석 :",
        "- 놓는 높이를 고치니 집기마다 놓는 상자 쪽으로 내려갔다 올라오는 동작이 더해져 모든 안이 6 ~ 10% 늘었음. 빠른 안일수록 더해진 동작의 몫이 커서 "
        "더 늚. 고른 공정이 가장 빠르다는 결론과 안의 순서는 그대로이고, 줄어드는 비율은 -50%에서 -48%가 됨",
        "- 단 수가 늘어도 로터 한 개당 시간은 거의 같음 (지금 공정 10.06 ~ 10.34초, 고른 공정 5.23 ~ 5.39초). 그래서 팔레트 시간은 단 수에 비례하고 "
        "고른 공정의 효과(-48%)도 단 수와 관계없음",
        "- 툴 교체와 빈 상자 옮기기는 9단에서도 합쳐 12 ~ 13분(1 ~ 2%)이라 꽉 찬 상자에서는 시간에 거의 영향이 없음",
    ],
}
slide, y = page("한 내용 ⑪: 피킹, 툴 교체, 쌓기를 하나로 (12/11)", [
    "무엇을 만들었나 :",
    "- 12/08에 따로 만든 피킹 시뮬(sim.py)과 쌓기 장면(stack.py)을 sim.py 하나로 합침. 들어오는 팔레트의 맨 위 단부터, 한 단의 상자 "
    "6개에서 로터를 다 집고 -> 거치대에서 상자 그리퍼로 바꿔 달고 -> 그 단의 빈 상자 6개를 빈 상자 팔레트로 옮기고 -> 로터 그리퍼로 "
    "돌아와 아래 단으로 내려감",
    "- 거치대는 12/08에 제안한 E 자리(로봇 뒤 왼쪽, 로봇 축에서 x -0.62m, y 0.75m)로 정함 (12/11 동의). 슬롯 두 개를 0.30m 간격으로 "
    "두고 분리면 높이는 0.60m",
    "- 툴 교체 한 번: 지금 툴을 제 슬롯 0.22m 위로 -> 곧게 내려가 걸고 풀기 -> 다른 슬롯 위로 -> 곧게 내려가 잠그기 -> 곧게 올라오기. "
    "시뮬에서 7.3 ~ 8.4초",
    "- 동작마다 걸린 시간을 logs/events.csv에 남기게 함 (스캔, 집기, 툴 교체, 상자 옮기기의 시작과 끝, 촬영 시간, 비전 계산 시간). "
    "다음 쪽부터의 시간 비교는 모두 이 기록에서 나옴",
    "왜 이렇게 했나 (고려한 것) :",
    "- 한 단씩 묶은 이유: 한 단을 다 비워야 그 아래 단을 집을 수 있고, 툴 교체는 한 단에 두 번(로터 -> 상자, 상자 -> 로터)이 최소. "
    "상자를 하나 비울 때마다 치우면 교체가 한 단에 12번이 됨",
    "- 시뮬에서는 툴을 물리적으로 떼었다 붙이지 않음. 손목의 툴과 거치대의 툴을 보이고 숨기며 충돌체도 같이 켜고 끄고, 기구학의 "
    "툴 끝 길이를 로터 그리퍼 445mm -> 분리면 263mm -> 상자 그리퍼 442mm로 바꿈. 체결은 실물 툴체인저(JTCRA-40)가 하는 일이고, "
    "이번에 볼 것은 교체 동작이 닿는지, 걸리는지, 몇 초 걸리는지이기 때문",
    "- 거치대에서도 '위에서 곧게 내려가고 곧게 올라온다'는 피킹, 쌓기와 같은 규칙만 씀. 충돌 회피 경로 계획이 없어서 규칙 하나로 간섭을 피하는 방식을 유지",
    "- 바로 큰 실험을 돌리지 않고, 상자 하나에 로터 3개인 작은 실행으로 교체 장면을 영상으로 먼저 확인함",
    "확인 실행 (E1: 2단 12상자, 상자마다 로터 4개) :",
    "- 48개 중 47개를 집음 (실패 0). 1개는 벽에 걸려 집을 방법이 없다고 판단해 건너뜀. 툴 교체 4번, 빈 상자 12개를 막힘 없이 옮김. 작업 시간 537초",
    "- 쌓은 상자가 겨눈 자리에서 0.0mm인 것은 이 실행에 놓는 자리 오차를 넣지 않았기 때문. 오차(±3mm)를 넣은 검증은 12/08 쌓기 시뮬(최대 4.2mm)",
])
fill(slide, ["toolchange_sim.png"], y, ["툴 교체 장면 (영상에서 잘라냄). 위: 로터 그리퍼 -> 상자 그리퍼, 아래: 상자 그리퍼 -> 로터 그리퍼"], 2.6)

slide, y = page("한 내용 ⑫: 작업 시간 실험의 설계와 시간 모델 (12/11)", [
    "무엇을 견주었나 :",
    "- 목표는 성공률을 잃지 않으면서 한 팔레트를 비우는 작업 시간이 가장 짧은 공정",
    "- 한 번 찍고 여러 개 집기(3개, 6개): 한 장의 영상에서 서로 60mm 넘게 떨어진 로터만 골라 연달아 집음. 로터 중심 간격이 39mm라 "
    "하나를 집을 때 핀과 조가 바로 옆 로터를 건드릴 수 있어서, 이웃은 다음 스캔으로 미룸",
    "- 빠른 동작: 들고 옮길 때 관절 속도 비율 0.5 -> 0.9 (빈손일 때와 같게), 구멍 30mm 위까지 곧게 내려가기 0.3 -> 0.6m/s, "
    "넣는 마지막 30mm 0.05 -> 0.1m/s, 빼 올리기 0.2 -> 0.5m/s",
    "- 나오면서 찍기(모델만): 로터를 들고 나오는 길에 스캔 자세에서 다음 것을 찍고, 비전은 놓으러 가는 동안 계산한다고 봄",
    "- 셀 배치(모델만): 로터를 놓는 상자의 자리, 툴 거치대 자리 A, D, E",
    "왜 시뮬과 모델을 같이 썼나 (고려한 것) :",
    "- 시뮬은 물리가 있어서 놓침, 막힘, 이웃 교란이 보이지만, 이 노트북(RAM 15GB)으로는 로터 5508개가 든 팔레트 전체를 돌릴 수 없음. "
    "꽉 찬 상자 하나(153개)에서 40개씩이 감당할 수 있는 규모",
    "- 그래서 성공률과 짧은 구간의 시간은 시뮬로 재고(E2), 팔레트 전체와 배치는 시간 모델로 셈(E3). 모델이 시뮬과 맞는지는 E1 실측으로 확인",
    "- 시간 모델: sim.py와 같은 순서로 동작 명령을 적되, 역기구학은 견본 로터마다 한 번만 풀어 두고 공정 안마다 시간만 다시 셈 "
    "(견본 322개, 안 9가지에 2분 이내). 동작 하나의 시간은 관절 속도 한계와 5차 다항식 궤적(최대 속도가 평균의 1.875배)으로 정함",
    "- 보정한 값은 하나뿐: 명령마다 '도착했다'고 판정할 때까지 기다리는 시간. E1에 맞추니 9ms",
    "- 작업 시간 = 시뮬의 동작 시간 + 스캔마다 (촬영 0.5초(가정) - 시뮬의 렌더 0.17초) + 비전 계산 시간(이 노트북에서 실측). "
    "시뮬의 렌더 시간은 실제 카메라와 관계가 없어서 바꿔 넣음",
])
y = below(table(slide, [
    ["실험", "내용", "결과"],
    ["E1 지금 공정", "2단 12상자, 상자마다 로터 4개. 통합 실행 (영상)", "47 / 47, 537초"],
    ["E2 공정 안 6가지", "꽉 찬 상자(3층 153개) 하나에서 안마다 40개. 같은 난수 씨앗이라 로터 배치가 같음", "모두 40 / 40"],
    ["E3 시간 모델", "한 팔레트(6단 x 6상자 x 153개 = 5508개). 공정 안 9가지와 셀 배치", "⑭, ⑮쪽"],
    ["E4 고른 공정", "E1과 같은 장면에 한 번 찍고 6개 + 빠른 동작 (영상)", "47 / 47, 361초"],
], y, [1.4, 4.0, 1.5]))
below(table(slide, [
    ["E1의 동작 (평균)", "스캔 (가운데값)", "집기", "툴 교체", "상자 옮기기"],
    ["시뮬 실측", "1.10초", "6.70초", "7.84초", "7.90초"],
    ["시간 모델", "1.11초", "6.69초", "7.97초", "7.89초"],
], y, [1.7, 1.3, 1.3, 1.3, 1.3]))

slide, y = page("한 내용 ⑬: 집는 공정 안 비교 (E2, 12/11)", [
    "조건 :",
    "- 로터 3층(153개)을 채운 상자 하나에서 공정 안마다 40개를 집음. 같은 난수 씨앗(같은 로터 배치와 조명), 깨끗한 깊이, 마찰 0.3",
    "- 시간은 성공한 로터 한 개당 작업 시간. 스캔은 상자 위 스캔 자세로 가서 찍고 비전을 돌리기까지, 집기는 넣고 쥐고 빼서 놓는 상자에 놓기까지",
])
y = below(table(slide, [
    ["공정 안", "한 개당", "지금보다", "성공", "스캔 수", "집기 한 번"],
    ["지금: 집을 때마다 찍기", "9.14초", "-", "40 / 40", "40", "6.10초"],
    ["한 번 찍고 3개", "7.45초", "-18%", "40 / 40", "14", "6.40초"],
    ["한 번 찍고 6개", "6.97초", "-24%", "40 / 40", "7", "6.49초"],
    ["빠른 동작", "6.37초", "-30%", "40 / 40", "40", "3.60초"],
    ["한 번 찍고 3개 + 빠른 동작", "4.86초", "-47%", "40 / 40", "14", "3.91초"],
    ["한 번 찍고 6개 + 빠른 동작", "4.46초", "-51%", "40 / 40", "7", "3.98초"],
], y, [2.4, 0.9, 0.9, 0.9, 0.8, 1.0]))
y = notes(slide, [
    "알게 된 것 :",
    "- 스캔 비용은 대부분 비전 계산. 꽉 찬 상자에서는 후보 51개를 하나하나 CAD와 겹쳐 맞추느라 스캔마다 1.70초 걸림 (E1처럼 로터가 "
    "몇 개뿐이면 0.29초). 그래서 상자가 꽉 차 있을수록 한 번 찍고 여러 개 집는 효과가 큼",
    "- 한 번에 여러 개를 집으면 집기 한 번이 6.10초 -> 6.49초로 조금 늚. 놓는 상자에서 다음 로터로 바로 가는 이동이 스캔 대신 집기에 잡히기 때문",
    "- 곧게 오르내리는 동작(구멍 위로 내려가기, 넣기, 빼 올리기)이 집기 시간의 절반 남짓. 빠른 동작만 바꿔도 집기 한 번이 6.10초 -> 3.60초",
    "- 두 가지가 줄이는 몫(찍기와 집기)이 달라서 함께 쓰면 -51%. 6개는 3개보다 4% 더 줄어듦",
    "- 추정 오차는 모든 안에서 평균 0.05mm(최대 0.14mm). 한 번 찍고 6개를 이어 집어도 40 / 40. 다만 스캔 뒤에 이웃 로터가 얼마나 움직였는지는 따로 재지 않음",
], y)
fill(slide, ["picking_variants.png"], y, ["E2 결과: 성공한 로터 한 개당 작업 시간 (빠른 동작 = 들고 옮길 때 0.9, 내려가기 0.6, 넣기 0.1, 빼기 0.5m/s)"], 2.6)

slide, y = page("한 내용 ⑭: 한 팔레트를 비우는 시간 - 시간 모델 (E3, 12/11)", [
    "정정 (12/11 오후) :",
    LV["e3_note"],
    "조건 :",
    "- 한 팔레트 = 6단 x 6상자 x 로터 153개(3층) = 5508개. 상자마다 층마다 견본 로터 3개(모두 322개. 벽에 걸려 집을 수 없는 자리는 뺌)의 "
    "평균에 로터 수를 곱하고, 툴 교체(단마다 2번)와 빈 상자 옮기기(36개)를 더함",
    "- 비전 계산은 꽉 찬 상자를 찍은 E2의 실측 1.70초, 촬영은 0.5초(가정). 물리가 없어서 놓침, 막힘, 이웃 교란은 없고 성공률은 E2에서 봄",
])
y = below(table(slide, [
    ["공정 안", "한 팔레트", "로터 한 개당", "지금보다"],
    ["지금: 집을 때마다 찍기", "14.8시간", "9.67초", "-"],
    ["한 번 찍고 3개", "12.2시간", "7.98초", "-18%"],
    ["한 번 찍고 6개", "11.6시간", "7.55초", "-22%"],
    ["나오면서 찍기", "12.6시간", "8.20초", "-15%"],
    ["들고 옮길 때 관절 속도 0.9", "13.7시간", "8.95초", "-7%"],
    ["곧게 오르내리기 빠르게", "11.7시간", "7.67초", "-21%"],
    ["빠른 동작 모두 (위 두 가지)", "10.6시간", "6.96초", "-28%"],
    ["한 번 찍고 3개 + 빠른 동작", "8.1시간", "5.26초", "-46%"],
    ["한 번 찍고 6개 + 빠른 동작", "7.4시간", "4.84초", "-50%"],
], y, [3.0, 1.3, 1.3, 1.3]))
notes(slide, [
    "해석 :",
    "- 지금 공정의 14.8시간 중 집기가 10.8시간, 찍기가 3.9시간. 툴 교체(한 팔레트에 1.6분)와 빈 상자 옮기기(5.7분)는 합쳐도 1%가 안 됨. "
    "그래서 줄일 곳은 찍기와 곧게 오르내리는 동작",
    "- 한 번 찍고 6개 + 빠른 동작이면 7.4시간(-50%). 시뮬(E2)의 -51%와 거의 같아서, 모델과 시뮬이 같은 결론을 냄",
    "- 나오면서 찍기(-15%)는 한 번 찍고 3개(-18%)보다도 덜 줄고, 로터를 든 채 찍으므로 든 로터가 화면을 가릴 수 있어 고르지 않음",
    "- 들고 옮길 때만 빠르게 하는 것은 -7%로 작음. 옮기는 시간보다 곧게 오르내리는 시간이 더 길기 때문",
    "주의 :",
    "- 시간 식은 시뮬의 팔(관절 속도 한계와 5차 궤적)을 따른 것이라 실제 FANUC 제어기의 가감속, 경로 블렌딩과는 다름. "
    "절대 시간보다 공정 안끼리의 비율을 보는 데 씀",
], y)

slide, y = page("한 내용 ⑮: 셀 배치가 시간에 주는 영향 (E3, 12/11)", [
    "로터를 놓는 상자의 자리 :",
    "- 지금 자리(로봇 축에서 x 0, y 0.85m)는 12/08에 빈 상자 팔레트를 -y 쪽에 두면서 반대편으로 옮긴 가정값. 실제로 로터를 어디에 놓는지는 아직 모름",
    "- 0.1m 간격의 자리마다 3단째 상자에서 집을 때의 로터 한 개당 시간을 계산. 팔레트, 받침대, 거치대와 겹치거나 닿지 않는 자리는 뺌",
    "- 들어오는 팔레트 쪽(+x)으로 옮길수록 빨라짐: 지금 9.60초 -> (0.6, 0.8)에서 8.57초(-11%) -> (1.2, 0.8)에서 8.16초(-15%). "
    "지금 자리는 집는 상자에서 바닥 회전축(J1)을 약 90도 돌아야 하는데 그 각이 줄기 때문",
    "- 다만 (1.2, 0.8)은 팔레트가 드나드는 길과 가까움. 실제 놓는 곳이 정해지지 않아 배치는 바꾸지 않았고, 정해지면 같은 계산을 다시 돌리면 됨",
    "툴 거치대의 자리 :",
    "- 한 단마다 툴 교체 두 번에 드는 시간: A 14.5초, D 15.0초, E 15.9초. 한 팔레트(6단)로 쳐도 E와 A의 차이는 약 8초로, 14.8시간에 비하면 없는 것과 같음",
    "- 그래서 거치대 자리는 시간이 아니라 다른 동선과 겹치지 않는지로 정하는 것이 맞고, 12/08의 판단(E)을 그대로 둠",
])
fill(slide, ["drop_map.png"], y, ["놓는 상자의 가운데가 올 자리마다 로터 한 개당 시간 (빈 칸은 겹치거나 닿지 않는 곳, 별이 가장 빠른 자리)"], 4.4)

slide, y = page("한 내용 ⑯: 고른 공정으로 다시 돌리기 (E4, 12/11)", [
    "조건 :",
    "- E1과 같은 장면(2단 12상자, 상자마다 로터 4개, 같은 난수 씨앗)에 한 번 찍고 6개 + 빠른 동작을 적용",
])
y = below(table(slide, [
    ["", "E1 지금 공정", "E4 고른 공정", "바뀜"],
    ["집기 성공", "47 / 47", "47 / 47", "같음"],
    ["스캔", "59번, 60초", "29번, 26초", "-57%"],
    ["집기", "47번, 315초 (한 번 6.70초)", "47번, 200초 (한 번 4.25초)", "-37%"],
    ["툴 교체", "4번, 31초", "4번, 31초", "같음"],
    ["빈 상자 옮기기", "12개, 95초", "12개, 86초", "-9%"],
    ["촬영 0.5초와 비전 계산으로 바꾼 몫", "+36초", "+18초", "-50%"],
    ["작업 시간", "537초", "361초", "-33%"],
], y, [2.3, 1.9, 1.9, 0.8]))
y = notes(slide, [
    "해석 :",
    "- E2(-51%)보다 덜 준 이유: 상자마다 로터가 4개뿐이라 한 번 찍고 6개를 다 쓰지 못하고(스캔 한 번에 1.6개), 상자가 비었는지 "
    "확인하는 스캔이 상자마다 한 번씩 남음. 로터가 적어 비전 계산도 원래 짧았음(0.29초)",
    "- 툴 교체와 상자 옮기기(117초)는 공정을 바꿔도 거의 그대로라 이 작은 실행에서는 전체의 1/3이 됨. 꽉 찬 팔레트에서는 1% 미만",
], y)
fill(slide, ["e1_vs_e4.png"], y, ["같은 시뮬 시각(약 238초): 왼쪽 E1은 아직 위 단의 빈 상자를 옮기는 중, 오른쪽 E4는 이미 아래 단에서 집는 중 (4배속 영상)"], 2.1)

# 12/11 afternoon: 3, 6, 9 levels. Numbers: ~/factroy/logs/lv{3,6,9}_*, tools/levels.py and tools/worktime.py output (logs/levels_model.csv)
slide, y = page("한 내용 ⑰: 상자 3단, 6단, 9단 통합 실행 (12/11)", [
    "왜 했나 :",
    "- 실제 팔레트가 몇 단으로 들어오는지 아직 모르고, 12/08 쌓기 시뮬에서 지금 배치로 닿는 한계가 11단이었음. 단 수가 바뀌어도 "
    "고른 공정이 그대로 되는지, 시간이 어떻게 늘어나는지 보려고 3단, 6단, 9단을 같은 프로그램으로 끝까지 돌림",
    "조건 :",
    "- 고른 공정(한 번 찍고 6개 + 빠른 동작). 단마다 상자 6개, 상자마다 로터 4개(바닥에 한 층). 같은 난수 씨앗이고 단 수만 다름",
    "- 상자마다 로터를 4개만 넣은 이유: 9단을 꽉 채우면 로터 8,262개를 물리로 둬야 해서 이 노트북(RAM 15GB)으로는 못 돌림. "
    "꽉 찬 상자의 시간은 시간 모델로 셈 (⑳쪽)",
    "- 세 경우 모두 ⑱쪽의 세 가지(놓는 높이, 시작 자세, 거치대 경유점)를 고친 프로그램으로 다시 돌린 결과",
])
y = below(table(slide, [
    ["", "3단", "6단", "9단"],
    ["상자 / 로터", "18개 / 72개", "36개 / 144개", "54개 / 216개"],
    ["집기", "71번 모두 성공", "142번 모두 성공", LV["picks"]],
    ["벽에 붙어 건너뛴 로터", "1개", "2개", LV["skipped"]],
    ["빈 상자 옮기기", "18개, 막힘 0", "36개, 막힘 0", LV["moved"]],
    ["작업 시간", "9분 38초", "20분 35초", LV["time"]],
    ["단 하나 (평균, 위 단 -> 아래 단)", "193초 (197 -> 188)", "206초 (215 -> 197)", LV["per_level"]],
    ["찍기 / 집기 / 툴 교체 / 옮기기", "67 / 331 / 47 / 133초", "151 / 674 / 96 / 314초", LV["parts"]],
], y, [2.3, 1.55, 1.55, 1.55]))
y = notes(slide, [
    "알게 된 것 :",
    "- 시도한 집기는 세 경우 모두 성공. 건너뛴 로터는 모두 벽에 붙어 그리퍼 조가 들어갈 방향이 없다고 판단한 것 (12/08 벽 간섭 지도의 집을 수 없는 자리)",
    LV["steady"],
    "- 같은 공정에서도 단마다 조금 다름 (6단 기준): 빈 상자 옮기기는 맨 위 단과 맨 아래 단이 62초로 가운데 단(43초)보다 김. "
    "맨 위 단의 상자는 빈 상자 팔레트의 맨 아래로, 맨 아래 단의 상자는 맨 위로 가서 오르내리는 거리가 가장 길기 때문. "
    "툴 교체는 위 두 단에서 거치대 위 경유점(⑱쪽 ③)을 거쳐 한 번에 1초쯤 더 걸림",
], y)

slide, y = page("한 내용 ⑱: 단을 높이며 찾아 고친 문제 세 가지 (12/11)", [
    "① 로터를 놓는 높이 :",
    "- 문제: 집은 높이 그대로 놓는 상자 위에서 로터를 놓고 있었음. 위 단에서 집을수록 로터가 더 높은 곳에서 떨어짐 (2단인 E1에서는 드러나지 않음)",
    "- 고침: 놓는 상자 테두리 60mm 위(핀 끝 0.285m)까지 내려가 놓고 다시 올라옴. sim.py와 시간 모델 둘 다. E1을 다시 돌린 E1b는 550초(고치기 전 537초)",
    "② 시작 자세 :",
    "- 문제: 첫 9단 실행에서 시작하자마자 더미가 무너져 8개만 집음. 시작 자세의 툴 끝이 0.95m인데 9단 더미의 꼭대기는 1.07m라 "
    "그리퍼가 맨 위 상자와 겹친 채 시작했음",
    "- 고침: 더미 꼭대기 + 0.15m가 시작 자세의 툴 끝보다 높으면 시작 자세를 그 높이로 올림 (8단부터 해당)",
    "③ 거치대로 가는 길 :",
    "- 문제: 두 번째 9단 실행에서 빈 상자를 옮긴 뒤 거치대로 돌아가는 관절 이동이 들어오는 더미 위를 스쳐 맨 위 상자 하나가 날아감 "
    "(시뮬 약 210초). 나중에 그 상자를 옮기려고 붙였을 때 떨어진 자리 그대로 붙어 끌려가며 더미가 무너짐 (약 390초). 집기 52 / 55, 막힌 동작 29번",
    "- 확인: 시간 모델의 동작 기록으로 툴 끝과 더미 꼭대기의 거리를 계산하니, 9단을 비운 뒤 테두리보다 39mm 아래, 8단을 비운 뒤 8mm 위를 지남",
    "- 고침: 더미 꼭대기 + 0.05m가 거치대에 드나드는 높이(툴 끝 0.64m)보다 높으면, 거치대 위 그 높이의 경유점을 거쳐 드나들고 "
    "교체 뒤에도 그 높이에서 다음 동작을 시작함. 고친 뒤 가장 가까울 때 95mm 위",
    "왜 이제야 보였나 (고려한 것) :",
    "- 세 문제 모두 더미가 높을 때만 드러남. 12/08 쌓기 시뮬에는 거치대가 없었고 E1, E4는 2단이었음",
    "- 충돌 회피 경로 계획 없이 높이 규칙으로 간섭을 피하는 방식이라, 단 수나 배치가 바뀌면 그 규칙의 여유를 다시 계산해야 함. "
    "이번처럼 시간 모델의 동작 기록으로 미리 계산할 수 있음",
])
fill(slide, ["lv9_knock.png", "lv9_topple.png"], y, ["두 번째 9단 실행: 거치대로 가는 길에 친 상자가 날아감 (시뮬 220초)",
                                                    "같은 실행: 그 상자를 옮기다 더미가 무너짐 (시뮬 387초)"], 2.3)

slide, y = page("한 내용 ⑲: 놓는 높이 정정과 시간 모델 다시 계산 (12/11)", [
    "무엇을 바꿨나 :",
    LV["recalibrated"],
    "- E2(⑬쪽)와 E4(⑯쪽)는 고치기 전 프로그램으로 잰 값이라 그대로 둠. 놓는 동작은 두 공정에 똑같이 더해지므로, 줄어드는 비율은 아래 모델로 다시 봄",
    "한 팔레트(6단 x 6상자 x 153개 = 5508개)를 비우는 시간 :",
])
y = below(table(slide, LV["pallet_rows"], y, [2.6, 1.1, 1.1, 1.1, 1.0]))
notes(slide, LV["model_notes"][:2], y)

slide, y = page("한 내용 ⑳: 시간 모델 - 상자 3단, 6단, 9단 (12/11)", [
    "조건 :",
    "- 상자마다 로터 153개(3층)를 채운 팔레트를 단 수만 바꿔 계산. 공정은 지금 공정과 고른 공정, 보정과 비전 계산 시간은 ⑲쪽과 같음",
])
y = below(table(slide, LV["level_rows"], y, [2.2, 1.55, 1.55, 1.55]))
y = notes(slide, ["해석 :"] + LV["model_notes"][2:], y)
y = fill(slide, ["levels.png"], y, ["왼쪽: 시뮬 작업 시간(상자마다 로터 4개). 가운데: 시뮬에서 단 하나에 든 시간. 오른쪽: 시간 모델(상자마다 153개)"], 2.4)
fill(slide, ["levels_grid.png"], y, ["비교 영상의 한 장면 (8배속, 시뮬 400초): 칸마다 단 수, 지금 하는 일, 작업 시간. 오른쪽 아래는 세 경우의 작업 시간 막대"], 3.0)

slide, y = page("12/11 정리: 제안하는 공정과 한계", [
    "제안하는 공정 :",
    "- 한 번 찍고, 서로 60mm 넘게 떨어진 로터를 6개까지 이어서 집음. 그 사이 이웃 로터는 다음 스캔으로 미룸",
    "- 곧게 오르내리는 동작을 빠르게: 구멍 위로 내려가기 0.6m/s, 넣기 0.1m/s, 빼 올리기 0.5m/s. 들고 옮길 때 관절 속도는 빈손과 같게(0.9)",
    "- 툴 교체는 한 단에 두 번(최소). 거치대 자리는 시간과 관계가 거의 없으므로 동선으로 정함 (E)",
    "- 효과: 시뮬에서 성공률을 유지하며 로터 한 개당 -51%(E2), 통합 실행 -33%(E4). 놓는 높이를 고친 모델로 한 팔레트 15.7시간 -> 8.2시간(-48%, ⑲쪽)",
    "- 상자 3단, 6단, 9단도 끝까지 비움: 시도한 집기 427번 모두 성공, 단 하나에 3분 13초 ~ 3분 35초 (상자마다 로터 4개, ⑰쪽)",
    "한계 :",
    "- 성공률 100%는 공정 안마다 40개(E2)와 47개(E1, E4)로, 잡음 없는 깊이, 마찰 0.3, 강체 로봇에서 얻은 값. 실물의 실패율을 말해 주지 않음",
    "- 넣기 0.1m/s, 빼 올리기 0.5m/s는 시뮬에서만 확인. 실물에서는 핀이 윗면을 찍을 때의 충격, 오일 묻은 로터가 빠질 가능성, 팔의 처짐을 따로 봐야 함",
    "- 촬영 0.5초와 툴체인저 잠금 0.5초는 가정값이고, 비전 계산 1.70초는 이 노트북에서 돈 Python 값. 셋 다 실물 값으로 바뀌면 시간 모델을 다시 돌림",
    "- 충돌 회피 경로 계획 없이 높이 규칙으로 간섭을 피하므로, 단 수나 배치가 바뀌면 경로의 여유를 다시 계산해야 함 (⑱쪽)",
])
fill(slide, ["worktime_bars.png"], y, ["한 팔레트를 비우는 시간 (E3 모델, 놓는 높이 정정 후): 진한 파랑 = 집기, 옅은 파랑 = 찍기. 툴 교체와 빈 상자 옮기기는 막대 끝의 얇은 띠"], 4.0)

# 12/13 보완: how far the results can be trusted
slide, y = page("어디까지 믿을 수 있나 ①: 성공률 100%의 뜻과 시뮬 가정", [
    "성공률 100%가 말해 주는 것 :",
    "- n번 해서 한 번도 실패하지 않았을 때, 실패율의 95% 상한은 약 3 / n (rule of three)",
    "- 공정 안마다 40번(E2): 실패율 7.5% 아래. 통합 실행 47번(E1, E4): 6.4% 아래. 3, 6, 9단 실행 전체 427번: 0.7% 아래",
    "- 그것도 아래 표의 시뮬 가정 안에서의 이야기. 실물의 실패율은 가정이 하나씩 깨질 때마다 따로 재야 함",
    "시뮬의 가정과 실물에서 예상되는 영향 :",
])
y = below(table(slide, [
    ["시뮬의 가정", "실물에서 예상되는 영향", "어떻게 잴까"],
    ["깊이 영상이 완벽함 (잡음 0.3mm와 결손은 70 / 70, 반사와 오일은 없음)",
     "금속 반사와 오일로 구멍 후보를 놓치거나 잘못 찾음. 다시 찍기가 늘어 시간도 늘어남",
     "실물 상자 깊이 몇 장에 같은 비전 코드를 돌려 후보 수와 위치 차이를 비교"],
    ["로봇은 강체이고 명령한 자리에 정확히 감",
     "445mm 툴 끝에서 각도 0.2°가 1.55mm. 반경 틈 약 2.2mm를 캘리브레이션, 툴체인저 재결합과 나눠 써야 함",
     "hand-eye 뒤 툴 끝으로 아는 점을 여러 자세에서 찍어 오차의 평균과 최대를 잼"],
    ["마찰 0.3 (0.1은 지금 공정으로 12 / 12만 확인)",
     "오일 묻은 금속은 0.1 ~ 0.15. 빠른 빼 올리기(0.5m/s)에서 로터가 핀에서 빠질 수 있음",
     "시뮬: 마찰 0.1로 고른 공정 다시. 실물: 빼 올리기 속도별로 20번씩 놓친 횟수"],
    ["가벼운 로터(81g)가 핀에 밀려 맞춰짐 (3.1mm 어긋나도 성공)",
     "실물은 이웃 로터에 물려 안 밀릴 수 있음. 허용 오차는 이론값 2.2mm로 봄",
     "실물에서 1, 2, 3mm 어긋나게 넣어 걸리는 지점을 찾음"],
    ["상자와 팔레트가 고정됨", "그리퍼가 벽을 치면 상자가 밀리고, 지게차 적재는 수 cm 어긋남",
     "스캔마다 상자 테두리를 찾아 기준을 다시 잡고 밀린 거리를 기록"],
    ["촬영 0.5초, 툴체인저 잠금 0.5초는 가정. 비전 1.70초는 노트북 Python 값",
     "시간 모델의 절대값이 바뀜", "실물 값을 재서 모델에 넣음. 값이 틀려도 공정 순위가 같은지는 ②쪽"],
], y, [2.3, 2.5, 2.1], font_pt=9))
notes(slide, [
    "왜 이 표를 만들었나 (고려한 것) :",
    "- 시뮬 결과의 숫자보다, 어느 가정이 깨지면 어느 숫자가 바뀌는지를 먼저 정해 두어야 실물 시험의 순서를 정할 수 있음",
    "- 시험 순서 제안: 위치 오차(hand-eye) -> 깊이 품질 -> 마찰과 빼 올리기 속도. 앞의 것이 틀리면 뒤의 시험이 의미 없음",
], y)

# 12/13 보완: sensitivity and what is left in 5.34 s (factroy/tools/remaining.py, model only)
fit(FACTROY / "previews" / "19_remaining.png", "remaining.png")
slide, y = page("어디까지 믿을 수 있나 ②: 가정이 틀려도 1위인가", [
    "방법 :",
    "- 시간 모델(⑫쪽)에서 가정값을 하나씩만 바꿔 공정 안 9가지를 다시 계산 (tools/remaining.py, 시뮬은 안 돌림)",
])
y = below(table(slide, [
    ["바꾼 가정", "지금 공정", "고른 공정", "줄어든 비율", "고른 공정 순위"],
    ["기본 (촬영 0.5초, 비전 1.70초, 멈춤 판정 7ms)", "15.7시간", "8.2시간", "-48%", "1위"],
    ["촬영 1.0초", "16.4시간", "8.3시간", "-50%", "1위"],
    ["비전 계산 절반 (0.85초)", "14.4시간", "8.0시간", "-45%", "1위"],
    ["비전 계산 두 배 (3.4초)", "18.3시간", "8.6시간", "-53%", "1위"],
    ["멈춤 판정 70ms", "16.4시간", "8.8시간", "-46%", "1위"],
    ["멈춤 판정 200ms (실제 정밀 위치 결정에 가까움)", "17.9시간", "10.2시간", "-43%", "1위"],
    ["잡을 때 기다림 두 배 (0.5초)", "16.0시간", "8.6시간", "-47%", "1위"],
], y, [3.0, 1.0, 1.0, 1.0, 0.9], font_pt=9))
y = notes(slide, [
    "해석 :",
    "- 모든 조건에서 고른 공정 1위, '한 번 찍고 3개 + 빠른 동작' 2위 (-43 ~ -53%). 중간 순위는 바뀜: 비전이 두 배 느리면 "
    "'찍는 횟수 줄이기'가 '빠른 동작'보다 큰 지렛대라 실물 비전 시간을 먼저 재야 함",
    "- 멈춤 판정이 200ms로 길면 고른 공정도 10.2시간이 됨. 실물의 정지 판정 시간이 두 번째로 재야 할 값",
], y)
slide, y = page("어디까지 믿을 수 있나 ③: 남은 5.34초는 어디에 쓰이나", [
    "로터 한 개당 시간 나누기 (고른 공정, 6단 팔레트 평균) :",
    "- 이동 약 81%(관절 50%, 직선 31%), 놓고 잡을 때 기다림 16%, 촬영과 비전 7%, 멈춤 판정 1%",
    "- 더 줄일 곳 (모델 계산만): 상자 위 빈 공간의 동작 접점만 멈추지 않고 이어 가기 -3.4%, 첫 로터만 정밀하게 맞추고 나머지는 이동 중 계산 "
    "-4.2%, 둘 다 -7.6% (7.55시간). 핀 넣기, 잡기, 놓기 앞은 지금처럼 멈춤",
    "- 위 단에서 놓을 때 내려갔다 올라오기까지 빼면 -15%지만, 착지 높이(최대 약 0.5m)와 충돌을 확인 못 해 제안하지 않음",
    "왜 속도를 더 올리지 않나 (고려한 것) :",
    "- 들고 옮길 때 관절 속도는 이미 한계의 90%. 짧은 동작은 명령마다 최소 0.3초에 걸려 속도를 올려도 줄지 않음",
    "- 실물에서는 반경 틈 약 2.2mm 안의 핀 넣기 정밀도, 오일 묻은 로터의 미끄러짐, 445mm 툴의 진동이 먼저 한계가 될 수 있음",
])
fill(slide, ["remaining.png"], y, ["왼쪽: 로터 한 개당 시간 나누기. 오른쪽: 개선안별 한 팔레트 시간 (시간 모델, 실제 로봇 확인 안 함)"], 3.8)

# 13: plan vs. result
slide, y = page("계획 대비 진행 (12/08 주)")
below(table(slide, [
    ["계획 (12/08 주)", "결과"],
    ["GraspGen: 시뮬에서 GraspGenX 파지 후보로 부품을 집어 바구니에 담기", f"{DRAFT} 진행하지 않음. 퓨처렉스 로터 셀을 먼저 함"],
    ["비전: 육각 구멍 방향 안정화, 트레이 전체가 화면에 들어오게 정리",
     f"{DRAFT} Lite6 트레이는 진행하지 않음. 육각 구멍 찾기는 로터 셀의 깊이 기반 비전으로 옮겨 감 (③쪽)"],
    ["Qwen 비전: 자동차 공장 부품 인식, AutoRAG에 부품 정보 쌓기",
     f"{DRAFT} 자동차 부품 인식은 안 함. 약통으로 AutoRAG + Qwen 계획을 평가: 세 번 재서 58 / 60 (문서 전체를 넣으면 54 / 60), "
     "잘못 옮기려 한 계획 8건은 모두 코드 검증에서 걸림"],
    ["(추가) 퓨처렉스 로터 빈 피킹 셀 시뮬레이션", "셀 구성, 깊이 기반 비전, 피킹(깨끗한 깊이 30 / 30, 잡음 70 / 70), 벽 간섭 지도, 예외 6장면 영상"],
    ["(추가) 툴 교체와 빈 상자 옮겨 쌓기", "제품 조사와 거치대 자리 비교, 쌓기 시뮬 7단, 9단, 10단 완료. 툴 교체 장면은 12/11에 만들어 피킹과 합침"],
    ["(추가, 12/11) 피킹 + 툴 교체 + 쌓기 통합, 작업 시간이 가장 짧은 공정 찾기",
     "통합 완료(E1 47 / 47). 한 번 찍고 6개 + 빠른 동작이 가장 빠름: 시뮬 로터 한 개당 -51%, 통합 실행 -33%, 한 팔레트 15.7 -> 8.2시간(모델)"],
    ["(추가, 12/11 오후) 상자 3단, 6단, 9단 비교",
     "세 경우 모두 끝까지 비움 (시도한 집기 427번 모두 성공). 9단에서 찾은 문제 세 가지를 고치고 시간 모델을 다시 계산 (⑰ ~ ⑳쪽)"],
], y, [3.3, 3.6]))

# 14: what is left
slide, y = page("이번 주 남은 계획과 확인이 필요한 것", [
    "- 목표였던 '피킹 -> 툴 교체 -> 빈 상자 쌓기 -> 툴 교체가 한 프로그램에서 이어지는 영상'은 12/11에 만듦 (E1, E4 영상)",
])
y = below(table(slide, [
    ["분야", "할 일"],
    ["고른 공정 확인", "한 번 찍고 6개 + 빠른 동작을 잡음 넣은 깊이와 낮은 마찰(0.1)에서 다시 시험. 한 번 찍은 뒤 이웃 로터가 움직이는지도 잼"],
    ["비전 계산", "꽉 찬 상자에서 스캔마다 1.70초. 후보 51개를 다 맞추지 않고 이번에 집을 몇 개만 정밀하게 맞추면 줄일 수 있음 (아직 안 함)"],
    ["확인 실행", "그리퍼 제어를 고친 뒤 E1, E2, E4의 집기 334회는 모두 성공. 혼자 남은 모서리 로터를 다시 집는 확인(1층 51개를 반대편 모서리부터)은 아직"],
    ["피킹 순서", "모서리와 벽 옆 로터를 어떤 순서로 집을지, 한 번 찍고 여러 개를 집을 때 어느 로터들을 묶을지 정하기. 지금은 높은 것부터 집음"],
], y, [1.3, 5.6]))
ask = [
    "확인이 필요한 것 :",
    "- 실물 상자의 정확한 치수: 높이(약 90mm), 안쪽 깊이, 입구 안쪽 턱과 포개지는 턱이 있는지. 시뮬의 상자는 105mm 모델이라 층수와 단 수 계산이 달라짐",
    "- 손목 카메라 기종(Zivid 2+ MR60으로 가정)과 브라켓 변환판, 한 번 찍는 시간(0.5초로 가정)",
    "- 들어오는 팔레트가 실제로 몇 단인지, 빈 상자 팔레트와 로터를 놓는 곳의 위치. 놓는 곳은 로터 한 개당 시간을 최대 15% 바꿈",
    "- 툴체인저를 잠그고 푸는 시간(0.5초로 가정)",
    "- 상자 그리퍼가 어느 벽을 어느 핑거(훅, 패널)로 무는지. 지금은 얇은 패널이 벽 바깥, 훅이 상자 안이라고 가정",
    "- 그리퍼 스트로크와 파지력을 카탈로그 값(9mm, 약 109N)으로 바꿀지. 빠른 동작에서 로터를 놓치지 않는지와 함께 봐야 함",
]
notes(slide, ask, y)

# 15, 16: code pictures
slide, y = page("코드 사진: 구멍 후보 찾기, 상자를 무는 자세")
y = fill(slide, ["code_pits.png"], y, ["칸마다 가장 높은 점으로 높이 지도를 만들고, 닫힘 연산과의 차이로 꺼진 곳을 찾아 덩어리마다 가장 큰 내접원을 구함"], 3.2)
fill(slide, ["code_hold.png"], y + 0.1, ["팔레트 가운데에서 먼 쪽의 짧은 벽을 고르고, 벽 두께의 가운데에 열린 핑거의 가운데가 오게 툴을 둠"], 1.6)

slide, y = page("코드 사진 ②: 상자 하나를 옮기는 순서, 붙였다 떼는 고정 관절")
y = fill(slide, ["code_stack.png"], y, ["더미 위 높이로 가서 수직으로 내려가 붙이고, 다시 올라가 빈 팔레트 위에서 수직으로 내려가 뗌. 막힌 동작은 세어 둠"], 3.2)
fill(slide, ["code_attach.png"], y + 0.1, ["붙이는 순간의 상자 자세를 손목 기준으로 그대로 고정. 팔의 관절 사슬에는 넣지 않는 바깥 구속"], 3.4)

slide, y = page("코드 사진 ③: 한 단씩 비우는 공정, 여러 개 고르기")
y = fill(slide, ["code_process.png"], y, ["change(): 더미가 높으면 거치대 위 경유점을 거쳐(12/11 오후), 슬롯 위에서 곧게 내려가 걸고 풀거나 잠금. process(): 위 단부터 집기 -> 교체 -> 빈 상자 옮기기 -> 교체"], 3.6)
fill(slide, ["code_batch.png"], y + 0.1, ["순서대로 보며 벽에 걸리지 않고 앞서 고른 것과 60mm 넘게 떨어진 로터를 batch개까지 고름. 하나도 없으면 다음 상자로"], 2.6)

# team flow chart legend
for suffix in (";71;p11", ";72;p11", ";73;p11"):
    sp = shape(s8, suffix)._element
    sp.getparent().remove(sp)
for suffix, text in ((";76;p11", "완료  피킹 셀, 비전, 피킹 시험, 예외 6장면, 툴 교체 조사, 빈 상자 쌓기, 통합과 작업 시간 실험, 3, 6, 9단 비교"),
                     (";77;p11", "진행예정  고른 공정의 잡음, 낮은 마찰 시험, 비전 계산 줄이기, 피킹 순서, 모서리 확인 실행")):
    label = shape(s8, suffix)
    set_text(label, text)
    label.width = Inches(6.2)
    for run in label.text_frame.paragraphs[0].runs:
        run.font.size = Pt(12)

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
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(OUT.parent), str(OUT)], check=True,
               stdout=subprocess.DEVNULL)
print("saved", OUT, OUT.with_suffix(".pdf"), len(prs.slides), "slides")
