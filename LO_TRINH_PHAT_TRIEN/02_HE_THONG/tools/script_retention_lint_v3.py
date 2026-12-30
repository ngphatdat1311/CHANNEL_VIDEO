#!/usr/bin/env python3
"""
script_retention_lint_v3.py — V3.1 Automated Vietnamese Spoken-Script & Viral Retention Linter (Đợt 1/5 Gate).

Checks any script (.txt/.md/.json) or subtitle (.srt) BEFORE TTS/editing:
  1. Word count & estimated duration at natural 4.35 w/s (Short gold zone: 48–58s / 205–245w; Long: 2,650–3,000w).
  2. First 2.5s Hook check (blocks cliché dead-view openings + evaluates VN Viral Hook Power signals).
  3. 100% Vietnamese spoken-language filter (flags AI essay phrases + banned recycled catchphrases).
  4. Sawtooth Re-Hook rhythm check (ensures mid-video pattern interrupts & prevents breathless >32-word sentences).
  5. Ending Retention check (blocks legacy V5.1 "bình luận bên dưới và đăng ký kênh" outro).
  6. Track & TTS safety checks (AFF BUILD_AUDIENCE zero-link guard for MB/LK/SA, LS status label, raw TTS symbol traps).

Usage:
  python3 02_HE_THONG/tools/script_retention_lint_v3.py --file script.txt --format short --channel SH
  python3 02_HE_THONG/tools/script_retention_lint_v3.py --file KICH_BAN_V12/KH_NGAY_021_V12/KH_NGAY_021_V12.json --format short --channel KH
"""
import argparse
import json
import re
import sys
from pathlib import Path

AFF_CHANNELS = {"MB", "LK", "SA"}

DEAD_HOOK_PATTERNS = [
    (r"\bchào mừng các bạn\b", "Mở bài sáo rỗng 'Chào mừng các bạn' (mất 50% người xem trong 2 giây đầu)"),
    (r"\bhôm nay chúng ta\b", "Mở bài giảng bài 'Hôm nay chúng ta...'"),
    (r"\bcó bao giờ bạn tự hỏi\b", "Hook quá cũ 'Có bao giờ bạn tự hỏi...'"),
    (r"\btrong video (hôm nay|này)\b", "Mở bài giới thiệu thừa 'Trong video hôm nay...'"),
    (r"\btheo các nhà khoa học\b", "Mở đầu bằng cụm hàn lâm 'Theo các nhà khoa học' — hãy đưa dẫn chứng vào giữa video!"),
    (r"\bxin chào mọi người\b", "Lời chào thừa ở giây 0:00"),
]

AI_PROSE_PATTERNS = [
    (r"\bthứ nhất là\b", "Văn liệt kê bài luận 'thứ nhất là'"),
    (r"\bthứ hai là\b", "Văn liệt kê bài luận 'thứ hai là'"),
    (r"\bthứ ba là\b", "Văn liệt kê bài luận 'thứ ba là'"),
    (r"\bđiều thú vị là\b", "Văn dịch AI 'điều thú vị là'"),
    (r"\bđáng chú ý là\b", "Văn báo cáo AI 'đáng chú ý là'"),
    (r"\bkhông chỉ\b.{1,45}\bmà còn\b", "Cấu trúc dịch AI 'không chỉ... mà còn...'"),
    (r"\btổng kết lại\b", "Văn bài luận 'tổng kết lại'"),
    (r"\btóm lại là\b", "Văn bài luận 'tóm lại là'"),
    (r"\bhãy cùng (nhau )?khám phá\b", "Câu chuyển cảnh AI cũ 'hãy cùng khám phá'"),
    (r"\bchúng ta có thể thấy rằng\b", "Văn tiểu luận 'chúng ta có thể thấy rằng'"),
]

BANNED_CATCHPHRASES = [
    (r"\bthắng đời 1\s*:\s*0\b", "Catchphrase bị cấm lặp 'thắng đời 1:0' (OWNER_RULES)"),
    (r"\bvãi cả chưởng\b", "Catchphrase bị cấm lặp 'vãi cả chưởng'"),
    (r"\btuyệt đối điện ảnh\b", "Catchphrase bị cấm lặp 'tuyệt đối điện ảnh'"),
    (r"\bchấn động toàn cầu\b|\bsốc toàn tập\b", "Cụm clickbait sáo rỗng 'chấn động/sốc toàn tập'"),
]

