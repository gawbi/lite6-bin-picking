"""최종발표자료(5분, 7장): 퓨처렉스 현장실습 최종 발표.

실행: ~/lite6_project/.venv_docs/bin/python ~/lite6_project/final_submission/scripts/make_final_deck.py
PDF:  soffice --headless --convert-to pdf --outdir ~/lite6_project/final_submission ~/lite6_project/final_submission/최종발표자료_김광빈.pptx
숫자 출처: 주간 연구노트 5권(~/lite6_project/research_note/*_KGB). PENDING만 지금 다시 계산 중인 값이다.
"""
from pathlib import Path

from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

# 3·6·9단 재실행과 시간 모델 보정(~/factroy/tools/levels.py -> logs/levels_model.csv)이 끝나면 채운다. "TBD"가 든 글은 빨갛게 찍힌다.
PENDING = {  # ~/factroy/logs/lv{3,6,9}_*, tools/levels.py 출력(놓는 높이를 고친 모델, 12-11 오후)
    "per_rotor": "-48%",       # 로터 한 개당 시간, 지금 공정 대비 (모델. 3, 6, 9단 모두 -48%)
    "pallet_now": "15.7시간",  # 6단 팔레트 하나, 지금 공정 (고치기 전 14.8시간)
    "pallet_chosen": "8.2시간",  # 같은 팔레트, 고른 공정 (고치기 전 7.4시간)
    "sim_all": "427 / 427",    # 시뮬 3, 6, 9단에서 시도한 집기 / 성공 (71 + 142 + 214. 못 집은 5개는 벽에 붙어 건너뛴 로터)
    "levels_png": Path.home() / "factroy/previews/20_levels.png",
}

HERE = Path(__file__).resolve().parent.parent
IMG = Path.home() / "lite6_project/docs/research_note_images"
OUT = HERE / "최종발표자료_김광빈.pptx"
FONT = "Malgun Gothic"
DARK, INK, MUTED, PALE, TINT, WHITE, YELLOW, RED = (RGBColor.from_string(c) for c in (  # 글씨는 모두 검정
    "1E252D", "000000", "000000", "C9D0D6", "F2F3F5", "FFFFFF", "F2B800", "C00000"))


def style(run, size, bold, color):
    run.font.size, run.font.bold, run.font.name = Pt(size), bold, FONT
    run.font.color.rgb = RED if "TBD" in run.text or "직접 작성" in run.text else color
    rpr = run._r.get_or_add_rPr()
    ea = etree.SubElement(rpr, qn("a:ea"))  # 한글은 ea 글꼴로 그려진다
    ea.set("typeface", FONT)
    rpr.find(qn("a:latin")).addnext(ea)


def text(slide, x, y, w, h, paragraphs, size=16, color=INK, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, space=4, bullet=None):
    """paragraphs: 글 하나, 또는 문단 목록. 문단은 글이거나 (글, {size, bold, color}) 조각 목록."""
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = shape.text_frame
    frame.word_wrap = True
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
    frame.vertical_anchor = anchor
    for k, para in enumerate([paragraphs] if isinstance(paragraphs, str) else paragraphs):
        p = frame.paragraphs[0] if k == 0 else frame.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space)
        for chunk, opts in [(para, {})] if isinstance(para, str) else para:
            run = p.add_run()
            run.text = chunk
            style(run, opts.get("size", size), opts.get("bold", bold), opts.get("color", color))
        if bullet:
            ppr = p._p.get_or_add_pPr()
            ppr.set("marL", str(Inches(0.24)))
            ppr.set("indent", str(-Inches(0.24)))
            clr = etree.SubElement(etree.SubElement(ppr, qn("a:buClr")), qn("a:srgbClr"))
            clr.set("val", str(bullet))
            etree.SubElement(ppr, qn("a:buChar")).set("char", "•")
    return shape


