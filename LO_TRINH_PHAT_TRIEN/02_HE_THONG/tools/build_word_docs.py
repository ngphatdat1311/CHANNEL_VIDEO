#!/usr/bin/env python3
"""
Trình xuất & kiểm định toàn bộ Tài liệu Word (.docx) Chuẩn V7.0 (01/12/2026) — ĐỦ 500/500 VIDEO MỖI KÊNH (5.000 VIDEO / 10 KÊNH).
- Không cần thư viện ngoài ngoài stdlib + lxml (kế thừa khung OOXML styles/fontTable/footer chuẩn Microsoft Word).
- Dùng khổ A4 Ngang (Landscape 16838x11906 twips, rộng bảng 15398 dxa) cho 10 file lộ trình 500 video & file tổng 5.000 video để đọc cực rõ, không vỡ dòng.
- Xuất & đồng bộ:
  1. ROOT/00_LO_TRINH_5000_VIDEO_10_KENH.docx (Tổng quan 10 kênh 5.000 video + Danh mục đủ 500 Video Dài Flagship 16:9 + Link kênh VI/EN).
  2. ROOT/00_QUY_CHUAN_TONG_THE.docx (gộp 5 file luật trong 02_HE_THONG/rules/).
  3. 10 file <MÃ>_TAI_LIEU_KENH_500_VIDEO.docx trong TAI_LIEU_WORD/ của từng kênh (đủ 500/500 tập: 5 Mùa × 100 tập).
  4. Bản sao tập trung tại 02_HE_THONG/roadmap/WORD_DOCX/ (11 file Word V7.0).
  5. Tự động kiểm định XML từng file: đủ ĐÚNG 500 dòng tập (#001 → #500) cho từng kênh, 5.000 tổng, 0 lỗi ZIP/XML.
"""

from collections import Counter
import io
import json
import re
import shutil
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape
from lxml import etree

SYS = Path(__file__).resolve().parents[1]  # 02_HE_THONG
ROOT = SYS.parent
V50 = SYS / "rules"
V6_DIR = SYS / "roadmap"
V6_WORD_HUB = V6_DIR / "WORD_DOCX"
TOKENS = json.loads((SYS / "config" / "design_tokens.json").read_text(encoding="utf-8"))

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
XML_NS = "http://www.w3.org/XML/1998/namespace"
W = f"{{{W_NS}}}"
R = f"{{{R_NS}}}"

ACTIVE_CHANNELS = ["KH", "LS", "SH", "LK", "TC", "TT", "SA", "TN", "QL", "MB"]
ORDERED_CHANNELS = [
    ("01", "KH"),
    ("02", "LS"),
    ("03", "SH"),
    ("04", "LK"),
    ("05", "TC"),
    ("06", "TT"),
    ("07", "SA"),
    ("08", "TN"),
    ("09", "QL"),
    ("10", "MB"),
]

# Page widths (twips)
PORTRAIT_TABLE_W = 9638
LANDSCAPE_TABLE_W = 15398  # A4 landscape 16838 - 2*720 margins


def find_template_docx() -> Path:
    t = SYS / "config" / "word_template.docx"
    if t.exists():
        return t
    raise FileNotFoundError("Missing 02_HE_THONG/config/word_template.docx (OOXML styles template).")


def clean_hex(hex_str: str, fallback: str = "1B365D") -> str:
    s = (hex_str or "").strip().lstrip("#").upper()
    return s if re.fullmatch(r"[0-9A-F]{6}", s) else fallback


def add_run(p, text: str, bold=False, italic=False, color=None, size_pt=None, font="Arial", code=False):
    if not text:
        return
    r = etree.SubElement(p, W + "r")
    rPr = etree.SubElement(r, W + "rPr")
    rFonts = etree.SubElement(rPr, W + "rFonts")
    fname = "Consolas" if code else font
    rFonts.set(W + "ascii", fname)
    rFonts.set(W + "hAnsi", fname)
    rFonts.set(W + "cs", fname)
    if bold:
        etree.SubElement(rPr, W + "b")
    if italic:
        etree.SubElement(rPr, W + "i")
    if color:
        c = etree.SubElement(rPr, W + "color")
        c.set(W + "val", clean_hex(color))
    if size_pt:
        sz = etree.SubElement(rPr, W + "sz")
        sz.set(W + "val", str(int(round(size_pt * 2))))
        szCs = etree.SubElement(rPr, W + "szCs")
        szCs.set(W + "val", str(int(round(size_pt * 2))))
    if code:
        shd = etree.SubElement(rPr, W + "shd")
        shd.set(W + "val", "clear")
        shd.set(W + "color", "auto")
        shd.set(W + "fill", "F1F5F9")
    t = etree.SubElement(r, W + "t")
    t.set(f"{{{XML_NS}}}space", "preserve")
    t.text = text


def add_formatted_runs(p, text: str, base_color="1F2937", base_size=9.5, base_bold=False, base_italic=False):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text or "")
    pattern = re.compile(r"(\*\*(?:(?!\*\*).)+\*\*|`[^`]+`|\*[^*\s][^*]*\*)")
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            add_run(p, text[pos:m.start()], bold=base_bold, italic=base_italic, color=base_color, size_pt=base_size)
        tok = m.group(0)
        if tok.startswith("**") and tok.endswith("**"):
            inner = tok[2:-2]
            if inner.startswith("`") and inner.endswith("`") and len(inner) > 2:
                add_run(p, inner[1:-1], bold=True, color="0F172A", size_pt=max(8.0, base_size - 0.5), code=True)
            else:
                add_run(p, inner, bold=True, italic=base_italic, color=base_color, size_pt=base_size)
        elif tok.startswith("`") and tok.endswith("`"):
            add_run(p, tok[1:-1], bold=base_bold, color="0F172A", size_pt=max(8.0, base_size - 0.6), code=True)
        elif tok.startswith("*") and tok.endswith("*"):
            add_run(p, tok[1:-1], bold=base_bold, italic=True, color=base_color, size_pt=base_size)
        pos = m.end()
    if pos < len(text):
        add_run(p, text[pos:], bold=base_bold, italic=base_italic, color=base_color, size_pt=base_size)