LEGACY_OUTRO_PATTERNS = [
    (r"bình luận bên dưới.*đăng ký kênh", "Outro cũ V5.1 'bình luận bên dưới và đăng ký kênh' — đổi sang Seamless Loop / Identity Split / Cliffhanger / Mic-Drop!"),
    (r"đừng quên (nhấn |bấm )?(like|thích|đăng ký)", "CTA xin like/sub rập khuôn cuối Shorts làm tụt retention 2 giây cuối"),
    (r"hẹn gặp lại (các bạn )?ở video", "Lời chào tạm biệt lê thê cuối video"),
]

AFF_FORBIDDEN_PATTERNS = [
    (r"\b(link|bấm|nhấn|click)\s+(vào\s+)?giỏ hàng\b", "Kênh AFF đang ở pha BUILD_AUDIENCE (links_enabled=false): CẤM kêu gọi bấm giỏ hàng!"),
    (r"\blink\s+(mua|sản phẩm|ở mô tả|bên dưới|shopee|tiktok)\b", "Kênh AFF đang ở pha BUILD_AUDIENCE (links_enabled=false): CẤM gắn/nhắc link mua hàng!"),
    (r"\bmã giảm giá\b|\bvoucher\b|\bchốt đơn\b", "Kênh AFF đang ở pha BUILD_AUDIENCE: CẤM ngôn ngữ chốt đơn/mã giảm giá!"),
]

REHOOK_MARKERS = re.compile(
    r"\b(nhưng|khoan đã|tưởng|ai ngờ|sự thật là|nhưng mà|đỉnh điểm|ngược lại|cú lật|bí mật|"
    r"vậy tại sao|vì sao|vậy làm sao|chưa hết|thậm chí|hóa ra|đáng sợ hơn|nghịch lý|đó là lý do|nguyên nhân)\b|\?",
    re.IGNORECASE,
)

HOOK_POWER_MARKERS = re.compile(
    r"\d+|(\?)|(!)|\b(tại sao|vì sao|đừng|sai lầm|sự thật|bạn|nhà bạn|tưởng|nguy hiểm|bí mật|"
    r"không bao giờ|không hề|mất tiền|lừa|cẩn thận|nhìn kỹ|bốc khói|nhưng|chết người|bùng lên)\b",
    re.IGNORECASE,
)

RAW_TTS_TRAP_RE = re.compile(r"\b\d+(?:[.,]\d+)?\s*(?:kWh|MWh|mAh|km/h|m/s|°C|°F|µm|hPa|Mbps)\b|\b(?:CO2|H2O|mRNA|USB-C|MOSFET|IGBT)\b")


def extract_spoken_text(path: Path) -> tuple[str, str]:
    """Return (display_text, tts_text_if_available)."""
    raw = path.read_text(encoding="utf-8")
    suf = path.suffix.lower()
    if suf == ".json":
        data = json.loads(raw)
        lines = data.get("lines") or []
        disp = " ".join(str(ln.get("text_display") or ln.get("text") or "").strip() for ln in lines if isinstance(ln, dict))
        tts = " ".join(str(ln.get("text_tts") or "").strip() for ln in lines if isinstance(ln, dict))
        if not disp:
            disp = str(data.get("script_spoken_vi") or data.get("spoken_text") or "")
        return disp.strip(), tts.strip()
    if suf == ".srt":
        lines = []
        for ln in raw.splitlines():
            s = ln.strip()
            if not s or s.isdigit() or "-->" in s:
                continue
            lines.append(s)
        t = " ".join(lines)
        return t, ""
    kept = []
    for ln in raw.splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or s.startswith(">") or s.startswith("|") or s.startswith("```"):
            continue
        kept.append(re.sub(r"[*_`]", "", s))
    return " ".join(kept), ""


def split_sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?…])\s+|\s+—\s+", text.strip())
    return [p.strip() for p in parts if p.strip()]


