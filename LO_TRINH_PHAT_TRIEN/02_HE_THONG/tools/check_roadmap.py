#!/usr/bin/env python3
"""
MASTER 5,000-VIDEO ROADMAP AUDITOR & MARKDOWN RENDERER (10 CHANNELS x 500 VIDEOS · V6.0)
Validates strict zero-duplicate, zero-filler, psychology-engineered bilingual VI/EN roadmaps
and renders clean Markdown master schedules for all 10 YouTube channels.
"""
import argparse, json, re, sys
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "roadmap"
CHANNELS = [
    ("01", "KH", "Khoa Học Giải Mã", "Science Decoded", "01_KENH/KH_KHOA_HOC_GIAI_MA"),
    ("02", "LS", "Bí Ẩn Bốn Phương", "World Mysteries Decoded", "01_KENH/LS_BI_AN_BON_PHUONG"),
    ("03", "SH", "Sinh Học Quanh Mình", "Life Around Us", "01_KENH/SH_SINH_HOC_QUANH_MINH"),
    ("04", "LK", "Linh Kiện Quanh Ta", "Components Around Us", "01_KENH/LK_LINH_KIEN_QUANH_TA"),
    ("05", "TC", "Tiền Bạc Dễ Hiểu", "Money Made Clear", "01_KENH/TC_TIEN_BAC_DE_HIEU"),
    ("06", "TT", "Thế Giới Thuật Toán", "World of Algorithms", "01_KENH/TT_THE_GIOI_THUAT_TOAN"),
    ("07", "SA", "Đọc Sách Cùng Mình", "Read and Reflect", "01_KENH/SA_DOC_SACH_CUNG_MINH"),
    ("08", "TN", "Tin Rõ Mỗi Ngày", "News in Context", "01_KENH/TN_TIN_RO_MOI_NGAY"),
    ("09", "QL", "Quản Lý Dễ Hiểu", "Management Made Clear", "01_KENH/QL_QUAN_LY_DE_HIEU"),
    ("10", "MB", "Mẹ Bé Mặc Đẹp", "Style for Mum and Little Ones", "01_KENH/MB_ME_BE_MAC_DEP"),
]

SEASON_LABELS = [
    (1, 100, "Mùa 1: Phá Băng & Xây Khán Giả Lõi (#001–#100)"),
    (101, 200, "Mùa 2: Bứt Tốc Viral & Chuỗi Độc Bản (#101–#200)"),
    (201, 300, "Mùa 3: Chuyên Sâu & Khẳng Định Chuyên Gia (#201–#300)"),
    (301, 400, "Mùa 4: Mở Rộng Toàn Cầu & Cao Điểm RPM (#301–#400)"),
    (401, 500, "Mùa 5: Đế Chế Evergreen Bền Vững (#401–#500)"),
]

AFF_STAGES = ("AWARENESS", "CONSIDERATION", "PURCHASE_INTENT", "DECISION")
STAGE_VI = {"AWARENESS": "Nhận biết", "CONSIDERATION": "Cân nhắc", "PURCHASE_INTENT": "Định mua", "DECISION": "Quyết định"}

FILLER_RE = re.compile(r"(\bEpisode\s+\d+\b|\bPart\s+\d+\b|\bTập\s+\d+\b|\bPhần\s+\d+\b|Sự thật số \d+|Mẹo số \d+)", re.I)

def norm(s: str) -> str:
    return re.sub(r"[^\w\s]", "", s.lower()).strip()