def set_p_spacing(p, before=0, after=80, line=255, keep_next=False, left_indent=0, border_left=None, fill=None, align=None, page_break=False):
    pPr = p.find(W + "pPr")
    if pPr is None:
        pPr = etree.SubElement(p, W + "pPr")
    if page_break:
        etree.SubElement(pPr, W + "pageBreakBefore")
    if keep_next:
        etree.SubElement(pPr, W + "keepNext")
    if align:
        jc = etree.SubElement(pPr, W + "jc")
        jc.set(W + "val", align)
    sp = etree.SubElement(pPr, W + "spacing")
    sp.set(W + "before", str(before))
    sp.set(W + "after", str(after))
    sp.set(W + "line", str(line))
    sp.set(W + "lineRule", "auto")
    if left_indent:
        ind = etree.SubElement(pPr, W + "ind")
        ind.set(W + "left", str(left_indent))
    if border_left:
        pBdr = etree.SubElement(pPr, W + "pBdr")
        lf = etree.SubElement(pBdr, W + "left")
        lf.set(W + "val", "single")
        lf.set(W + "sz", "18")
        lf.set(W + "space", "8")
        lf.set(W + "color", clean_hex(border_left))
    if fill:
        shd = etree.SubElement(pPr, W + "shd")
        shd.set(W + "val", "clear")
        shd.set(W + "color", "auto")
        shd.set(W + "fill", clean_hex(fill))


def add_heading(body, text: str, level: int, color: str, page_break: bool = False):
    p = etree.SubElement(body, W + "p")
    pPr = etree.SubElement(p, W + "pPr")
    pStyle = etree.SubElement(pPr, W + "pStyle")
    pStyle.set(W + "val", f"Heading{min(level, 3)}")
    if level == 1:
        set_p_spacing(p, before=240, after=90, line=260, keep_next=True, page_break=page_break)
        add_formatted_runs(p, text, base_color=color, base_size=14.0, base_bold=True)
    elif level == 2:
        set_p_spacing(p, before=190, after=70, line=250, keep_next=True, page_break=page_break)
        add_formatted_runs(p, text, base_color=color, base_size=12.0, base_bold=True)
    else:
        set_p_spacing(p, before=140, after=50, line=240, keep_next=True, page_break=page_break)
        add_formatted_runs(p, text, base_color="334155", base_size=10.5, base_bold=True)


def add_banner_header(body, title: str, subtitle: str, bg_hex: str, accent_hex: str, total_w: int, meta_line: str = ""):
    tbl = etree.SubElement(body, W + "tbl")
    tblPr = etree.SubElement(tbl, W + "tblPr")
    tblW = etree.SubElement(tblPr, W + "tblW")
    tblW.set(W + "w", str(total_w))
    tblW.set(W + "type", "dxa")
    tblBorders = etree.SubElement(tblPr, W + "tblBorders")
    for side in ("top", "left", "right"):
        b = etree.SubElement(tblBorders, W + side)
        b.set(W + "val", "none")
    bot = etree.SubElement(tblBorders, W + "bottom")
    bot.set(W + "val", "single")
    bot.set(W + "sz", "28")
    bot.set(W + "color", clean_hex(accent_hex))

    tr = etree.SubElement(tbl, W + "tr")
    tc = etree.SubElement(tr, W + "tc")
    tcPr = etree.SubElement(tc, W + "tcPr")
    tcW = etree.SubElement(tcPr, W + "tcW")
    tcW.set(W + "w", str(total_w))
    tcW.set(W + "type", "dxa")
    shd = etree.SubElement(tcPr, W + "shd")
    shd.set(W + "val", "clear")
    shd.set(W + "color", "auto")
    shd.set(W + "fill", clean_hex(bg_hex))
    tcMar = etree.SubElement(tcPr, W + "tcMar")
    for mside, val in (("top", "200"), ("bottom", "200"), ("left", "260"), ("right", "260")):
        el = etree.SubElement(tcMar, W + mside)
        el.set(W + "w", val)
        el.set(W + "type", "dxa")

    p1 = etree.SubElement(tc, W + "p")
    set_p_spacing(p1, before=0, after=60, line=260)
    add_run(p1, title, bold=True, color="FFFFFF", size_pt=17.5)

    p2 = etree.SubElement(tc, W + "p")
    set_p_spacing(p2, before=0, after=(50 if meta_line else 0), line=240)
    add_run(p2, subtitle, bold=True, color=clean_hex(accent_hex), size_pt=10.5)

    if meta_line:
        p3 = etree.SubElement(tc, W + "p")
        set_p_spacing(p3, before=0, after=0, line=230)
        add_run(p3, meta_line, bold=False, color="E2E8F0", size_pt=9.2)

    sp = etree.SubElement(body, W + "p")
    set_p_spacing(sp, before=0, after=60, line=220)