def lint_script(text: str, fmt: str = "short", channel: str = "", tts_text: str = "") -> dict:
    fails: list[str] = []
    warns: list[str] = []
    ch = channel.upper()

    words = re.findall(r"[0-9A-Za-zÀ-ỹ]+(?:[.,/%°+-][0-9A-Za-zÀ-ỹ]+)*", text)
    wc = len(words)
    est_s = round(wc / 4.35, 1)

    # 1. Word count & estimated pacing
    if fmt == "short":
        if wc > 265:
            fails.append(f"OVER_LENGTH_SHORT: {wc} từ (~{est_s}s > 60s) — V3/Dữ liệu YouTube thật cấm Short > 60s; rút gọn về 205–238 từ (~48–56s)!")
        elif wc > 245:
            warns.append(f"NEAR_60S_SHORT: {wc} từ (~{est_s}s) — hơi sát mốc 60s, nên gọt xuống ~220–235 từ để bật Seamless Loop.")
        elif wc < 155:
            warns.append(f"TOO_SHORT: {wc} từ (~{est_s}s) — hơi ngắn, cân nhắc bổ sung 1 Twist/Ví dụ đời thực.")
    else:
        if wc < 2200:
            warns.append(f"LONG_SHORT_WC: {wc} từ (~{round(est_s/60,1)} phút) — Long mục tiêu 2,650–3,000 từ (10–12 phút).")
        elif wc > 3350:
            warns.append(f"LONG_HEAVY_WC: {wc} từ (~{round(est_s/60,1)} phút) — kiểm tra lại nhịp gọn từng chương.")

    # 2. First 2.5s Hook check (preserve punctuation like ? and ! in first ~140 chars / 24 words)
    raw_tokens = text.split()
    hook_txt = " ".join(raw_tokens[:24])
    hook_low = hook_txt.lower()
    for pat, msg in DEAD_HOOK_PATTERNS:
        if re.search(pat, hook_low, re.IGNORECASE):
            fails.append(f"DEAD_HOOK_2.5S: {msg}")
    hook_signals = len(HOOK_POWER_MARKERS.findall(hook_txt))
    if wc >= 30 and hook_signals == 0:
        warns.append("WEAK_HOOK_2.5S: 2.5 giây đầu thiếu móc câu (số liệu, câu hỏi, đối lập hoặc gọi trực tiếp 'bạn/nhà bạn') — cân nhắc viết sắc hơn!")

    # 3. Vietnamese spoken filter (AI prose + banned recycled catchphrases)
    low = text.lower()
    ai_hits = 0
    for pat, msg in AI_PROSE_PATTERNS:
        m = re.findall(pat, low, re.IGNORECASE)
        if m:
            ai_hits += len(m)
            warns.append(f"AI_PROSE ({len(m)}×): {msg}")
    if ai_hits >= 3:
        fails.append(f"TOO_MUCH_AI_PROSE: Phát hiện {ai_hits} cụm văn bài luận/AI — viết lại bằng văn nói Việt Nam tự nhiên!")

    for pat, msg in BANNED_CATCHPHRASES:
        if re.search(pat, low, re.IGNORECASE):
            fails.append(f"BANNED_CATCHPHRASE: {msg}")

    # 4. Sawtooth Re-Hook rhythm & sentence breathability check
    sents = split_sentences(text)
    long_sents = [s for s in sents if len(s.split()) > 32]
    if long_sents:
        warns.append(f"LONG_SENTENCE ({len(long_sents)} câu > 32 từ): Tách nhỏ để giọng 1.00× có nhịp nhấn (VD: '{long_sents[0][:65]}…')")

    mid_raw = " ".join(raw_tokens[18:-20]) if len(raw_tokens) > 50 else text
    rehook_hits = len(REHOOK_MARKERS.findall(mid_raw))
    if fmt == "short" and wc >= 140 and rehook_hits < 2:
        warns.append(f"FLAT_MID_RETENTION: Phần thân chỉ có {rehook_hits} điểm bẻ lái/re-hook (mục tiêu ≥ 2–3 cụm như 'nhưng', 'khoan đã', 'sự thật là', câu hỏi) để giữ nhịp Sawtooth.")
    elif fmt == "long" and wc >= 1500 and rehook_hits < 12:
        warns.append(f"FLAT_LONG_RETENTION: Video Long chỉ có {rehook_hits} điểm bẻ lái/re-hook — nên bổ sung chuyển mạch mỗi 60–90s.")

    # 5. Ending Retention check (last 35 words)
    tail_txt = " ".join(words[-35:]).lower()
    for pat, msg in LEGACY_OUTRO_PATTERNS:
        if re.search(pat, tail_txt, re.IGNORECASE):
            fails.append(f"LEGACY_OUTRO: {msg}")

    # 6. Channel & Track-specific compliance checks
    if ch == "LS":
        if not any(lbl in low for lbl in ("truyền thuyết", "chưa có lời giải", "đã được giải thích")):
            warns.append("LS_LABEL_MISSING: Kênh LS nên gắn rõ 1 nhãn sau Hook ('Truyền thuyết' / 'Chưa có lời giải' / 'Đã được giải thích').")
    if ch in AFF_CHANNELS:
        for pat, msg in AFF_FORBIDDEN_PATTERNS:
            if re.search(pat, low, re.IGNORECASE):
                fails.append(f"AFF_POLICY_VIOLATION: {msg}")

    # 7. Raw TTS pronunciation trap advisory (if text_tts provided explicitly)
    if tts_text:
        traps = sorted(set(RAW_TTS_TRAP_RE.findall(tts_text)))
        if traps:
            warns.append(f"TTS_SYMBOL_TRAPS ({len(traps)}): text_tts còn ký hiệu chưa phiên âm ({', '.join(traps[:6])}) — voiceover_studio_v9.py V12.1 sẽ tự chuẩn hóa nhưng nên kiểm tai kỹ!")

    return {
        "word_count": wc,
        "estimated_duration_s": est_s,
        "sentences": len(sents),
        "hook_power_signals": hook_signals,
        "rehook_markers": rehook_hits,
        "fails": fails,
        "warns": warns,
        "passed": len(fails) == 0,
    }


