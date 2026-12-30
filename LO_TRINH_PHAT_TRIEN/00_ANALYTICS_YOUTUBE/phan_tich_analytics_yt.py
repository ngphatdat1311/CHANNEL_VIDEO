#!/usr/bin/env python3
"""
Trình phân tích YouTube Studio Analytics CSV tự động (Chuẩn Hệ Thống V10.4)
- Không cần thư viện ngoài (chỉ dùng Python 3 standard library).
- Hỗ trợ cả file xuất YouTube Studio tiếng Việt lẫn tiếng Anh (Table data.csv / Dữ liệu bảng.csv).
- Xuất báo cáo hành động trực tiếp tại: 00_ANALYTICS_YOUTUBE/BAO_CAO_ANALYTICS.md
- Tích hợp đề xuất gạch đầu dòng rút kinh nghiệm theo dữ liệu thật để nạp vào `01_KENH/<MÃ>_<TÊN>/BAI_HOC_KENH.md`!
"""

import csv
import glob
import os
import re
import sys
from datetime import datetime


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_MD = os.path.join(BASE_DIR, "BAO_CAO_ANALYTICS.md")


def clean_num(val):
    if val is None:
        return 0.0
    s = str(val).strip()
    if not s or s in ("-", "—", "N/A"):
        return 0.0
    s = s.replace("%", "").replace("\u00a0", "").replace(" ", "")
    # Xử lý định dạng số có dấu phẩy/chấm: 1,234.56 hoặc 1.234,56 hoặc 4,8
    if "," in s and "." in s:
        if s.rfind(",") > s.rfind("."):
            s = s.replace(".", "").replace(",", ".")
        else:
            s = s.replace(",", "")
    elif "," in s:
        parts = s.split(",")
        if len(parts) == 2 and len(parts[1]) <= 2:
            s = s.replace(",", ".")
        else:
            s = s.replace(",", "")
    try:
        return float(s)
    except ValueError:
        return 0.0


def parse_duration_sec(val):
    if not val:
        return 0
    s = str(val).strip()
    if ":" in s:
        parts = [p for p in s.split(":") if p.isdigit()]
        nums = [int(p) for p in parts]
        if len(nums) == 3:
            return nums[0] * 3600 + nums[1] * 60 + nums[2]
        if len(nums) == 2:
            return nums[0] * 60 + nums[1]
    return int(clean_num(s))


def find_col(headers, patterns):
    for h in headers:
        hl = h.strip().lower()
        for p in patterns:
            if re.search(p, hl):
                return h
    return None