def add_styled_table(body, header_row, data_rows, header_bg: str, total_w: int, col_widths=None, row_fills=None, font_size=8.8):
    ncols = max(1, len(header_row))
    if col_widths is None:
        if ncols == 8:
            ratios = [0.09, 0.11, 0.13, 0.08, 0.07, 0.12, 0.22, 0.18]
        elif ncols == 7:
            ratios = [0.05, 0.10, 0.10, 0.14, 0.22, 0.18, 0.21]
        elif ncols == 6:
            ratios = [0.09, 0.16, 0.23, 0.23, 0.14, 0.15]
        elif ncols == 4:
            ratios = [0.12, 0.15, 0.18, 0.55]
        elif ncols == 3:
            ratios = [0.18, 0.22, 0.60]
        elif ncols == 2:
            ratios = [0.26, 0.74]
        else:
            ratios = [1.0 / ncols] * ncols
        col_widths = [int(total_w * r) for r in ratios]
        col_widths[-1] += total_w - sum(col_widths)

    tbl = etree.SubElement(body, W + "tbl")
    tblPr = etree.SubElement(tbl, W + "tblPr")
    tblW = etree.SubElement(tblPr, W + "tblW")
    tblW.set(W + "w", str(total_w))
    tblW.set(W + "type", "dxa")
    tblLayout = etree.SubElement(tblPr, W + "tblLayout")
    tblLayout.set(W + "type", "fixed")
    tblBorders = etree.SubElement(tblPr, W + "tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = etree.SubElement(tblBorders, W + side)
        b.set(W + "val", "single")
        b.set(W + "sz", "4")
        b.set(W + "space", "0")
        b.set(W + "color", "CBD5E1")

    tblGrid = etree.SubElement(tbl, W + "tblGrid")
    for w in col_widths:
        gc = etree.SubElement(tblGrid, W + "gridCol")
        gc.set(W + "w", str(w))

    def append_row(cells, is_header=False, fill_hex=None):
        tr = etree.SubElement(tbl, W + "tr")
        trPr = etree.SubElement(tr, W + "trPr")
        if is_header:
            etree.SubElement(trPr, W + "tblHeader")
        etree.SubElement(trPr, W + "cantSplit")
        padded = list(cells[:ncols]) + [""] * max(0, ncols - len(cells))
        for idx, val in enumerate(padded):
            tc = etree.SubElement(tr, W + "tc")
            tcPr = etree.SubElement(tc, W + "tcPr")
            tcW = etree.SubElement(tcPr, W + "tcW")
            tcW.set(W + "w", str(col_widths[idx]))
            tcW.set(W + "type", "dxa")
            if is_header:
                shd = etree.SubElement(tcPr, W + "shd")
                shd.set(W + "val", "clear")
                shd.set(W + "color", "auto")
                shd.set(W + "fill", clean_hex(header_bg))
            elif fill_hex:
                shd = etree.SubElement(tcPr, W + "shd")
                shd.set(W + "val", "clear")
                shd.set(W + "color", "auto")
                shd.set(W + "fill", clean_hex(fill_hex))
            tcMar = etree.SubElement(tcPr, W + "tcMar")
            for mside, mv in (("top", "55"), ("bottom", "55"), ("left", "80"), ("right", "80")):
                el = etree.SubElement(tcMar, W + mside)
                el.set(W + "w", mv)
                el.set(W + "type", "dxa")
            lines_in_cell = (val or "").split("\n")
            for li, line_txt in enumerate(lines_in_cell):
                p = etree.SubElement(tc, W + "p")
                set_p_spacing(p, before=0, after=(25 if li < len(lines_in_cell) - 1 else 0), line=215)
                if is_header:
                    add_run(p, re.sub(r"\*\*", "", line_txt), bold=True, color="FFFFFF", size_pt=font_size)
                else:
                    add_formatted_runs(p, line_txt, base_color="1E293B", base_size=font_size)

    append_row(header_row, is_header=True)
    for r_i, row in enumerate(data_rows):
        if row_fills and r_i < len(row_fills) and row_fills[r_i]:
            rf = row_fills[r_i]
        else:
            rf = "F8FAFC" if (r_i % 2 == 1) else None
        append_row(row, is_header=False, fill_hex=rf)

    sp = etree.SubElement(body, W + "p")
    set_p_spacing(sp, before=0, after=60, line=220)


def append_markdown_to_body(body, md_text: str, heading_color: str, accent_color: str, total_w: int):
    lines = md_text.splitlines()
    i = 0
    in_code = False
    code_buf = []

    while i < len(lines):
        raw = lines[i]
        stripped = raw.strip()

        if stripped.startswith("```"):
            if not in_code:
                in_code = True
                code_buf = []
            else:
                in_code = False
                for cl in code_buf:
                    p = etree.SubElement(body, W + "p")
                    set_p_spacing(p, before=0, after=20, line=220, left_indent=240, border_left="94A3B8", fill="F1F5F9")
                    add_run(p, cl if cl else " ", color="0F172A", size_pt=8.5, code=True)
                sp = etree.SubElement(body, W + "p")
                set_p_spacing(sp, before=0, after=50, line=220)
            i += 1
            continue
        if in_code:
            code_buf.append(raw)
            i += 1
            continue

        if not stripped or stripped == "---" or re.fullmatch(r"={4,}", stripped) or re.fullmatch(r"-{4,}", stripped):
            i += 1
            continue

        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:\-|]+\|\s*$", lines[i + 1]):
            header_cells = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            data_rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row_cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                data_rows.append(row_cells)
                i += 1
            fsize = 8.4 if len(header_cells) >= 7 else 9.0
            add_styled_table(body, header_cells, data_rows, heading_color, total_w=total_w, font_size=fsize)
            continue

        m_h = re.match(r"^(#{1,4})\s+(.+)$", stripped)
        if m_h:
            lvl = len(m_h.group(1))
            add_heading(body, m_h.group(2).strip(), lvl, heading_color)
            i += 1
            continue

        if stripped.startswith(">"):
            qtxt = stripped.lstrip(">").strip()
            p = etree.SubElement(body, W + "p")
            set_p_spacing(p, before=30, after=50, line=245, left_indent=240, border_left=accent_color, fill="F8FAFC")
            add_formatted_runs(p, qtxt, base_color="334155", base_size=9.5)
            i += 1
            continue

        m_bul = re.match(r"^(\s*)[-*]\s+(.+)$", raw)
        m_num = re.match(r"^(\s*)(\d+\.)\s+(.+)$", raw)
        if m_bul:
            indent_lvl = len(m_bul.group(1)) // 2
            p = etree.SubElement(body, W + "p")
            set_p_spacing(p, before=15, after=45, line=245, left_indent=300 + indent_lvl * 240)
            bullet = "• " if indent_lvl == 0 else "◦ "
            add_run(p, bullet, bold=True, color=heading_color, size_pt=9.6)
            add_formatted_runs(p, m_bul.group(2).strip(), base_color="1F2937", base_size=9.6)
            i += 1
            continue
        if m_num:
            indent_lvl = len(m_num.group(1)) // 2
            p = etree.SubElement(body, W + "p")
            set_p_spacing(p, before=15, after=45, line=245, left_indent=300 + indent_lvl * 240)
            add_run(p, m_num.group(2) + " ", bold=True, color=heading_color, size_pt=9.6)
            add_formatted_runs(p, m_num.group(3).strip(), base_color="1F2937", base_size=9.6)
            i += 1
            continue

        p = etree.SubElement(body, W + "p")
        set_p_spacing(p, before=15, after=65, line=250)
        add_formatted_runs(p, stripped, base_color="1F2937", base_size=9.8)
        i += 1


