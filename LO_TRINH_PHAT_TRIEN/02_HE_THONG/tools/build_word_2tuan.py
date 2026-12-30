#!/usr/bin/env python3
"""
build_word_2tuan.py — Trình xuất Tài liệu Word (.docx) & Markdown Lộ Trình + Kịch Bản Cuốn Chiếu 2 Tuần (V12.1)
=================================================================================================================
Thay thế hoàn toàn các file Word 500 video bị loãng bằng hệ thống Cuốn chiếu 2 Tuần sắc gọn, bám sát thời sự VN:
  - 10 file Word kênh: 01_KENH/<MÃ>_<TÊN>/TAI_LIEU_WORD/<MÃ>_LO_TRINH_KICH_BAN_2_TUAN.docx
  - 10 file Markdown : 01_KENH/<MÃ>_<TÊN>/<MÃ>_LO_TRINH_2_TUAN.md
  - 10 file JSON lịch: 01_KENH/<MÃ>_<TÊN>/LICH_NOI_DUNG.json (đồng bộ 8 tập/2 tuần)
  - 1 file Word tổng : 00_LO_TRINH_2_TUAN_10_KENH.docx (toàn cảnh 80 tập / 10 kênh)
  - 1 file MD tổng   : 00_LO_TRINH_2_TUAN_10_KENH.md
  - Bản sao tập trung: 02_HE_THONG/roadmap_2tuan/WORD_DOCX/ (11 file .docx)
  - Tự kiểm định 100% file .docx: CRC=PASS, XML hợp lệ, 0 ký tự markdown thô '**'.
"""
import io
import json
import re
import shutil
import zipfile
from pathlib import Path
from lxml import etree

SYS = Path(__file__).resolve().parents[1]
ROOT = SYS.parent
SPRINT_DIR = SYS / "roadmap_2tuan"
WORD_HUB = SPRINT_DIR / "WORD_DOCX"
TOKENS = json.loads((SYS / "config" / "design_tokens.json").read_text(encoding="utf-8"))
TEMPLATE_DOCX = SYS / "config" / "word_template.docx"

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML_NS = "http://www.w3.org/XML/1998/namespace"
W = f"{{{W_NS}}}"

ORDERED_CHANNELS = [
    ("01", "KH"), ("02", "LS"), ("03", "SH"), ("04", "LK"), ("05", "TC"),
    ("06", "TT"), ("07", "SA"), ("08", "TN"), ("09", "QL"), ("10", "MB"),
]

PORTRAIT_TABLE_W = 9638   # A4 portrait usable width (11906 - 2*1134)
LANDSCAPE_TABLE_W = 15398 # A4 landscape usable width (16838 - 2*720)


def clean_hex(h: str, fb: str = "1B365D") -> str:
    s = (h or "").strip().lstrip("#").upper()
    return s if re.fullmatch(r"[0-9A-F]{6}", s) else fb


def strip_md_raw(text: str) -> str:
    return (text or "").replace("**", "").replace("`", "")


def add_run(p, text: str, bold=False, italic=False, color=None, size_pt=10.0, font="Arial"):
    if not text:
        return
    r = etree.SubElement(p, W + "r")
    rPr = etree.SubElement(r, W + "rPr")
    rf = etree.SubElement(rPr, W + "rFonts")
    rf.set(W + "ascii", font)
    rf.set(W + "hAnsi", font)
    rf.set(W + "cs", font)
    if bold:
        etree.SubElement(rPr, W + "b")
    if italic:
        etree.SubElement(rPr, W + "i")
    if color:
        c = etree.SubElement(rPr, W + "color")
        c.set(W + "val", clean_hex(color))
    sz = etree.SubElement(rPr, W + "sz")
    sz.set(W + "val", str(int(round(size_pt * 2))))
    szCs = etree.SubElement(rPr, W + "szCs")
    szCs.set(W + "val", str(int(round(size_pt * 2))))
    t = etree.SubElement(r, W + "t")
    t.set(f"{{{XML_NS}}}space", "preserve")
    t.text = strip_md_raw(text)