def analyze_csv(csv_path):
    rows = []
    with open(csv_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames or []
        col_title = find_col(headers, [r"video title", r"tiêu đề video", r"^title$", r"^tiêu đề$", r"content", r"nội dung"])
        col_views = find_col(headers, [r"^views$", r"^lượt xem$", r"views", r"lượt xem"])
        col_impr = find_col(headers, [r"^impressions$", r"^số lượt hiển thị$", r"impressions", r"lượt hiển thị"])
        col_ctr = find_col(headers, [r"click-through rate", r"tỷ lệ nhấp", r"\bctr\b"])
        col_avg_pct = find_col(headers, [r"average percentage viewed", r"tỷ lệ phần trăm trung bình", r"stayed to watch", r"tiếp tục xem"])
        col_avg_dur = find_col(headers, [r"average view duration", r"thời lượng xem trung bình"])
        col_subs = find_col(headers, [r"^subscribers$", r"^người đăng ký$", r"subscribers", r"người đăng ký"])
        col_len = find_col(headers, [r"^duration$", r"^thời lượng$", r"video length"])

        for r in reader:
            title = (r.get(col_title) or "").strip() if col_title else ""
            if not title or title.lower() in ("total", "tổng", "tổng cộng"):
                continue
            views = int(clean_num(r.get(col_views))) if col_views else 0
            impr = int(clean_num(r.get(col_impr))) if col_impr else 0
            ctr = clean_num(r.get(col_ctr)) if col_ctr else 0.0
            avg_pct = clean_num(r.get(col_avg_pct)) if col_avg_pct else 0.0
            avg_dur = (r.get(col_avg_dur) or "").strip() if col_avg_dur else ""
            subs = int(clean_num(r.get(col_subs))) if col_subs else 0
            vid_len = parse_duration_sec(r.get(col_len)) if col_len else 0
            is_short = (0 < vid_len <= 180) or ("#shorts" in title.lower())
            rows.append({
                "title": title,
                "views": views,
                "impr": impr,
                "ctr": ctr,
                "avg_pct": avg_pct,
                "avg_dur": avg_dur,
                "subs": subs,
                "is_short": is_short,
            })
    return rows


def format_report(csv_files):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [
        "# BÁO CÁO PHÂN TÍCH YOUTUBE ANALYTICS V12.1",
        "",
        f"- **Cập nhật lúc:** {now}",
        f"- **Số file CSV đã quét (gốc + 10 Channel Pods):** {len(csv_files)}",
        "",
    ]

    if not csv_files:
        lines.extend([
            "> Chưa tìm thấy file `.csv` nào trong thư mục `00_ANALYTICS_YOUTUBE/`.",
            "> Hãy xuất `Table data.csv` (hoặc `Dữ liệu bảng.csv`) từ YouTube Studio → đổi tên theo mã kênh (`KH_VI.csv`, `LS_VI.csv`, `KH_EN.csv`...) rồi thả vào thư mục này và chạy lại script.",
        ])
        return "\n".join(lines) + "\n"

    for path in sorted(csv_files):
        name = os.path.basename(path)
        channel_tag = os.path.splitext(name)[0]
        rows = analyze_csv(path)
        lines.append(f"---")
        lines.append(f"## Kênh / Tệp: `{channel_tag}` ({len(rows)} video)")
        lines.append("")

        if not rows:
            lines.append("_Không đọc được dữ liệu video hợp lệ trong file CSV này._\n")
            continue

        total_views = sum(r["views"] for r in rows)
        total_subs = sum(r["subs"] for r in rows)
        valid_ctr = [r["ctr"] for r in rows if r["ctr"] > 0]
        valid_ret = [r["avg_pct"] for r in rows if r["avg_pct"] > 0]
        avg_ctr = (sum(valid_ctr) / len(valid_ctr)) if valid_ctr else 0.0
        avg_ret = (sum(valid_ret) / len(valid_ret)) if valid_ret else 0.0

        lines.append(f"- **Tổng lượt xem:** {total_views:,} · **Tổng đăng ký mới:** {total_subs:+,}")
        lines.append(f"- **CTR trung bình:** {avg_ctr:.2f}% · **Tỷ lệ xem trung bình:** {avg_ret:.1f}%")
        lines.append("")

        # Top 5 video tốt nhất
        top5 = sorted(rows, key=lambda x: (x["views"], x["avg_pct"]), reverse=True)[:5]
        lines.append("### 1. Top Video Hiệu Quả Nhất (Nhân bản DNA sang tập sau)")
        lines.append("| Video | Lượt xem | Hiển thị | CTR | Giữ chân | Sub |")
        lines.append("|---|---:|---:|---:|---:|---:|")
        for r in top5:
            t = r["title"].replace("|", "/")[:68]
            lines.append(f"| {t} | {r['views']:,} | {r['impr']:,} | {r['ctr']:.1f}% | {r['avg_pct']:.1f}% | {r['subs']:+d} |")
        lines.append("")

        # Cảnh báo Thumbnail (CTR thấp dù có lượt hiển thị)
        low_ctr = [r for r in rows if r["impr"] >= 200 and 0 < r["ctr"] < 4.0]
        low_ctr.sort(key=lambda x: x["impr"], reverse=True)
        lines.append("### 2. Ưu Tiên Test Thumbnail A/B (Hiển thị >= 200 nhưng CTR < 4.0%)")
        if low_ctr:
            for r in low_ctr[:5]:
                lines.append(f"- **{r['title'][:75]}** — Hiển thị: {r['impr']:,}, CTR: **{r['ctr']:.1f}%**, Views: {r['views']:,} → *Đề xuất chạy Test & Compare 2-3 mẫu Thumbnail + rút gọn tiêu đề.*")
        else:
            lines.append("- Không có cảnh báo CTR thấp đáng kể (hoặc file chưa có cột Impressions/CTR).")
        lines.append("")

        # Cảnh báo Hook / Giữ chân thấp
        low_ret = [
            r for r in rows
            if r["views"] >= 50 and r["avg_pct"] > 0 and (
                (r["is_short"] and r["avg_pct"] < 65.0) or (not r["is_short"] and r["avg_pct"] < 40.0)
            )
        ]
        low_ret.sort(key=lambda x: x["avg_pct"])
        lines.append("### 3. Cảnh Báo Hook / Giữ Chân Thấp (Cần sửa nhịp 5 giây đầu ở tập sau)")
        if low_ret:
            for r in low_ret[:5]:
                kind = "Short" if r["is_short"] else "Long"
                lines.append(f"- **[{kind}] {r['title'][:72]}** — Giữ chân: **{r['avg_pct']:.1f}%** ({r['avg_dur'] or 'N/A'}), Views: {r['views']:,}")
        else:
            lines.append("- Không có cảnh báo giữ chân thấp đáng kể (hoặc chưa có cột % xem trung bình).")
        lines.append("")

        # V10.4: Tự sinh đề xuất bài học dữ liệu thật cho BAI_HOC_KENH.md
        ch_match = re.match(r"^(KH|LS|SH|LK|TC|TT|SA|TN|QL|MB)(?:_|-|\s|$)", channel_tag.upper())
        ch_label = ch_match.group(1) if ch_match else channel_tag.upper()
        lines.append(f"### 4. Gợi Ý Nạp Vào `BAI_HOC_KENH.md` Kênh `{ch_label}` (V10.4 Data-Driven Loop)")
        if top5:
            best = top5[0]
            lines.append(f"- **Nhân bản công thức thắng:** Chủ đề `\"{best['title'][:65]}\"` đạt **{best['views']:,} views** (giữ chân {best['avg_pct']:.1f}%, CTR {best['ctr']:.1f}%) — ưu tiên giữ đúng góc hook & nhịp cắt này ở tập tiếp theo.")
        if low_ctr:
            lines.append(f"- **Tối ưu Thumbnail CTR (< 4,0%):** Có **{len(low_ctr)} video** hiển thị cao nhưng CTR thấp — kiểm tra lại cỡ chữ 1–3 từ ở kích thước mobile (`168×94px`) và tăng độ tương phản chủ thể thực tế.")
        if low_ret:
            lines.append(f"- **Gia cố 3 giây đầu & mô hình giải thích V10.4:** Có **{len(low_ret)} video** tụt giữ chân — rút gọn câu mở, đẩy cảnh quay thật + mô hình code giải thích phi-AI xuất hiện sớm hơn ở giây 4–12.")
        if not low_ctr and not low_ret:
            lines.append(f"- **Hiệu suất ổn định:** CTR trung bình **{avg_ctr:.2f}%** · giữ chân **{avg_ret:.1f}%** — tiếp tục duy trì lịch `3 Short + 1 Long/tuần` và A/B test 3 mẫu Thumbnail cho Video Dài.")
        lines.append("")

    return "\n".join(lines) + "\n"


def main():
    target_dir = sys.argv[1] if len(sys.argv) > 1 else BASE_DIR
    csv_files = list(glob.glob(os.path.join(target_dir, "*.csv")))
    # V12.1: Also auto-discover Studio CSVs inside all 10 Channel Pods (01_KENH/*/HOC_TAP/ANALYTICS_CSV/*.csv)
    if target_dir == BASE_DIR:
        kenh_glob = os.path.join(os.path.dirname(BASE_DIR), "01_KENH", "*", "HOC_TAP", "ANALYTICS_CSV", "*.csv")
        for p in sorted(glob.glob(kenh_glob)):
            if p not in csv_files:
                csv_files.append(p)
    report = format_report(csv_files)
    out_path = os.path.join(target_dir, "BAO_CAO_ANALYTICS.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"OK: Đã xuất báo cáo V12.1 cho {len(csv_files)} file CSV -> {out_path}")


if __name__ == "__main__":
    main()