def configure_sect_pr(sect_pr, landscape: bool):
    if sect_pr is None:
        sect_pr = etree.Element(W + "sectPr")
    pg_sz = sect_pr.find(W + "pgSz")
    if pg_sz is None:
        pg_sz = etree.SubElement(sect_pr, W + "pgSz")
    pg_mar = sect_pr.find(W + "pgMar")
    if pg_mar is None:
        pg_mar = etree.SubElement(sect_pr, W + "pgMar")

    if landscape:
        pg_sz.set(W + "w", "16838")
        pg_sz.set(W + "h", "11906")
        pg_sz.set(W + "orient", "landscape")
        pg_mar.set(W + "top", "720")
        pg_mar.set(W + "bottom", "720")
        pg_mar.set(W + "left", "720")
        pg_mar.set(W + "right", "720")
    else:
        pg_sz.set(W + "w", "11906")
        pg_sz.set(W + "h", "16838")
        if W + "orient" in pg_sz.attrib:
            del pg_sz.attrib[W + "orient"]
        pg_mar.set(W + "top", "1134")
        pg_mar.set(W + "bottom", "1134")
        pg_mar.set(W + "left", "1134")
        pg_mar.set(W + "right", "1134")
    return sect_pr


def save_docx_from_builder(template_bytes: bytes, out_path: Path, title: str, subtitle: str, landscape: bool, build_body_fn):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(template_bytes), "r") as zin:
        orig_doc = etree.fromstring(zin.read("word/document.xml"))
        sect_pr = orig_doc.find(f".//{W}sectPr")
        sect_pr = configure_sect_pr(sect_pr, landscape=landscape)

        nsmap = orig_doc.nsmap
        new_doc = etree.Element(W + "document", nsmap=nsmap)
        body = etree.SubElement(new_doc, W + "body")

        build_body_fn(body)
        body.append(sect_pr)

        doc_bytes = etree.tostring(new_doc, xml_declaration=True, encoding="UTF-8", standalone=True)

        footer_bytes = None
        if "word/footer1.xml" in zin.namelist():
            f_str = zin.read("word/footer1.xml").decode("utf-8", errors="ignore")
            f_str = re.sub(
                r"Khoa Học Giải Mã[^<]*V4\.2",
                lambda _m: xml_escape(f"{title} · Chuẩn V7.0 (01/12/2026)"),
                f_str,
            )
            footer_bytes = f_str.encode("utf-8")

        with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                if item.filename == "word/document.xml":
                    zout.writestr(item, doc_bytes)
                elif item.filename == "word/footer1.xml" and footer_bytes is not None:
                    zout.writestr(item, footer_bytes)
                elif item.filename == "docProps/core.xml":
                    core_xml = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>{xml_escape(title)}</dc:title>
  <dc:creator>Hệ thống YouTube 10 Kênh V10.4 (Claude + Antigravity)</dc:creator>
  <dc:description>{xml_escape(subtitle)}</dc:description>