def add_p(body, text="", *, bold=False, italic=False, color="1F2937", size_pt=10.0,
          before=0, after=80, left_indent=0, fill=None, border_left=None, align=None, page_break=False, keep_next=False):
    p = etree.SubElement(body, W + "p")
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
    sp.set(W + "line", "255")
    sp.set(W + "lineRule", "auto")
    if left_indent:
        ind = etree.SubElement(pPr, W + "ind")
        ind.set(W + "left", str(left_indent))
    if fill:
        shd = etree.SubElement(pPr, W + "shd")
        shd.set(W + "val", "clear")
        shd.set(W + "color", "auto")
        shd.set(W + "fill", clean_hex(fill))
    if border_left:
        pb = etree.SubElement(pPr, W + "pBdr")
        lf = etree.SubElement(pb, W + "left")
        lf.set(W + "val", "single")
        lf.set(W + "sz", "18")
        lf.set(W + "space", "8")
        lf.set(W + "color", clean_hex(border_left))
    if text:
        add_run(p, text, bold=bold, italic=italic, color=color, size_pt=size_pt)
    return p


def add_kv_p(body, label: str, value: str, label_color="0F172A", val_color="1F2937", size_pt=9.5, after=60, left_indent=180):
    p = add_p(body, "", after=after, left_indent=left_indent)
    add_run(p, label, bold=True, color=label_color, size_pt=size_pt)
    add_run(p, value, bold=False, color=val_color, size_pt=size_pt)
    return p