def validate_channel(code: str, data: dict) -> list[str]:
    errs = []
    eps = data.get("episodes", [])
    if len(eps) != 500:
        errs.append(f"[{code}] Expected 500 episodes, got {len(eps)}")
        return errs

    nums = [e.get("ep") for e in eps]
    if nums != list(range(1, 501)):
        errs.append(f"[{code}] Episode numbers must be strictly 1..500")

    fmts = Counter(e.get("format") for e in eps)
    if fmts.get("SHORT", 0) != 450 or fmts.get("LONG", 0) != 50:
        errs.append(f"[{code}] Format ratio must be 450 SHORT + 50 LONG, got {dict(fmts)}")

    seen_vi, seen_en = {}, {}
    req_fields = ("ep", "code", "format", "pillar", "psych", "title_vi", "title_en", "hook_3s", "visual_world")
    for e in eps:
        n = e.get("ep")
        for f in req_fields:
            if not str(e.get(f, "")).strip():
                errs.append(f"[{code} #{n}] Missing field '{f}'")
        tvi = str(e.get("title_vi", "")).strip()
        ten = str(e.get("title_en", "")).strip()
        if len(tvi) > 100:
            errs.append(f"[{code} #{n}] VI title too long ({len(tvi)}): {tvi}")
        if len(ten) > 80:
            errs.append(f"[{code} #{n}] EN title too long ({len(ten)}): {ten}")
        if FILLER_RE.search(tvi) or FILLER_RE.search(ten):
            errs.append(f"[{code} #{n}] Filler pattern in title: {tvi} | {ten}")
        nvi, nen = norm(tvi), norm(ten)
        if nvi in seen_vi:
            errs.append(f"[{code} #{n}] Duplicate VI title with #{seen_vi[nvi]}: {tvi}")
        seen_vi[nvi] = n
        if nen in seen_en:
            errs.append(f"[{code} #{n}] Duplicate EN title with #{seen_en[nen]}: {ten}")
        seen_en[nen] = n
        if "funnel_stage" in e:
            if e["funnel_stage"] not in AFF_STAGES:
                errs.append(f"[{code} #{n}] Invalid funnel_stage '{e['funnel_stage']}'")
            for f in ("angle", "revision", "link_plan"):
                if not str(e.get(f, "")).strip():
                    errs.append(f"[{code} #{n}] Affiliate field '{f}' missing")
            if e.get("link_plan") != "NO_LINK" and not str(e.get("product_category", "")).strip():
                errs.append(f"[{code} #{n}] Linked episode without product_category")
            if e.get("revision") not in ("GIU", "DOI_GOC", "THAY"):
                errs.append(f"[{code} #{n}] Invalid revision '{e.get('revision')}'")
    return errs