</cp:coreProperties>'''.encode("utf-8")
                    zout.writestr(item, core_xml)
                else:
                    zout.writestr(item, zin.read(item.filename))


def build_channel_500_docx(template_bytes: bytes, idx_str: str, code: str, ch_data: dict, info: dict, out_path: Path):
    pal = info["palette"]
    eps = ch_data["episodes"]
    strat = ch_data["strategy"]
    n_short = sum(1 for e in eps if e["format"] == "SHORT")
    n_long = sum(1 for e in eps if e["format"] == "LONG")
    n_done = sum(1 for e in eps if str(e.get("status", "")).startswith("DONE"))

    wave = "ĐANG TRIỂN KHAI ĐỒNG LOẠT · CHUẨN V10.4 HYBRID EXPLAINER PHI-AI (10/10 KÊNH ACTIVE)"

    title = f"{info['name_vi']} ({code}) — Tài Liệu Kênh & Lộ Trình 500 Video Chuẩn V10.4"
    subtitle = (
        f"EN: {info['name_en']} · 500 Video Độc Bản ({n_short} Shorts 9:16 + {n_long} Long Flagship 16:9 Soft CC) "
        f"· Đã hoàn thiện: {n_done}/500 · Cập nhật 15/12/2026"
    )
    track_txt = "YOUTUBE ONLY (YPP)" if info.get("monetization_track", "YPP") == "YPP" else "AFFILIATE (BUILD_AUDIENCE — CHƯA GẮN LINK)"
    meta_line = (
        f"Chính sách: {track_txt} · V10.4 Hybrid Explainer (~55–60% Quay thật HD không lặp + ~35–40% Mô hình Code 24fps phi-AI đồng bộ ánh sáng) "
        f"· Outro 0 Logo · Xuất ZIP-Only · 2 AI Độc Lập A→Z (Claude & Antigravity)"
    )

    def build_body(body):
        add_banner_header(body, title, subtitle, pal["bg"], pal["primary_accent"], LANDSCAPE_TABLE_W, meta_line=meta_line)

        # SECTION 1: DNA & Strategy
        add_heading(body, f"1. HỒ SƠ BẢN SẮC ĐỘC BẢN & CHIẾN LƯỢC TÂM LÝ KÊNH {code} (CHUẨN V10.4)", 1, pal["bg"])
        profile_rows = [
            ["Tên kênh VI / EN", f"**{info['name_vi']}** / *{info['name_en']}*"],
            ["Slogan VI / EN", f"`{info['slogan_vi']}`  |  `{info['slogan_en']}`"],
            ["Giai đoạn & Tiến độ", f"**{wave}** · Quy mô: **500 Video** (`{n_short} Shorts` + `{n_long} Long 16:9`) · Đã dựng: **`{n_done}/500`**"],
            ["Chân dung khán giả", strat["audience"]],
            ["Ranh giới DNA độc bản", strat["boundary"]],
            ["Phễu Shorts → Long (9:1)", strat["funnel"]],
            ["Thế Giới Hình Ảnh V10.4", strat["color_worlds"]],
            ["Bảng màu nhận diện & Font", f"Nền nhận diện `{pal['bg']}` · Nhấn chính `{pal['primary_accent']}` · Nhấn phụ `{pal['secondary_accent']}` · Font: `{info['fonts']['heading']}` / `{info['fonts']['body']}` *(Lưu ý V10.4: mô hình code phải đồng bộ ánh sáng video thật, nền giấy biên tập ấm sáng `#F6F3EC/#F4F6F8`, cấm nền tối neon AI)*"],
            ["Chất giọng VI / EN", f"**VI:** {info['voice_tone_dna']['vi']}  |  **EN:** {info['voice_tone_dna']['en']}"],
            ["Chiến lược SEO EN", info.get("seo_strategy_en", info["voice_tone_dna"]["en"])],
            ["Chuẩn sản xuất V10.4", "Hybrid Explainer (~55–60% clip/ảnh quay thật HD không lặp `≤ 2` lần/tư liệu + ~35–40% mô hình code 24fps sub-pixel phi-AI `shadowBlur=0`) · Tham chiếu 2–3 video đối thủ viral VN ở Đợt 1/5 · Giọng `gemini-3.1-flash-tts-preview` tự nhiên `1,00×` (`4,10–4,75 w/s` Short · `4,00–4,65 w/s` Long, cấm `atempo < 0,95`) · Phụ đề 1 dòng gọn (Soft CC Long) · Bản quyền 3 tầng · 5 Đợt cân bằng (`20%/đợt`) · Xuất **ZIP-Only** trong `SAN_PHAM/`."],
        ]
        add_styled_table(
            body,
            ["Hạng mục chiến lược", "Thông số chuẩn khóa V10.4"],
            profile_rows,
            pal["bg"],
            total_w=LANDSCAPE_TABLE_W,
            col_widths=[3000, 12398],
            font_size=8.8,
        )

        # SECTION 2: Distribution Summary
        add_heading(body, f"2. BẢNG PHÂN BỔ 500 VIDEO THEO TRỤ CỘT & ĐÒN BẨY TÂM LÝ ({code})", 1, pal["bg"])
        pillar_cnt = Counter(e["pillar"] for e in eps)
        psych_cnt = Counter(e["psych"] for e in eps)
        p_rows = []
        for pil, cnt in pillar_cnt.most_common():
            p_short = sum(1 for e in eps if e["pillar"] == pil and e["format"] == "SHORT")
            p_long = sum(1 for e in eps if e["pillar"] == pil and e["format"] == "LONG")
            p_rows.append([f"**{pil}**", str(cnt), f"{cnt*100/500:.1f}%", str(p_short), str(p_long)])
        p_rows.append(["**TỔNG CỘNG (100%)**", "**500**", "**100.0%**", f"**{n_short}**", f"**{n_long}**"])
        add_styled_table(
            body,
            ["Trụ cột nội dung (Pillar)", "Tổng số tập", "Tỷ trọng", "Shorts 9:16", "Long 16:9"],
            p_rows,
            pal["bg"],
            total_w=LANDSCAPE_TABLE_W,
            col_widths=[6400, 2200, 2200, 2300, 2298],
            row_fills=[None] * (len(p_rows) - 1) + ["E2E8F0"],
            font_size=8.8,
        )

        psy_rows = [[f"**{psy}**", str(cnt), f"{cnt*100/500:.1f}%"] for psy, cnt in psych_cnt.most_common()]
        add_styled_table(
            body,
            ["Đòn bẩy Tâm lý học YouTube (Psych Trigger)", "Số tập", "Tỷ trọng"],
            psy_rows,
            pal["bg"],
            total_w=LANDSCAPE_TABLE_W,
            col_widths=[8600, 3400, 3398],
            font_size=8.8,
        )

        # Legend callout before 500 episodes
        p_leg = etree.SubElement(body, W + "p")
        set_p_spacing(p_leg, before=40, after=80, line=240, left_indent=180, border_left=pal["primary_accent"], fill="F8FAFC")
        add_formatted_runs(
            p_leg,
            "**Chú giải màu dòng trong bảng 500 tập bên dưới:**  Nền **Vàng nhạt** = **LONG 16:9 Flagship** (`50 tập`: #010, #020, ..., #500 · Soft CC + 3 Thumbnail A/B)  |  Nền **Xanh ngọc nhạt** = **ĐÃ HOÀN THIỆN (`DONE_V6/V8/V9/V10`)**  |  Nền **Trắng / Xám nhạt** = **SHORT 9:16** (`450 tập`).",
            base_color="1E293B",
            base_size=9.0,
        )

        # SECTIONS 3-7: ALL 5 SEASONS (EXACTLY 500 EPISODES!)
        ep_col_widths = [640, 1460, 1280, 2100, 3320, 2860, 3738]  # sum = 15398
        ep_headers = [
            "#",
            "Mã tập",
            "Định dạng & Trạng thái",
            "Trụ cột / Đòn bẩy Tâm lý",
            "Tiêu đề VI (Chuẩn người thật)",
            "Tiêu đề EN (Zero-Translation)",
            "Hook 3 giây & Bối cảnh V10.4",
        ]

        for s_idx in range(5):
            start_ep = s_idx * 100 + 1
            end_ep = (s_idx + 1) * 100
            chunk = eps[s_idx * 100 : (s_idx + 1) * 100]
            s_done = sum(1 for e in chunk if str(e.get("status", "")).startswith("DONE"))
            add_heading(
                body,
                f"{s_idx + 3}. MÙA {s_idx + 1} — TẬP #{start_ep:03d} ĐẾN #{end_ep:03d} (90 SHORTS + 10 LONG FLAGSHIP · ĐÃ DỰNG: {s_done}/100)",
                1,
                pal["bg"],
                page_break=True,
            )

            rows = []
            fills = []
            for e in chunk:
                is_long = e["format"] == "LONG"
                raw_st = str(e.get("status", "PLANNED"))
                is_done = raw_st.startswith("DONE")
                st_label = raw_st.replace("_", " ")

                if is_long and is_done:
                    fmt_txt = f"**LONG 16:9**\n**{st_label}**"
                    fill_c = "BBF7D0"
                elif is_done:
                    fmt_txt = f"SHORT 9:16\n**{st_label}**"
                    fill_c = "DCFCE7"
                elif is_long:
                    fmt_txt = f"**LONG 16:9**\n{st_label}"
                    fill_c = "FEF3C7"
                else:
                    fmt_txt = "SHORT 9:16"
                    fill_c = None

                ep_num = f"**{e['ep']:03d}**" if is_long else f"{e['ep']:03d}"
                ep_code = f"**{e['code']}**" if is_long else f"`{e['code']}`"
                pil_psy = f"**{e['pillar']}**\n*{e['psych']}*"
                t_vi = f"**{e['title_vi']}**" if is_long else e["title_vi"]
                t_en = f"**{e['title_en']}**" if is_long else e["title_en"]
                hook_world = f"**Hook:** {e['hook_3s']}\n**Bối cảnh:** {e['visual_world']}"
                if "funnel_stage" in e:
                    _st = {"AWARENESS": "Nhận biết", "CONSIDERATION": "Cân nhắc", "PURCHASE_INTENT": "Định mua", "DECISION": "Quyết định"}[e["funnel_stage"]]
                    _ln = f"Nhóm hàng: {e['product_category']}" if e.get("link_plan") != "NO_LINK" else "Không gắn link"
                    _ss = f" · Mùa: {e['season']}" if e.get("season") else ""
                    hook_world = f"**Affiliate:** {_st} · {_ln}{_ss}\n" + hook_world

                rows.append([ep_num, ep_code, fmt_txt, pil_psy, t_vi, t_en, hook_world])
                fills.append(fill_c)

            add_styled_table(
                body,
                ep_headers,
                rows,
                pal["bg"],
                total_w=LANDSCAPE_TABLE_W,
                col_widths=ep_col_widths,
                row_fills=fills,
                font_size=8.2,
            )

    save_docx_from_builder(template_bytes, out_path, title, subtitle, landscape=True, build_body_fn=build_body)


def build_master_5000_docx(template_bytes: bytes, all_data: dict, out_path: Path):
    total_done = sum(
        sum(1 for e in all_data[code]["episodes"] if str(e.get("status", "")).startswith("DONE"))
        for _, code in ORDERED_CHANNELS
    )
    title = "LỘ TRÌNH MASTER 5.000 VIDEO — TOÀN BỘ 10 KÊNH YOUTUBE SONG NGỮ (CHUẨN V10.4)"
    subtitle = (
        f"10 Kênh × 500 Video = 5.000 Video Độc Bản (4.500 Shorts 9:16 + 500 Long Flagship 16:9) "
        f"· Đã hoàn thiện: {total_done}/5.000 · Cập nhật 15/12/2026"
    )
    meta_line = (
        "Mỗi kênh có 1 file Word riêng hiển thị ĐỦ 500/500 tập trong TAI_LIEU_WORD/<MÃ>_TAI_LIEU_KENH_500_VIDEO.docx "
        "& bản tập trung tại roadmap/WORD_DOCX/."
    )

    def build_body(body):
        add_banner_header(body, title, subtitle, "#0B2027", "#FFB703", LANDSCAPE_TABLE_W, meta_line=meta_line)

        # 1. Master 10-channel table
        master_md = (V6_DIR / "00_TONG_QUAN_5000_VIDEO.md").read_text(encoding="utf-8")
        append_markdown_to_body(body, master_md, "#0B2027", "#FFB703", total_w=LANDSCAPE_TABLE_W)

        # 2. Index of all 10 Word files
        add_heading(body, "4. DANH MỤC 10 FILE WORD CHI TIẾT (ĐỦ 500/500 VIDEO MỖI KÊNH)", 1, "#0B2027")
        idx_rows = []
        for idx_str, code in ORDERED_CHANNELS:
            info = TOKENS["channels"][code]
            eps = all_data[code]["episodes"]
            done_n = sum(1 for e in eps if str(e.get("status", "")).startswith("DONE"))
            idx_rows.append([
                idx_str,
                f"**{code}**",
                f"**{info['name_vi']}** / *{info['name_en']}*",
                "450 Short + 50 Long = **500**",
                f"**{done_n}/500**",
                f"`{info['dir']}/TAI_LIEU_WORD/{code}_TAI_LIEU_KENH_500_VIDEO.docx`",
            ])
        idx_rows.append([
            "—",
            "**TỔNG**",
            "**TOÀN BỘ 10 KÊNH YOUTUBE SONG NGỮ (VI + EN)**",
            "**4.500 Short + 500 Long = 5.000**",
            f"**{total_done}/5.000**",
            "`02_HE_THONG/roadmap/WORD_DOCX/`",
        ])
        add_styled_table(
            body,
            ["STT", "Mã", "Tên Kênh (VI / EN)", "Quy mô tập", "Đã dựng", "Đường dẫn file Word 500 video"],
            idx_rows,
            "#0B2027",
            total_w=LANDSCAPE_TABLE_W,
            col_widths=[640, 900, 3600, 2600, 1400, 6258],
            row_fills=[None] * 10 + ["E2E8F0"],
            font_size=8.4,
        )

        # 3. Complete Catalog of ALL 500 Flagship Long 16:9 Videos across all 10 channels (50/channel)
        add_heading(
            body,
            "5. DANH MỤC ĐẦY ĐỦ 500 VIDEO DÀI FLAGSHIP 16:9 (50 LONG/KÊNH × 10 KÊNH · SOFT CC + 3 THUMBNAIL A/B)",
            1,
            "#0B2027",
            page_break=True,
        )
        long_col_w = [680, 1500, 1080, 2200, 3600, 3000, 3338]  # sum = 15398
        long_headers = [
            "#",
            "Mã Long",
            "Trạng thái",
            "Trụ cột / Tâm lý",
            "Tiêu đề VI (Flagship 16:9)",
            "Tiêu đề EN (Zero-Translation)",
            "Bối cảnh V10.4",
        ]
        for idx_str, code in ORDERED_CHANNELS:
            info = TOKENS["channels"][code]
            pal = info["palette"]
            longs = [e for e in all_data[code]["episodes"] if e["format"] == "LONG"]
            done_l = sum(1 for e in longs if str(e.get("status", "")).startswith("DONE"))
            add_heading(
                body,
                f"5.{int(idx_str)} Kênh {code} — {info['name_vi']} ({info['name_en']}): 50 Video Dài Flagship (Đã dựng: {done_l}/50)",
                2,
                pal["bg"],
            )
            l_rows = []
            l_fills = []
            for e in longs:
                raw_st = str(e.get("status", "PLANNED"))
                is_done = raw_st.startswith("DONE")
                st_label = raw_st.replace("_", " ")
                l_rows.append([
                    f"**{e['ep']:03d}**",
                    f"**{e['code']}**",
                    f"**{st_label}**" if is_done else st_label,
                    f"**{e['pillar']}**\n*{e['psych']}*",
                    f"**{e['title_vi']}**",
                    f"**{e['title_en']}**",
                    e["visual_world"],
                ])
                l_fills.append("DCFCE7" if is_done else ("FEF3C7" if raw_st == "IN_PROGRESS" else None))
            add_styled_table(
                body,
                long_headers,
                l_rows,
                pal["bg"],
                total_w=LANDSCAPE_TABLE_W,
                col_widths=long_col_w,
                row_fills=l_fills,
                font_size=8.1,
            )

        # 4. Channel Links & Analytics tracking
        links_path = ROOT / "00_DANH_SACH_KENH_YOUTUBE_VI_EN.md"
        if links_path.exists():
            add_heading(body, "6. DANH SÁCH LINK 10 KÊNH YOUTUBE VI / EN & THEO DÕI ANALYTICS", 1, "#0B2027", page_break=True)
            append_markdown_to_body(body, links_path.read_text(encoding="utf-8"), "#0B2027", "#FFB703", total_w=LANDSCAPE_TABLE_W)

    save_docx_from_builder(template_bytes, out_path, title, subtitle, landscape=True, build_body_fn=build_body)


def build_master_standards_docx(template_bytes: bytes, out_path: Path):
    title = "QUY CHUẨN TỔNG THỂ HỆ THỐNG V10.4 (HYBRID EXPLAINER PHI-AI · CLAUDE + ANTIGRAVITY · YPP + AFFILIATE)"
    subtitle = "Chuẩn V10.4 (~55–60% Quay thật HD không lặp + ~35–40% Mô hình Code 24fps phi-AI đồng bộ ánh sáng · Giọng tự nhiên 1,00× · Bản quyền 3 tầng · 5 Đợt cân bằng 20%/đợt) · Cập nhật 15/12/2026"
    v104_md = (V50 / "V10_3_HYBRID_EXPLAINER_STANDARD.md").read_text(encoding="utf-8")
    v10_cc_md = (V50 / "V10_CAPCUT_DIRECTOR_PLAYBOOK.md").read_text(encoding="utf-8")
    v9_md = (V50 / "V9_YOUTUBE_PSYCHOLOGY_STANDARD.md").read_text(encoding="utf-8")
    sotay_md = (V50 / "OWNER_RULES.md").read_text(encoding="utf-8")
    qc_md = (V50 / "MASTER_STANDARD.md").read_text(encoding="utf-8")
    claude_p_md = (V50 / "CLAUDE_PROMPT_KIT.md").read_text(encoding="utf-8")
    ag_md = (V50 / "ANTIGRAVITY_MANUAL.md").read_text(encoding="utf-8")
    aff_md = (V50 / "AFFILIATE_HANDBOOK.md").read_text(encoding="utf-8")

    def build_body(body):
        add_banner_header(body, title, subtitle, "#11161F", "#E5B94E", PORTRAIT_TABLE_W)
        for sec in (v104_md, v10_cc_md, v9_md, sotay_md, qc_md, claude_p_md, ag_md, aff_md):
            append_markdown_to_body(body, sec, "#11161F", "#E5B94E", total_w=PORTRAIT_TABLE_W)

    save_docx_from_builder(template_bytes, out_path, title, subtitle, landscape=False, build_body_fn=build_body)


def verify_channel_docx(docx_path: Path, expected_eps: list[dict]) -> tuple[int, int, int]:
    expected_codes = {e["code"] for e in expected_eps}
    with zipfile.ZipFile(docx_path, "r") as z:
        assert z.testzip() is None, f"Corrupt ZIP: {docx_path}"
        doc = etree.fromstring(z.read("word/document.xml"))
    ep_codes = set()
    short_rows = 0
    long_rows = 0
    for tr in doc.findall(f".//{W}tr"):
        cells = tr.findall(f"./{W}tc")
        if len(cells) != 7:
            continue
        c0 = "".join(cells[0].itertext()).strip()
        c1 = "".join(cells[1].itertext()).strip()
        c2 = "".join(cells[2].itertext()).strip()
        if re.fullmatch(r"\d{3}", c0) and c1 in expected_codes:
            ep_codes.add(c1)
            if "LONG 16:9" in c2:
                long_rows += 1
            elif "SHORT 9:16" in c2:
                short_rows += 1
    total = len(ep_codes)
    assert ep_codes == expected_codes, f"{docx_path.name}: missing {len(expected_codes - ep_codes)} codes"
    assert total == 500, f"{docx_path.name}: expected 500 unique episode rows, got {total}"
    assert short_rows == 450, f"{docx_path.name}: expected 450 SHORT rows, got {short_rows}"
    assert long_rows == 50, f"{docx_path.name}: expected 50 LONG rows, got {long_rows}"
    return total, short_rows, long_rows


def verify_master_docx(docx_path: Path, all_data: dict) -> int:
    expected_longs = {
        e["code"]
        for _, code in ORDERED_CHANNELS
        for e in all_data[code]["episodes"]
        if e["format"] == "LONG"
    }
    with zipfile.ZipFile(docx_path, "r") as z:
        assert z.testzip() is None, f"Corrupt ZIP: {docx_path}"
        doc = etree.fromstring(z.read("word/document.xml"))
    long_codes = set()
    for tr in doc.findall(f".//{W}tr"):
        cells = tr.findall(f"./{W}tc")
        if len(cells) != 7:
            continue
        c1 = "".join(cells[1].itertext()).strip()
        if c1 in expected_longs:
            long_codes.add(c1)
    assert long_codes == expected_longs, f"{docx_path.name}: missing {len(expected_longs - long_codes)} LONG codes"
    return len(long_codes)


def main():
    template_path = find_template_docx()
    template_bytes = template_path.read_bytes()
    print(f"TEMPLATE OOXML: {template_path.relative_to(ROOT)}")

    V6_WORD_HUB.mkdir(parents=True, exist_ok=True)

    # Load all 10 verified 500-video JSONs
    all_data = {}
    for idx_str, code in ORDERED_CHANNELS:
        jpath = V6_DIR / f"{idx_str}_{code}_500.json"
        data = json.loads(jpath.read_text(encoding="utf-8"))
        assert len(data["episodes"]) == 500, f"{jpath} does not have 500 episodes!"
        all_data[code] = data

    # 1. Build all 10 channel 500-video Word documents
    grand_total_rows = 0
    for idx_str, code in ORDERED_CHANNELS:
        info = TOKENS["channels"][code]
        ch_dir = ROOT / info["dir"]
        word_dir = ch_dir / "TAI_LIEU_WORD"
        word_dir.mkdir(parents=True, exist_ok=True)

        out_name = f"{code}_TAI_LIEU_KENH_500_VIDEO.docx"
        out_docx = word_dir / out_name
        build_channel_500_docx(template_bytes, idx_str, code, all_data[code], info, out_docx)

        # Verify exact 500 rows!
        tot, n_s, n_l = verify_channel_docx(out_docx, all_data[code]["episodes"])
        grand_total_rows += tot


        # Copy to central Word hub
        hub_copy = V6_WORD_HUB / f"{idx_str}_{out_name}"
        shutil.copy2(out_docx, hub_copy)


        print(
            f"[PASS] {code}: {out_docx.relative_to(ROOT)} "
            f"({out_docx.stat().st_size:,} B · {tot}/500 video = {n_s} Short + {n_l} Long)"
        )

    # 2. Build Master 5,000-Video Word Document at ROOT + Hub
    root_master_docx = ROOT / "00_LO_TRINH_5000_VIDEO_10_KENH.docx"
    build_master_5000_docx(template_bytes, all_data, root_master_docx)
    n_master_longs = verify_master_docx(root_master_docx, all_data)
    shutil.copy2(root_master_docx, V6_WORD_HUB / root_master_docx.name)
    print(
        f"[PASS] MASTER: {root_master_docx.relative_to(ROOT)} "
        f"({root_master_docx.stat().st_size:,} B · 10 kênh · {n_master_longs} Flagship Longs)"
    )

    # 3. Build Master Standards V7.0 Word Document at ROOT
    root_qc_docx = ROOT / "00_QUY_CHUAN_TONG_THE.docx"
    build_master_standards_docx(template_bytes, root_qc_docx)
    with zipfile.ZipFile(root_qc_docx, "r") as z:
        assert z.testzip() is None
        doc = etree.fromstring(z.read("word/document.xml"))
        assert len(doc.findall(f".//{W}p")) > 80
    print(f"[PASS] STANDARDS: {root_qc_docx.relative_to(ROOT)} ({root_qc_docx.stat().st_size:,} B)")


    assert grand_total_rows == 5000, f"Grand total mismatch: {grand_total_rows}"
    print(
        f"\n=== HOAN TAT XUAT & KIEM DINH 12 FILE WORD V10.4: "
        f"{grand_total_rows:,}/5,000 VIDEO (10 KENH x 500) · 0 LOI ==="
    )


if __name__ == "__main__":
    main()