def box(slide, x, y, w, h, fill, radius=0.06, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    out = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        out.adjustments[0] = radius
    out.fill.solid()
    out.fill.fore_color.rgb = fill
    out.line.fill.background()
    out.shadow.inherit = False
    return out


def dot(slide, x, y, d, label, fill=YELLOW, color=DARK, size=16):
    out = box(slide, x, y, d, d, fill, shape=MSO_SHAPE.OVAL)
    frame = out.text_frame
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    run = frame.paragraphs[0].add_run()
    run.text = label
    style(run, size, True, color)


def picture(slide, path, x, y, w, h, crop=True, radius=4000):
    """crop=True면 칸을 꽉 채우게 가운데를 잘라 쓰고, False면 비율대로 칸 안에 넣는다(그래프)."""
    iw, ih = Image.open(path).size
    if not crop:  # 칸 안에 가운데 맞춤
        scale = min(w / iw, h / ih)
        x, y, w, h = x + (w - iw * scale) / 2, y + (h - ih * scale) / 2, iw * scale, ih * scale
    pic = slide.shapes.add_picture(str(path), Inches(x), Inches(y), Inches(w), Inches(h))
    excess = (iw / ih) / (w / h)
    if crop and excess > 1:
        pic.crop_left = pic.crop_right = (1 - 1 / excess) / 2
    elif crop and excess < 1:
        pic.crop_top = pic.crop_bottom = (1 - excess) / 2
    if radius:
        pic.auto_shape_type = MSO_SHAPE.ROUNDED_RECTANGLE
        geom = pic._element.spPr.find(qn("a:prstGeom"))
        av = geom.find(qn("a:avLst"))
        if av is None:
            av = etree.SubElement(geom, qn("a:avLst"))
        gd = etree.SubElement(av, qn("a:gd"))
        gd.set("name", "adj")
        gd.set("fmla", f"val {radius}")
    return pic


def alpha(shape, opacity):
    """도형 채우기의 불투명도(0~1). 로봇 배경 위에 글을 올릴 흰 판에 쓴다."""
    etree.SubElement(shape._element.spPr.find(qn("a:solidFill"))[0], qn("a:alpha")).set("val", str(round(opacity * 100000)))
    return shape


def page(prs, title, number, bg=None, veil=0.0, cut_bottom=0.0):
    """bg: 슬라이드 전체에 까는 그림, veil: 그 위를 덮는 흰 막의 불투명도, cut_bottom: 그림 아래 자막 띠를 잘라 낼 비율."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = WHITE
    if bg:
        iw, ih = Image.open(bg).size
        wide = iw / (ih * (1 - cut_bottom))
        assert wide >= 16 / 9 - 0.01, bg  # 슬라이드보다 가로로 긴 그림만 오른쪽을 잘라 맞춘다
        pic = slide.shapes.add_picture(str(bg), 0, 0, prs.slide_width, prs.slide_height)
        pic.crop_bottom, pic.crop_right = cut_bottom, max(0.0, 1 - (16 / 9) / wide)
        if veil:
            alpha(box(slide, 0, 0, 13.333, 7.5, WHITE, shape=MSO_SHAPE.RECTANGLE), veil)
    if title:
        text(slide, 0.6, 0.42, 12.1, 0.75, title, size=34, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    if number:
        text(slide, 12.13, 7.02, 0.6, 0.3, str(number), size=11, color=MUTED, align=PP_ALIGN.RIGHT)
    return slide


def stat(slide, x, y, w, h, big, label, fill=TINT, big_color=INK, label_color=MUTED, big_size=34):
    box(slide, x, y, w, h, fill)
    text(slide, x + 0.25, y + 0.16, w - 0.5, h * 0.52, big, size=big_size, bold=True, color=big_color, anchor=MSO_ANCHOR.MIDDLE)
    text(slide, x + 0.25, y + 0.16 + h * 0.52, w - 0.5, h * 0.48 - 0.26, label, size=14, color=label_color)


def build():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    p = PENDING

    # 1. 표지: 로봇 배경 위 흰 판
    s = page(prs, None, None, bg=IMG / "w5/stack9.png", cut_bottom=0.075)  # 아래 자막 띠를 잘라 낸다
    alpha(box(s, 0.55, 1.35, 5.75, 4.75, WHITE, radius=0.04), 0.9)
    box(s, 0.95, 1.8, 0.9, 0.08, YELLOW, shape=MSO_SHAPE.RECTANGLE)
    text(s, 0.95, 2.0, 5.0, 0.4, "퓨처렉스(주) 현장실습", size=18, bold=True)
    text(s, 0.95, 2.45, 5.0, 0.9, "최종 발표", size=44, bold=True)
    text(s, 0.95, 3.45, 5.0, 1.1, ["로봇 빈 피킹을 Isaac Sim과 실물로", "5주 동안 한 일"], size=20)
    text(s, 0.95, 4.85, 5.0, 0.45, "김광빈", size=22, bold=True)
    text(s, 0.95, 5.35, 5.0, 0.4, "2026.12.11", size=16)
    alpha(box(s, 7.5, 6.78, 5.3, 0.4, WHITE, radius=0.2), 0.85)
    text(s, 7.5, 6.78, 5.3, 0.4, "Isaac Sim으로 만든 퓨처렉스 로터 셀 (9단에서 빈 상자 옮기기)", size=12,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    s.notes_slide.notes_text_frame.text = (
        "안녕하세요, 김광빈입니다. 5주 동안 퓨처렉스에서 한 일을 5분 동안 정리해 말씀드리겠습니다. "
        "자세한 내용은 주간 연구노트 다섯 권에 적었습니다.")

    # 2. 5주 한눈에
    s = page(prs, "5주 동안 한 일", 2)
    text(s, 0.6, 1.2, 12.1, 0.4, "주마다 연구노트로 보고: 261116 · 261123 · 261201 · 261207 · 261208", size=16, color=MUTED)
    weeks = [("~11/16", "환경·이식", ["Isaac Sim 6.2 설치", "Lite6 관절·끝단 6D 제어", "MoveIt 2 연동"]),
             ("11/16~20", "조사·기초", ["6D pose 알고리즘 조사", "공장 방문, 티칭 펜던트", "ROS 2 입문 강의"]),
             ("11/24~30", "실물·공장 시뮬", ["실물 Lite6, RealSense 연결", "공장 장면 + 음성 명령", "화재 시 Spot 출동"]),
             ("12/01~07", "측정·집기·라인", ["부품 위치 측정 0.3~0.7\u00a0mm", "잰 장면으로 집기 5 / 5", "FANUC 3대 공장 라인"]),
             ("12/08~11", "퓨처렉스 로터 셀", ["FANUC M-20iD/25 셀 구성", "깊이 비전으로 로터 집기", "툴 교체, 빈 상자 쌓기, 공정 시간"])]
    line = s.shapes.add_connector(1, Inches(1.81), Inches(2.85), Inches(11.49), Inches(2.85))
    line.line.color.rgb, line.line.width = PALE, Pt(2)
    for k, (when, head, lines) in enumerate(weeks):
        cx = 1.81 + k * 2.42
        last = k == len(weeks) - 1
        text(s, cx - 1.1, 1.95, 2.2, 0.4, when, size=16, bold=True, color=INK, align=PP_ALIGN.CENTER)
        dot(s, cx - 0.3, 2.55, 0.6, str(k + 1), fill=YELLOW if last else DARK, color=DARK if last else WHITE)
        box(s, cx - 1.13, 3.4, 2.26, 3.3, YELLOW if last else TINT)
        text(s, cx - 0.98, 3.6, 1.96, 0.5, head, size=16, bold=True)
        text(s, cx - 0.98, 4.2, 1.96, 2.4, lines, size=14, color=INK if last else MUTED, space=8)
    s.notes_slide.notes_text_frame.text = (
        "처음 두 주는 Isaac Sim 6.2 환경을 만들고 Lite6 시뮬레이션을 MoveIt 2와 연결했습니다. 공장에서 FANUC 티칭 펜던트를 "
        "다뤄 보고 ROS 2 강의를 들었습니다. 3, 4주차에는 실물 Lite6와 RealSense를 연결해 부품 위치를 쟀고, 공장 로봇 "
        "시뮬레이션을 만들었습니다. 마지막 주에는 퓨처렉스 로터 빈 피킹 셀을 시뮬레이션으로 만들었습니다.")

    # 3. Lite6
    s = page(prs, "Lite6 시뮬레이션과 실물 연결", 3)
    picture(s, IMG / "w4/real_vs_sim.png", 0.6, 1.4, 12.13, 2.276, radius=2500)
    text(s, 0.6, 3.76, 12.1, 0.35, "왼쪽부터 실측 사진, 같은 시점의 Isaac Sim 렌더링, 둘을 겹친 모습 (12/01)", size=12, color=MUTED)
    stats = [("1\u00a0mm 이내", "목표 자세 도착 (Isaac Sim + MoveIt 2)"),
             ("0.3~0.7\u00a0mm", "같은 장면을 다시 찍은 부품 위치 차이"),
             ("5 / 5", "잰 장면을 시뮬에 옮겨 새 손끝으로 집기"),
             ("2.7\u00a0mm", "믿을 수 있는 위치 오차 한계 (시뮬)")]
    for k, (big, label) in enumerate(stats):
        stat(s, 0.6 + k * 3.09, 4.3, 2.85, 1.75, big, label, big_size=26)
    text(s, 0.6, 6.3, 12.1, 0.5, [[("남은 일  ", {"bold": True, "color": INK}),
                                    ("그리퍼 끝단 케이블 단선 의심 → 수리 → hand-eye → 실물 집기 (보드 터치 도구는 작성)", {})]],
         size=14, color=MUTED)
    s.notes_slide.notes_text_frame.text = (
        "실측 장면과 시뮬레이션을 같은 시점으로 맞춘 그림입니다. 목표 자세를 넣으면 1 mm 안으로 도착했고, 같은 장면을 다시 "
        "찍으면 부품 위치가 0.3~0.7 mm 안으로 같게 나왔습니다. 잰 장면을 시뮬레이션에 옮겨 새 손끝으로 5개를 모두 집었고, "
        "위치 오차를 일부러 넣어 보니 2.7 mm까지 믿을 수 있었습니다. 실물 집기는 그리퍼 케이블 문제로 수리 뒤의 일로 남겼습니다.")

    # 4. 공장 시뮬 · 로봇팔 계획기
    s = page(prs, "공장 로봇 시뮬레이션과 로봇팔 계획기", 4)
    cols = [(IMG / "w3/rokid_fire.png", "Isaac Sim 공장 장면 (11/28~29)",
             ["AMR, 스테이션 3곳, 팔 2대", "음성 명령 → MCP 서버 → ROS 2", "로봇에 불이 나면 Spot 출동"]),
            (IMG / "w4/fanuc_line.png", "FANUC 3대 공장 라인 (12/01~03)",
             ["CNC 가공, 용접, 빈피킹, 출하", "점구름 자세 추정(ICP)", "토치 카메라로 용접선 측정"])]
    for k, (path, head, lines) in enumerate(cols):
        x = 0.6 + k * 4.14
        picture(s, path, x, 1.4, 3.85, 3.85 * 9 / 16)  # 그림과 같은 16:9라 잘리는 곳이 없다
        text(s, x, 3.77, 3.85, 0.4, head, size=16, bold=True)
        text(s, x, 4.27, 3.85, 1.6, lines, size=14, color=MUTED, bullet=YELLOW, space=6)
    box(s, 8.88, 1.4, 3.85, 3.85 * 9 / 16, TINT)
    text(s, 9.13, 1.5, 3.35, 1.2, "음성 → 검색 → 계획 → 검증 → 실행", size=24, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 9.13, 2.7, 3.35, 0.8, "설계한 흐름. 계획은 Qwen이 JSON으로 내고 코드가 검증한 뒤 로봇이 실행", size=14)
    text(s, 8.88, 3.77, 3.85, 0.4, "Qwen 로봇팔 계획기 공부", size=16, bold=True)
    text(s, 8.88, 4.27, 3.85, 1.6, ["퓨처렉스 연구 준비 (11/27~12/07)", "로봇 설정, 동작 명세, AutoRAG 검색 색인"],
         size=14, color=MUTED, bullet=YELLOW, space=6)
    s.notes_slide.notes_text_frame.text = (
        "Isaac Sim으로 공장 장면을 만들고, 음성 명령이 MCP 서버와 ROS 2를 거쳐 로봇을 움직이게 했습니다. 로봇에 불이 나면 "
        "Spot이 출동해 끄는 상황도 넣었습니다. FANUC 로봇 3대로 CNC 가공, 용접, 빈피킹, 출하까지 도는 라인도 만들었습니다. "
        "나중에 퓨처렉스 연구에 쓰려고 말 한마디로 규칙을 바꾸는 Qwen 기반 로봇팔 계획기도 공부해 동작 명세와 AutoRAG 검색 "
        "색인까지 만들었습니다.")

    # 5. 로터 셀 1
    s = page(prs, "퓨처렉스 로터 셀 1: 셀 구성과 비전", 5)
    picture(s, IMG / "w5/picking.png", 0.6, 1.4, 7.4, 4.16)
    text(s, 0.6, 5.62, 7.4, 0.35, "손목 카메라로 찾은 로터(왼쪽 위 초록 원)를 집는 장면 (12/08)", size=12, color=MUTED)
    for k, (big, label) in enumerate([("30 / 30", "깨끗한 깊이 영상에서 집기 성공"),
                                      ("70 / 70", "잡음을 넣은 깊이 영상에서 집기 성공"),
                                      ("0.05 / 0.22\u00a0mm", "자세 추정 오차 평균 (깨끗한 / 잡음)")]):
        stat(s, 8.3, 1.4 + k * 1.44, 4.43, 1.28, big, label, big_size=30)
    items = [("셀  ", "FANUC M-20iD/25 + 로터 그리퍼 + 손목 3D 카메라"),
             ("비전  ", "학습 없이 깊이 영상에서 육각 구멍 → 평면 → CAD 겹치기"),
             ("예외  ", "상자 벽 간섭 지도, 모서리·세워진 로터 등 6가지 영상")]
    for k, (head, body) in enumerate(items):
        text(s, 0.6 + k * 4.12, 6.05, 3.89, 0.9, [[(head, {"bold": True, "color": INK}), (body, {})]], size=14, color=MUTED)
    s.notes_slide.notes_text_frame.text = (
        "마지막 주의 중심 과제입니다. FANUC M-20iD/25에 로터 그리퍼와 손목 3D 카메라를 달고, 학습 모델 없이 깊이 영상에서 "
        "육각 구멍을 찾아 로터를 집습니다. 깨끗한 깊이 30번, 잡음을 넣은 깊이 70번을 모두 집었고 추정 오차는 평균 0.05 mm, "
        "0.22 mm였습니다. 상자 벽 때문에 집기 어려운 자리는 층별 지도로, 예외 6가지는 영상으로 남겼습니다.")

    # 6. 로터 셀 2
    s = page(prs, "퓨처렉스 로터 셀 2: 공정 통합과 작업 시간", 6)
    steps = [("찍기", ""), ("로터 집기", "한 번 찍고 최대 6개"), ("툴 교체", "상자 그리퍼로"), ("빈 상자 옮기기", "빈 상자 팔레트로"),
             ("툴 교체", "로터 그리퍼로")]
    for k, (head, sub) in enumerate(steps):
        x = 0.6 + k * 2.47
        dot(s, x, 1.42, 0.5, str(k + 1), size=14)
        text(s, x + 0.62, 1.38, 1.8, 0.62, [[(head, {"bold": True, "color": INK})]] + ([[(sub, {"size": 12})]] if sub else []),
             size=14, color=MUTED, space=0)
    for k, (big, label) in enumerate([(p["per_rotor"], ["로터 한 개당 시간", "(지금 공정 대비, 모델)"]),
                                      (f"{p['pallet_now'].removesuffix('시간')} → {p['pallet_chosen']}", "6단 팔레트 하나를 비우는 시간 (모델)"),
                                      (p["sim_all"], ["3 · 6 · 9단 시뮬: 시도한 집기 모두 성공", "(벽에 붙은 5개는 건너뜀)"])]):
        stat(s, 0.6 + k * 4.12, 2.25, 3.89, 1.55, big, label, big_size=28)  # 설명 두 줄이 카드 안에 들어가는 높이
    if Path(p["levels_png"]).exists():
        picture(s, p["levels_png"], 0.6, 3.95, 12.13, 2.95, crop=False, radius=0)
    else:
        box(s, 0.6, 3.95, 12.13, 2.95, TINT)
        text(s, 0.9, 3.95, 11.5, 2.95, f"그림 자리 TBD: {p['levels_png']} (3·6·9단 비교, 만드는 중)", size=14,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    s.notes_slide.notes_text_frame.text = (
        "피킹, 툴 교체, 빈 상자 쌓기를 한 프로그램으로 합쳤습니다. 한 번 찍고 로터를 6개까지 집으며 곧게 오르내리는 동작을 "
        f"빠르게 한 공정이 가장 빨랐습니다. 로터 한 개당 시간은 {p['per_rotor']}, 6단 팔레트 하나는 {p['pallet_now']}에서 "
        f"{p['pallet_chosen']}(모델)입니다. 상자 3단, 6단, 9단으로 끝까지 돌려 보니 시도한 집기 427번이 모두 성공했고, "
        "못 집은 5개는 벽에 붙어 그리퍼가 들어갈 방향이 없어 건너뛴 로터입니다. 단 하나를 비우는 시간은 3분 남짓으로 거의 같아서 "
        "작업 시간은 단 수에 비례합니다. 9단에서는 처음에 더미가 두 번 무너졌는데, 시작 자세와 거치대로 가는 길이 더미에 걸린 것이라 "
        "고쳤습니다.")

    # 7. 정리
    s = page(prs, "정리: 한 일과 남은 일", 7, bg=IMG / "w5/cell.png", veil=0.7)  # 제목 뒤 로봇 관절이 글씨를 흐리지 않을 만큼
    cols = [("성과", ["Isaac Sim 6.2에서 Lite6 · FANUC 로봇 시뮬레이션",
                    "실측 부품 위치 0.3~0.7 mm, 집기 허용 오차 2.7 mm",
                    "퓨처렉스 로터 셀: 비전 · 피킹 · 툴 교체 · 빈 상자 쌓기를 합치고 가장 빠른 공정 선정",
                    "주간 연구노트 5권"]),
            ("하다가 알게 된 것", ["충돌 시험에서 팔끼리 60\u00a0mm 겹침 → USD에 자기충돌 설정이 빠짐 → 직접 저장",
                              "측정이 5.6\u00a0mm 흔들림 → 겹쳐 보니 부품이 실제로 움직임 → 연속 3장으로 다시 잼",
                              "9단에서 더미가 무너짐 → 시작 자세와 거치대 경로가 원인 → 고쳐서 3 · 6 · 9단 완주"]),
            ("남은 일 (인계)", ["실물 Lite6 집기: 그리퍼 케이블 수리 → hand-eye → 집기",
                            "로터 셀 실물 조건 반영: 카메라 기종, 상자 치수, 그리퍼 사양",
                            "시뮬 가정 확인: 금속 반사 · 오일 · 낮은 마찰, 상자 고정"])]
    for k, (head, lines) in enumerate(cols):
        x = 0.6 + k * 4.14
        alpha(box(s, x, 1.5, 3.85, 4.1, WHITE), 0.9)
        box(s, x + 0.3, 1.72, 0.6, 0.07, YELLOW, shape=MSO_SHAPE.RECTANGLE)
        text(s, x + 0.3, 1.85, 3.25, 0.5, head, size=20, bold=True)
        text(s, x + 0.3, 2.5, 3.3, 3.0, lines, size=16, bullet=YELLOW, space=12)
    text(s, 0.6, 6.15, 6.0, 0.5, "감사합니다", size=20, bold=True)
    s.notes_slide.notes_text_frame.text = (
        "정리하면, Isaac Sim 6.2에서 로봇 시뮬레이션 환경을 만들고 실물 측정과 연결했으며, 마지막 주에는 퓨처렉스 로터 셀의 "
        "피킹 공정을 시뮬레이션으로 확인했습니다. 하면서 알게 된 것을 세 가지 꼽으면, Lite6 충돌 시험에서 팔끼리 60 mm 겹쳤는데 "
        "변환한 USD에 자기충돌 설정이 빠져 있어서 직접 저장하게 고쳤습니다. 부품 위치가 5.6 mm 흔들린다고 봤는데 겹쳐 보니 그 사이 "
        "부품이 실제로 움직인 것이어서, 연속 3장으로 다시 재 0.3~0.7 mm를 얻었습니다. 9단 팔레트에서 더미가 무너진 것은 시작 자세와 "
        "거치대로 가는 경로가 더미에 걸린 탓이어서, 자세를 높이고 경유 자세를 넣었습니다. 남은 일은 인수인계 확인서에 적었습니다. 감사합니다.")

    prs.save(OUT)
    return OUT


if __name__ == "__main__":
    print(build())