def render_channel_md(prefix: str, code: str, name_vi: str, name_en: str, data: dict) -> Path:
    meta = data.get("strategy", {})
    eps = data["episodes"]
    pillars = Counter(e["pillar"] for e in eps)
    psychs = Counter(e["psych"] for e in eps)
    done_cnt = sum(1 for e in eps if str(e.get("status", "")).startswith("DONE"))

    lines = [
        f"# LỘ TRÌNH 500 VIDEO CHUẨN V10.4 VIETNAM-FIRST VIRAL — {name_vi.upper()} ({code} / {name_en})",
        "",
        f"> **Chuẩn V10.4 — Vietnam-First Viral 10 Studio Độc Bản × Hybrid Explainer Phi-AI (`~55–60%` Quay Thật HD Không Lặp + `~35–40%` Mô Hình Code Đồng Bộ Ánh Sáng) (15/12/2026)** · **Ưu tiên Bùng Nổ Viral Việt Nam:** **Top {sum(1 for e in eps if e.get('v9_sprint'))} Tập Sát Thủ Viral Việt Nam (`v9_sprint: true`)** · **Tổng quy mô:** `500 video` (`450 Shorts 9:16` + `50 Video Dài Flagship 16:9 Soft CC`) · **Xuất ZIP-Only**.",
        "",
        "## 1. Chiến Lược Viral Việt Nam & Định Vị Độc Bản",
        f"- **Chân dung khán giả lõi:** {meta.get('audience', '')}",
        f"- **Định vị độc bản (Ranh giới không trùng 9 kênh khác):** {meta.get('boundary', '')}",
        f"- **Công thức tăng trưởng Shorts → Long (Funnel 9:1):** {meta.get('funnel', 'Shorts 48–62s nhịp cắt CapCut 1,2–2,4s + ≥75% ảnh/clip thật kéo tệp mới + Video Dài 10–14 phút Phim tài liệu cuốn hút gom 4.000 giờ xem & RPM cao.')}",
        f"- **Bản sắc Studio V9.6 (≥75% ảnh/clip thực tế + Edit CapCut Pro, 0% UI AI):** {meta.get('color_worlds', '')}",
        f"- **Trạng thái sản xuất hiện tại:** `{done_cnt}/500` tập đã dựng (giữ nguyên toàn bộ ZIP cũ).",
        "",
    ]

    sprint_eps = [e for e in eps if e.get("v9_sprint")]
    if sprint_eps:
        s_shorts = [e for e in sprint_eps if e["format"] == "SHORT"]
        s_longs = [e for e in sprint_eps if e["format"] == "LONG"]
        lines += [
            f"## 🔥 TOP {len(sprint_eps)} TẬP SÁT THỦ VIRAL VIỆT NAM V9.6 ({len(s_shorts)} SHORT + {len(s_longs)} LONG XU HƯỚNG HOT 2026–2027)",
            "",
            "| # | Mã tập | Định dạng | Tiêu đề VI (Viral Việt Nam · CTR cao) | Hook 0–1,8s & Ý tưởng Tư Liệu Thật / Thumbnail V9.6 |",
            "|---:|---|---|---|---|",
        ]
        for idx_s, e in enumerate(s_shorts + s_longs, 1):
            badge = "**LONG 16:9**" if e["format"] == "LONG" else "SHORT 9:16"
            st_badge = " ✅" if str(e.get("status", "")).startswith("DONE") else ""
            tvi = e["title_vi"].replace("|", "/")
            thumb = e.get("thumbnail_concept_v9", "")
            hk = e["hook_3s"].replace("|", "/")
            cell = f"{hk}" + (f" · **Thumb V9.6:** {thumb.replace('|', '/')}" if thumb else "")
            lines.append(f"| {idx_s:02d} | `{e['code']}`{st_badge} | {badge} | {tvi} | {cell} |")
        lines.append("")

    lines += [
        "## 2. Phân Bổ Trụ Cột Nội Dung & Đòn Bẩy Tâm Lý (500 Video)",
        "| Trụ cột nội dung (Pillar) | Số video | Tỷ trọng |",
        "|---|---:|---:|",
    ]
    for p, cnt in pillars.most_common():
        lines.append(f"| {p} | {cnt} | {cnt/5:.1f}% |")

    lines += [
        "",
        "| Đòn bẩy tâm lý YouTube (Psych Trigger) | Số video | Tỷ trọng |",
        "|---|---:|---:|",
    ]
    for p, cnt in psychs.most_common():
        lines.append(f"| {p} | {cnt} | {cnt/5:.1f}% |")

    aff = [e for e in eps if "funnel_stage" in e]
    if aff:
        sh = [e for e in aff if e["format"] == "SHORT"]
        lines += ["", f"## Kế hoạch Affiliate — đã lên lại {len(aff)}/500 tập", "",
                  "| Giai đoạn người mua (Shorts) | Số tập | Tỷ trọng |", "|---|---:|---:|"]
        for st in AFF_STAGES:
            c = sum(1 for e in sh if e["funnel_stage"] == st)
            lines.append(f"| {STAGE_VI[st]} | {c} | {c / max(len(sh), 1) * 100:.0f}% |")
        nolink = sum(1 for e in aff if e.get("link_plan") == "NO_LINK")
        rev = Counter(e.get("revision") for e in aff)
        lines += ["", f"- Tập thuần giá trị (không gắn link): **{nolink}** ({nolink / len(aff) * 100:.0f}%)",
                  f"- Giữ nguyên: **{rev.get('GIU', 0)}** · Đổi góc: **{rev.get('DOI_GOC', 0)}** · Thay mới: **{rev.get('THAY', 0)}**",
                  "- Link bản EN: chờ chủ kênh chọn chương trình affiliate (`EN_TBD`)."]

    for s_start, s_end, s_title in SEASON_LABELS:
        lines += [
            "",
            f"## {s_title}",
            "",
            "| # | Mã tập | Định dạng | Trụ cột | Tâm lý | Tiêu đề VI (Chuẩn người thật · CTR cao) | Tiêu đề EN (Zero-Translation US/UK) | Hook 3s & Bối cảnh Thế Giới Sống V6.0 |",
            "|---:|---|---|---|---|---|---|---|",
        ]
        for e in eps[s_start - 1 : s_end]:
            badge = "**LONG 16:9**" if e["format"] == "LONG" else "SHORT 9:16"
            raw_st = str(e.get("status", ""))
            if raw_st.startswith("DONE"):
                ver_tag = raw_st.replace("DONE_", "") if "_" in raw_st else "DONE"
                st = f" ✅`{ver_tag}`"
            elif raw_st == "IN_PROGRESS":
                st = " 🚧`WIP`"
            else:
                st = ""
            tvi = e["title_vi"].replace("|", "/")
            ten = e["title_en"].replace("|", "/")
            hk = f"{e['hook_3s']} *(Bối cảnh: {e['visual_world']})*".replace("|", "/")
            if "funnel_stage" in e:
                tag = f"{STAGE_VI[e['funnel_stage']]} · {e['angle']}" + (f" · 🛒 {e['product_category']}" if e.get("link_plan") != "NO_LINK" else " · không gắn link")
                tag += f" · mùa {e['season']}" if e.get("season") else ""
                hk = f"**[{tag}]** " + hk.replace("|", "/")
            lines.append(f"| {e['ep']:03d} | `{e['code']}`{st} | {badge} | {e['pillar']} | {e['psych']} | {tvi} | {ten} | {hk} |")

    out_md = BASE / f"{prefix}_{code}_LO_TRINH_500.md"
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out_md

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--channel", default=None, help="Audit/render single channel code (e.g. KH)")
    ap.add_argument("--master", action="store_true", help="Audit all 10 channels + cross-channel dedup + master index")
    args = ap.parse_args()

    targets = CHANNELS if not args.channel else [c for c in CHANNELS if c[1] == args.channel.upper()]
    all_errors = []
    global_vi, global_en = {}, {}
    summary_rows = []

    for prefix, code, name_vi, name_en, ch_rel in targets:
        jp = BASE / f"{prefix}_{code}_500.json"
        if not jp.exists():
            all_errors.append(f"[{code}] Missing JSON: {jp}")
            continue
        data = json.loads(jp.read_text(encoding="utf-8"))
        errs = validate_channel(code, data)
        if errs:
            all_errors.extend(errs[:25])
            if len(errs) > 25:
                all_errors.append(f"[{code}] ... and {len(errs)-25} more errors")
            continue

        # Cross-channel uniqueness check
        if args.master:
            for e in data["episodes"]:
                nvi = norm(e["title_vi"])
                nen = norm(e["title_en"])
                if nvi in global_vi:
                    all_errors.append(f"[CROSS-DUP VI] {code} #{e['ep']} collides with {global_vi[nvi]}: {e['title_vi']}")
                else:
                    global_vi[nvi] = f"{code} #{e['ep']}"
                if nen in global_en:
                    all_errors.append(f"[CROSS-DUP EN] {code} #{e['ep']} collides with {global_en[nen]}: {e['title_en']}")
                else:
                    global_en[nen] = f"{code} #{e['ep']}"

        md_path = render_channel_md(prefix, code, name_vi, name_en, data)
        done_cnt = sum(1 for e in data["episodes"] if str(e.get("status", "")).startswith("DONE"))
        print(f"[PASS 500/500] {code} ({name_vi}) -> {md_path.name} ({md_path.stat().st_size // 1024} KB · DONE={done_cnt})")
        summary_rows.append((prefix, code, name_vi, name_en, md_path.name, done_cnt, data.get("strategy", {}).get("boundary", "")))

    if all_errors:
        print(f"\nAUDIT FAILED ({len(all_errors)} errors):")
        for e in all_errors[:40]:
            print("  -", e)
        sys.exit(1)

    if args.master and len(summary_rows) == 10:
        idx_lines = [
            "# TỔNG QUAN LỘ TRÌNH MASTER 5.000 VIDEO — TOÀN BỘ 10 KÊNH YOUTUBE SONG NGỮ (CHUẨN V10.4)",
            "",
            "> **Cập nhật kiến trúc:** `15/12/2026` · **Tổng quy mô hệ sinh thái:** **10 Kênh × 500 Video = 5.000 Video Độc Bản** (`4.500 Shorts 9:16` + `500 Video Dài Flagship 16:9 Soft CC`) · **Chuẩn V10.4 Hybrid Explainer Phi-AI** (`~55–60%` Video/Ảnh Quay Thật HD Không Lặp + `~35–40%` Mô Hình Code Giải Thích 24fps Sub-Pixel Tự Nhiên) · **Kiểm định tự động:** `0 trùng lặp nội kênh`, `0 đụng hàng liên kênh`, `0 tiêu đề rác/sách giáo khoa`.",
            "",
            "## 1. Bảng Điều Phối 10 Kênh & File Lộ Trình Chi Tiết (1 → 500)",
            "",
            "| STT | Mã | Tên Kênh (VI / EN) | Quy mô | Đã dựng | Ranh giới độc bản & Bản sắc | File Lộ Trình 500 Video |",
            "|---:|---|---|---|---:|---|---|",
        ]
        for prefix, code, nvi, nen, mdn, done_cnt, bnd in summary_rows:
            idx_lines.append(f"| {prefix} | **{code}** | **{nvi}** / *{nen}* | 450 Short + 50 Long | `{done_cnt}/500` | {bnd} | [`{mdn}`]({mdn}) |")

        idx_lines += [
            "",
            "## 2. Chẩn Đoán & Cải Cách Tâm Lý Học So Với Lộ Trình Cũ (V3.2 / V5.1)",
            "1. **Nâng cấp toàn bộ 5 kênh mở rộng (`TT`, `SA`, `TN`, `QL`, `MB`) từ sách giáo khoa lên chuẩn Triệu View:** Xóa bỏ hoàn toàn các tiêu đề khô khan kiểu mục lục V3.2 (*\"Ngày công bố khác ngày có hiệu lực\"*, *\"Đo áo đang vừa\"*) → chuyển sang **Case Study có thật, Thí nghiệm tâm lý học kinh điển, Nghịch lý đời sống & Chi phí cơ hội cụ thể**.",
            "2. **Phễu tăng trưởng 9:1 chuẩn thuật toán YouTube 2026–2028:** Mỗi **9 Shorts 9:16** (đánh phủ rộng kéo Sub & đào tạo tệp khán giả) chốt bằng **1 Video Dài Flagship 16:9** (`10–18 phút`, `Soft CC`, `3 Thumbnail A/B Test`) hái RPM cao gấp 10–30× — tổng 500 video/kênh vận hành liền mạch suốt **2 năm không bao giờ cạn ý tưởng**.",
            "3. **Khóa ranh giới DNA 10 kênh tuyệt đối (0/5.000 trùng lặp):** `KH` (Vật lý/Hóa học/Thiên tai đời thường) ≠ `SH` (Cơ thể người/Y sinh/Động thực vật) ≠ `LK` (Mổ xẻ phần cứng/Mạch/Chip/Linh kiện); `TC` (Tiền cá nhân/Lừa đảo/Đầu tư) ≠ `QL` (Tâm lý công sở/Lãnh đạo/Đàm phán); `LS` (Bí ẩn lịch sử/Khảo cổ/Huyền thoại) ≠ `SA` (Ý tưởng sách kinh điển & Thí nghiệm tâm lý) ≠ `TN` (Địa chính trị/Kinh tế vĩ mô/Chuỗi cung ứng); `TT` (Thuật toán/AI/Mạng/Bảo mật) ≠ `MB` (Khoa học chất liệu vải/Tỷ lệ thẩm mỹ/An toàn Mẹ & Bé).",
            "4. **Bảo toàn 100% thành quả đã dựng:** Kênh `KH` giữ nguyên toàn bộ **40 tập V6.0 (`#081 → #120`)** đã duyệt, đồng thời nâng cấp đồng bộ `#001–#080` và mở rộng chiến lược `#121–#500`.",
            "5. **Gắn sẵn Bối Cảnh Thế Giới Sống V6.0 & Xuất ZIP-Only:** Toàn bộ 5.000 tập đều có sẵn Hook tâm lý 3 giây và Bối cảnh thế giới thực màu tự nhiên (0 nền tối AI, 0 bảng thanh bar, 0 thư mục giải nén tồn đọng).",
            "",
            "## 3. Lộ Trình Triển Khai Sản Xuất Đề Xuất (5 Tập / Đợt · ZIP-Only)",
            "- **Giai đoạn 1 (Ưu tiên cao nhất):** Khởi động tái dựng chuẩn V6.0 cho **Kênh 2 — `LS` (Bí Ẩn Bốn Phương `#001–#050`)** + tiếp nối **`KH` (`#121–#180`)**.",
            "- **Giai đoạn 2 (Mở rộng RPM cao):** Kích hoạt **`TC` (Tiền Bạc Dễ Hiểu)** & **`SH` (Sinh Học Quanh Mình)** & **`LK` (Linh Kiện Quanh Ta)**.",
            "- **Giai đoạn 3 (Phủ sóng hệ sinh thái 10 kênh):** Kích hoạt **`TT`, `SA`, `QL`, `TN`, `MB`** theo cùng động cơ Living-World V6.0 ZIP-Only.",
        ]
        master_md = BASE / "00_TONG_QUAN_5000_VIDEO.md"
        master_md.write_text("\n".join(idx_lines) + "\n", encoding="utf-8")
        print(f"\n[ALL 10 CHANNELS · 5,000/5,000 UNIQUE VIDEOS PASS!] -> {master_md}")

if __name__ == "__main__":
    main()