def main():
    ap = argparse.ArgumentParser(description="V3.1 Spoken-Script & Viral Retention Linter")
    ap.add_argument("--file", required=True, help="Path to script (.txt/.md/.json) or subtitle (.srt)")
    ap.add_argument("--format", choices=("short", "long"), default="short")
    ap.add_argument("--channel", default="", help="Optional channel code (KH..MB)")
    ap.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = ap.parse_args()

    p = Path(args.file)
    if not p.exists():
        print(f"[ERROR] File not found: {p}", file=sys.stderr)
        sys.exit(2)

    txt, tts_txt = extract_spoken_text(p)
    res = lint_script(txt, fmt=args.format, channel=args.channel, tts_text=tts_txt)
    if args.json:
        print(json.dumps({"file": str(p), "format": args.format, "channel": args.channel.upper(), **res}, ensure_ascii=False, indent=2))
        sys.exit(0 if res["passed"] else 1)

    print(f"=== V3.1 SCRIPT RETENTION LINT ({args.format.upper()}{' · ' + args.channel.upper() if args.channel else ''}) ===")
    print(
        f"File: {p.name} | Words: {res['word_count']} | Est @4.35w/s: {res['estimated_duration_s']}s | "
        f"Sentences: {res['sentences']} | HookSignals: {res['hook_power_signals']} | ReHooks: {res['rehook_markers']}"
    )
    for f in res["fails"]:
        print(f"  [FAIL] {f}")
    for w in res["warns"]:
        print(f"  [WARN] {w}")
    if res["passed"] and not res["warns"]:
        print("  [PASS] 0 FAIL · 0 WARN — Kịch bản đạt chuẩn Văn nói & Nhịp Retention V3.1!")
    elif res["passed"]:
        print(f"  [PASS WITH WARN] 0 FAIL · {len(res['warns'])} WARN")
    else:
        print(f"  [BLOCKED] {len(res['fails'])} FAIL · {len(res['warns'])} WARN")
    sys.exit(0 if res["passed"] else 1)


if __name__ == "__main__":
    main()