def add_table(body, headers: list[str], rows: list[list[str]], col_widths: list[int], header_hex: str = "1E3A5F"):
    tbl = etree.SubElement(body, W + "tbl")
    tblPr = etree.SubElement(tbl, W + "tblPr")
    tblW = etree.SubElement(tblPr, W + "tblW")
    tblW.set(W + "w", str(sum(col_widths)))
    tblW.set(W + "type", "dxa")
    tblLayout = etree.SubElement(tblPr, W + "tblLayout")
    tblLayout.set(W + "type", "fixed")
    bdr = etree.SubElement(tblPr, W + "tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = etree.SubElement(bdr, W + side)
        el.set(W + "val", "single")
        el.set(W + "sz", "4")
        el.set(W + "space", "0")
        el.set(W + "color", "CBD5E1")

    grid = etree.SubElement(tbl, W + "tblGrid")
    for w in col_widths:
        gc = etree.SubElement(grid, W + "gridCol")
        gc.set(W + "w", str(w))

    def _add_row(cells_text, is_header=False, shade=None):
        tr = etree.SubElement(tbl, W + "tr")
        trPr = etree.SubElement(tr, W + "trPr")
        etree.SubElement(trPr, W + "cantSplit")
        if is_header:
            etree.SubElement(trPr, W + "tblHeader")
        for idx, txt in enumerate(cells_text):
            tc = etree.SubElement(tr, W + "tc")
            tcPr = etree.SubElement(tc, W + "tcPr")
            tcW = etree.SubElement(tcPr, W + "tcW")
            tcW.set(W + "w", str(col_widths[idx]))
            tcW.set(W + "type", "dxa")
            tcMar = etree.SubElement(tcPr, W + "tcMar")
            for mside, mval in (("top", "80"), ("bottom", "80"), ("left", "100"), ("right", "100")):
                mel = etree.SubElement(tcMar, W + mside)
                mel.set(W + "w", mval)
                mel.set(W + "type", "dxa")
            if shade:
                shd = etree.SubElement(tcPr, W + "shd")
                shd.set(W + "val", "clear")
                shd.set(W + "color", "auto")
                shd.set(W + "fill", clean_hex(shade))
            p = etree.SubElement(tc, W + "p")
            pPr = etree.SubElement(p, W + "pPr")
            sp = etree.SubElement(pPr, W + "spacing")
            sp.set(W + "before", "0")
            sp.set(W + "after", "20")
            sp.set(W + "line", "235")
            sp.set(W + "lineRule", "auto")
            add_run(
                p, str(txt),
                bold=is_header or (idx == 0),
                color="FFFFFF" if is_header else "1E293B",
                size_pt=9.0 if is_header else 8.8,
            )

    _add_row(headers, is_header=True, shade=header_hex)
    for ridx, row in enumerate(rows):
        _add_row(row, is_header=False, shade="F8FAFC" if ridx % 2 == 1 else "FFFFFF")


def save_docx_from_body(body_el, out_path: Path, landscape: bool = False):
    sectPr = etree.SubElement(body_el, W + "sectPr")
    pgSz = etree.SubElement(sectPr, W + "pgSz")
    pgMar = etree.SubElement(sectPr, W + "pgMar")
    if landscape:
        pgSz.set(W + "w", "16838")
        pgSz.set(W + "h", "11906")
        pgSz.set(W + "orient", "landscape")
        for s, v in (("top", "720"), ("right", "720"), ("bottom", "720"), ("left", "720")):
            pgMar.set(W + s, v)
    else:
        pgSz.set(W + "w", "11906")
        pgSz.set(W + "h", "16838")
        for s, v in (("top", "900"), ("right", "1134"), ("bottom", "900"), ("left", "1134")):
            pgMar.set(W + s, v)

    doc = etree.Element(W + "document", nsmap={"w": W_NS})
    doc.append(body_el)
    xml_bytes = etree.tostring(doc, xml_declaration=True, encoding="UTF-8", standalone=True)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(TEMPLATE_DOCX, "r") as zin, zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename == "word/document.xml":
                zout.writestr(item, xml_bytes)
            else:
                zout.writestr(item, zin.read(item.filename))

    # Strict self-check: CRC=PASS & 0 raw markdown '**'
    with zipfile.ZipFile(out_path, "r") as zchk:
        assert zchk.testzip() is None, f"Corrupt DOCX ZIP: {out_path}"
        txt = "".join(etree.fromstring(zchk.read("word/document.xml")).itertext())
        assert "**" not in txt, f"Raw markdown '**' found in {out_path}"


def build_channel_docx(data: dict, out_path: Path):
    code = data["channel"]
    accent = clean_hex(TOKENS["channels"][code]["palette"]["primary_accent"], "1E3A5F")
    body = etree.Element(W + "body")

    # Banner Title Block
    add_p(
        body,
        f"LỘ TRÌNH & KỊCH BẢN CUỐN CHIẾU 2 TUẦN — {code} · {data['name_vi'].upper()}",
        bold=True, color=accent, size_pt=16.0, before=0, after=60,
    )
    add_p(
        body,
        f"{data['name_en']} · Chuẩn V12.1 ({data['period']}) · Hướng: {'Affiliate (Xây kênh · 0 link)' if data['track']=='AFF' else 'YouTube YPP'} · Quy mô: {data['total_shorts']} Short (9:16) + {data['total_longs']} Long (16:9)",
        italic=True, color="475569", size_pt=9.5, after=100,
    )
    add_p(
        body,
        f"Chủ điểm thời sự 2 tuần: {data['theme_vn']}\nHệ sinh thái hình ảnh riêng (Swap-Test Proof): {data['ecosystem']}",
        color="0F172A", size_pt=9.5, after=140, fill="F8FAFC", border_left=accent,
    )

    # Overview Summary Table (8 episodes at a glance)
    add_p(body, "1. BẢNG TỔNG HỢP 8 VIDEO TRONG 2 TUẦN (20/12/2026 – 02/01/2027)", bold=True, color=accent, size_pt=12.0, before=60, after=80, keep_next=True)
    sum_rows = []
    for e in data["episodes"]:
        sum_rows.append([
            f"Tuần {e['week']}",
            e["code"],
            "LONG 16:9" if e["format"] == "LONG" else "SHORT 9:16",
            e["title_vi"],
            e["ending_type"],
            e["tone"].upper(),
        ])
    add_table(
        body,
        ["Tuần", "Mã tập", "Định dạng", "Tiêu đề VI (CTR cao)", "Kiểu kết V12", "Tông nhạc"],
        sum_rows,
        [900, 1400, 1200, 3838, 1400, 900],
        header_hex=accent,
    )

    # Detailed Script Blueprints Week 1 & Week 2
    for wk in (1, 2):
        wk_lbl = "TUẦN 1 (20/12 – 26/12/2026)" if wk == 1 else "TUẦN 2 (27/12/2026 – 02/01/2027)"
        add_p(body, f"2.{wk}. KỊCH BẢN & KHUNG DỰNG CHI TIẾT — {wk_lbl}", bold=True, color=accent, size_pt=12.5, before=160, after=80, page_break=True, keep_next=True)
        for e in [x for x in data["episodes"] if x["week"] == wk]:
            fmt_badge = "VIDEO DÀI FLAGSHIP 16:9 (10–12 PHÚT · SOFT CC)" if e["format"] == "LONG" else "YOUTUBE SHORTS 9:16 (48–58 GIÂY · 1 DÒNG KINETIC)"
            add_p(
                body,
                f"[{e['code']}] {e['title_vi']}  —  ({fmt_badge})",
                bold=True, color="0F172A", size_pt=11.0, before=120, after=50, fill="F1F5F9", border_left=accent, keep_next=True,
            )
            add_kv_p(body, "Bối cảnh thời sự / Xu hướng: ", f"{e['trend_context']} (Trụ cột: {e['pillar']})")
            add_kv_p(body, "Hook mở 0–2,5s (Văn nói): ", f"\"{e['hook_3s']}\"", label_color=accent)
            add_p(body, "Dàn ý kịch bản chi tiết (Chuẩn Retention V3/V12):", bold=True, color="0F172A", size_pt=9.5, before=30, after=30, left_indent=180, keep_next=True)
            for b in e["script_beats"]:
                add_p(body, f"• {b}", color="1F2937", size_pt=9.3, after=35, left_indent=360)
            add_kv_p(body, "Blueprint hình ảnh (~60% thật / ~40% code): ", e["visual_blueprint"])
            add_kv_p(body, "Thumbnail ảnh chụp thật 100%: ", e["thumbnail_concept"])
            add_kv_p(body, "Kiểu kết & Tông nhạc: ", f"{e['ending_type']} · Nhạc nền --tone {e['tone']}")
            if e.get("fact_check_targets"):
                add_kv_p(body, "Nguồn cần kiểm chứng (nguon_claim.md): ", e["fact_check_targets"], val_color="475569")

    save_docx_from_body(body, out_path, landscape=False)


def build_channel_md(data: dict, out_path: Path):
    code = data["channel"]
    lines = [
        f"# LỘ TRÌNH & KỊCH BẢN CUỐN CHIẾU 2 TUẦN — {code} · {data['name_vi'].upper()} ({data['name_en']})",
        "",
        f"> **Kỳ hạn:** `{data['period']}` · **Chuẩn:** `{data['version']}` · **Định mức:** `{data['total_shorts']} Short (9:16) + {data['total_longs']} Long (16:9)` · **Hệ sinh thái:** `{data['ecosystem']}`",
        "",
        "## 1. Bảng điều phối 8 video trong 2 tuần",
        "",
        "| Tuần | Mã tập | Định dạng | Tiêu đề VI (Viral VN) | Kiểu kết V12 | Tông nhạc | Trạng thái |",
        "|---:|---|---|---|---|---|---|",
    ]
    for e in data["episodes"]:
        lines.append(
            f"| Tuần {e['week']} | `{e['code']}` | {'**LONG 16:9**' if e['format']=='LONG' else 'SHORT 9:16'} | {e['title_vi']} | {e['ending_type']} | `{e['tone']}` | `{e['status']}` |"
        )
    lines.append("")
    for wk in (1, 2):
        wk_lbl = "TUẦN 1 (20/12 – 26/12/2026)" if wk == 1 else "TUẦN 2 (27/12/2026 – 02/01/2027)"
        lines += [f"## 2.{wk}. Kịch bản chi tiết — {wk_lbl}", ""]
        for e in [x for x in data["episodes"] if x["week"] == wk]:
            lines += [
                f"### `{e['code']}` — {e['title_vi']} ({e['format']})",
                f"- **Xu hướng / Thời sự:** {e['trend_context']} · **Trụ cột:** {e['pillar']}",
                f"- **Hook 0–2,5s:** \"{e['hook_3s']}\"",
                "- **Dàn ý kịch bản:**",
            ]
            for b in e["script_beats"]:
                lines.append(f"  - {b}")
            lines += [
                f"- **Hình ảnh (~60% thật / ~40% code):** {e['visual_blueprint']}",
                f"- **Thumbnail thật 100%:** {e['thumbnail_concept']}",
                f"- **Kiểu kết & Nhạc nền:** `{e['ending_type']}` · `--tone {e['tone']}`",
                f"- **Nguồn cần kiểm chứng:** {e['fact_check_targets']}",
                "",
            ]
    out_path.write_text("\n".join(lines), encoding="utf-8")


def build_master_docx(all_data: dict, out_path: Path):
    body = etree.Element(W + "body")
    add_p(body, "LỘ TRÌNH & KỊCH BẢN CUỐN CHIẾU 2 TUẦN — TOÀN BỘ 10 KÊNH YOUTUBE (V12.1)", bold=True, color="0F4C81", size_pt=16.5, after=60)
    add_p(body, "Kỳ hạn: 20/12/2026 – 02/01/2027 · 10 Kênh × 8 Video (6 Short + 2 Long) = 80 Video Sát Thời Sự & Xu Hướng Việt Nam · Cập nhật cuốn chiếu mỗi 2 tuần để không bao giờ bị loãng hay lỗi thời.", italic=True, color="475569", size_pt=9.5, after=120)

    # Summary Table of 10 channels
    rows = []
    for idx, code in ORDERED_CHANNELS:
        d = all_data[code]
        w1 = [e["code"] for e in d["episodes"] if e["week"] == 1]
        w2 = [e["code"] for e in d["episodes"] if e["week"] == 2]
        rows.append([
            idx, code, f"{d['name_vi']} ({d['name_en']})",
            "AFF (0 link)" if d["track"] == "AFF" else "YPP",
            ", ".join(w1),
            ", ".join(w2),
        ])
    add_table(
        body,
        ["STT", "Mã", "Tên kênh", "Hướng", "Tuần 1 (3 Short + 1 Long)", "Tuần 2 (3 Short + 1 Long)"],
        rows,
        [650, 750, 3200, 1400, 4699, 4699],
        header_hex="0F4C81",
    )

    # Detailed 80-episode table grouped by channel
    for idx, code in ORDERED_CHANNELS:
        d = all_data[code]
        accent = clean_hex(TOKENS["channels"][code]["palette"]["primary_accent"], "1E3A5F")
        add_p(body, f"{idx}. {code} — {d['name_vi'].upper()} ({d['name_en']})", bold=True, color=accent, size_pt=12.5, before=140, after=60, page_break=True, keep_next=True)
        add_p(body, f"Hệ sinh thái riêng: {d['ecosystem']}", italic=True, color="475569", size_pt=9.0, after=60)
        ep_rows = []
        for e in d["episodes"]:
            ep_rows.append([
                f"T{e['week']}",
                e["code"],
                e["format"],
                e["title_vi"],
                e["hook_3s"],
                e["thumbnail_concept"],
            ])
        add_table(
            body,
            ["Tuần", "Mã tập", "Dạng", "Tiêu đề VI", "Hook 0–2,5s (Văn nói)", "Concept Thumbnail 100% ảnh thật"],
            ep_rows,
            [700, 1450, 850, 3400, 5200, 3798],
            header_hex=accent,
        )

    save_docx_from_body(body, out_path, landscape=True)


def build_master_md(all_data: dict, out_path: Path):
    lines = [
        "# TỔNG QUAN LỘ TRÌNH & KỊCH BẢN CUỐN CHIẾU 2 TUẦN — 10 KÊNH YOUTUBE (V12.1)",
        "",
        "> **Kỳ hạn:** `20/12/2026 – 02/01/2027` · **Quy mô:** `10 kênh × 8 video = 80 video` (`60 Short 9:16` + `20 Long 16:9`) · **Cơ chế:** Cập nhật cuốn chiếu 2 tuần/lần bám sát thời sự & xu hướng thật Việt Nam (thay thế lộ trình 500 tập cũ bị loãng).",
        "> **Bản Word tổng:** [`00_LO_TRINH_2_TUAN_10_KENH.docx`](00_LO_TRINH_2_TUAN_10_KENH.docx).",
        "",
        "## 1. Bảng điều phối 10 kênh (2 Tuần)",
        "",
        "| STT | Mã | Tên kênh | Hướng | Số tập 2 tuần | Word Lộ trình & Kịch bản 2 Tuần | Lộ trình .md |",
        "|---:|---|---|---|---:|---|---|",
    ]
    for idx, code in ORDERED_CHANNELS:
        d = all_data[code]
        ch_dir = TOKENS["channels"][code]["dir"]
        lines.append(
            f"| {idx} | **{code}** | **{d['name_vi']}** / *{d['name_en']}* | {'Affiliate (0 link)' if d['track']=='AFF' else 'YouTube'} | `8` (6S+2L) "
            f"| [`{code}_LO_TRINH_KICH_BAN_2_TUAN.docx`]({ch_dir}/TAI_LIEU_WORD/{code}_LO_TRINH_KICH_BAN_2_TUAN.docx) "
            f"| [`{code}_LO_TRINH_2_TUAN.md`]({ch_dir}/{code}_LO_TRINH_2_TUAN.md) |"
        )
    lines.append("")
    for idx, code in ORDERED_CHANNELS:
        d = all_data[code]
        lines += [
            f"## {idx}. {code} — {d['name_vi']} (8 video / 2 tuần)",
            "| Tuần | Mã tập | Định dạng | Tiêu đề VI | Xu hướng bám sát | Kiểu kết V12 |",
            "|---:|---|---|---|---|---|",
        ]
        for e in d["episodes"]:
            lines.append(f"| T{e['week']} | `{e['code']}` | {e['format']} | {e['title_vi']} | {e['trend_context'][:75]} | {e['ending_type']} |")
        lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def main():
    WORD_HUB.mkdir(parents=True, exist_ok=True)
    all_data = {}
    for idx, code in ORDERED_CHANNELS:
        jp = SPRINT_DIR / f"{idx}_{code}_2TUAN.json"
        if not jp.exists():
            raise FileNotFoundError(f"Missing 2-week sprint JSON: {jp}")
        data = json.loads(jp.read_text(encoding="utf-8"))
        all_data[code] = data

        ch_dir = ROOT / TOKENS["channels"][code]["dir"]
        word_dir = ch_dir / "TAI_LIEU_WORD"
        word_dir.mkdir(parents=True, exist_ok=True)

        # Clean old diluted 500-video files inside channel
        old_docx = word_dir / f"{code}_TAI_LIEU_KENH_500_VIDEO.docx"
        if old_docx.exists():
            old_docx.unlink()
        old_md = ch_dir / f"{code}_LO_TRINH_500.md"
        if old_md.exists():
            old_md.unlink()

        # Write crisp 2-week Word & Markdown & LICH_NOI_DUNG.json
        out_docx = word_dir / f"{code}_LO_TRINH_KICH_BAN_2_TUAN.docx"
        build_channel_docx(data, out_docx)
        shutil.copy2(out_docx, WORD_HUB / out_docx.name)

        out_md = ch_dir / f"{code}_LO_TRINH_2_TUAN.md"
        build_channel_md(data, out_md)

        lich = {
            "phien_ban": data["version"],
            "ngay_cap_nhat": "2026-12-20",
            "ky_han": data["period"],
            "ma_kenh": code,
            "ten_kenh_vi": data["name_vi"],
            "ten_kenh_en": data["name_en"],
            "huong_kiem_tien": data["track"],
            "tong_so_video": data["total_videos"],
            "tong_shorts": data["total_shorts"],
            "tong_long": data["total_longs"],
            "chinh_sach_nen_tang": "AFFILIATE_YT_TIKTOK_SHOPEE_FBREELS" if data["track"] == "AFF" else "YOUTUBE_ONLY",
            "chinh_sach_dong_goi": "3_FILE_UPLOAD_IN_SAN_PHAM_DANG_AND_VAULT_IN_HO_SO_KY_THUAT",
            "nguon_chuan_json": f"02_HE_THONG/roadmap_2tuan/{idx}_{code}_2TUAN.json",
            "nguon_chuan_md": f"{code}_LO_TRINH_2_TUAN.md",
            "file_word_2_tuan": f"TAI_LIEU_WORD/{code}_LO_TRINH_KICH_BAN_2_TUAN.docx",
            "episodes": data["episodes"],
            "shorts": [e for e in data["episodes"] if e["format"] == "SHORT"],
            "longs": [e for e in data["episodes"] if e["format"] == "LONG"],
        }
        (ch_dir / "LICH_NOI_DUNG.json").write_text(json.dumps(lich, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[PASS 2 TUAN] {code}: {out_docx.name} ({out_docx.stat().st_size:,} B) + {out_md.name} + LICH_NOI_DUNG.json")

    # Clean old diluted 5,000-video master files at root
    for old_root in ("00_LO_TRINH_5000_VIDEO_10_KENH.docx", "00_LO_TRINH_5000_VIDEO_10_KENH.md"):
        p = ROOT / old_root
        if p.exists():
            p.unlink()

    master_docx = ROOT / "00_LO_TRINH_2_TUAN_10_KENH.docx"
    build_master_docx(all_data, master_docx)
    shutil.copy2(master_docx, WORD_HUB / master_docx.name)

    master_md = ROOT / "00_LO_TRINH_2_TUAN_10_KENH.md"
    build_master_md(all_data, master_md)
    print(f"[PASS MASTER] {master_docx.name} ({master_docx.stat().st_size:,} B) + {master_md.name}")
    print("\n=== HOAN TAT XUAT & KIEM DINH 11 FILE WORD LO TRINH 2 TUAN (80 TAP / 10 KENH · 0 LOI) ===")


if __name__ == "__main__":
    main()
