#!/usr/bin/env python3
"""Bộ kiểm định tự động V12.0 (2026-12-17) — Auto-QA YPP 2026+ cho toàn bộ 10 kênh (Shorts & Long).

Kiểm định đầy đủ các cổng bắt buộc V12.0:
  1. --srt        : Phụ đề hiển thị (1 dòng Shorts, nhịp nói, chống văn phong AI cliché, chống Outro khuôn mẫu lặp lại)
  2. --tts-srt    : File SRT phiên âm gửi tool TTS (phiên âm 100% đơn vị/số/từ viết tắt)
  3. --seo        : File noi_dung_dang_vi.txt / publishing_en.txt (tiêu đề, mô tả, hashtag, track YPP/AFF)
  4. --layout     : File layout_boxes.json (Safe-Zone, 0 va chạm, OUTRO_NO_LOGO)
  5. --banner     : Kích thước Banner PNG (2560x1440)
  6. --audio-timing: Nhịp nói, atempo >= 0.95, -14 LUFS, khóa 1 model TTS duy nhất/tập
  7. --copyright  : Rà soát bản quyền YouTube 3 tầng + đối chiếu credit trong --seo
  8. --media-dir  : Chất lượng HD/4K & chống lặp <= 2 lần/asset
  9. --thumbnail  : [V12 NEW] Khóa cứng tỷ lệ 9:16 (>=1080x1920) cho Short, 16:9 (>=1280x720) cho Long, <= 2MB
 10. --claims     : [V12 NEW] Kiểm định Fact-Check Audit Trail (>= 2 URL nguồn thật trong nguon_claim.md)
 11. --video      : [V12 NEW] Quét MP4 thực tế (độ phân giải/FPS/A-V sync, chặn nền tối xanh navy AI & nghi vấn HUD Pill)

Mã thoát: 0 = PASS (0 lỗi FAIL), 1 = FAIL (chặn xuất).
"""
import argparse
import json
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

TOKENS_PATH = Path(__file__).resolve().parents[1] / 'config' / 'design_tokens.json'

FORBIDDEN_VI_TEXTBOOK = [
    'đáng chú ý',
    'triệt tiêu nguy cơ',
    'cỗ máy trực tiếp thực hiện mọi hoạt động sống',
    'tính trạng duy nhất',
    'duy trì một điện trường đều',
    'tích trữ điện dung ổn định',
    'độ bách phân',
    'độ centigrade',
    'độ phần trăm',
    'trong thế giới hiện đại ngày nay',
    'thứ nhất là',
    'thứ hai là',
    'thứ ba là',
]

# V9.0 Hard FAIL anti-copy-paste cliché ban (Owner Directive 2026-12-10)
V9_FORBIDDEN_CLICHES = [
    'cơm nước gì chưa',
    'thắng đời 1:0',
    'vãi cả chưởng',
    'tới công chuyện',
    'ủa alo',
    'ảo thật đấy',
    'bục giảng',
    'cô năm',
    'anh ba',
]

FORBIDDEN_EN_AI_CLICHE = [
    'have you ever wondered',
    'in this episode of',
    'the physical body you inhabit',
    'join science decoded',
    'join life around us',
    'join components around us',
    'beneath the glass lies',
    'biological capacitor',
    "let's dive in",
    'in conclusion',
]

# Các cụm nút bấm cứng không được nhồi vào cue lời kể nội dung
HARD_CTA_LEAK_PATTERNS = [
    r'THÍCH VIDEO\s*/\s*ĐĂNG KÝ',
    r'LIKE\s*/\s*SUBSCRIBE',
    r'SINH HỌC QUANH MÌNH$',
    r'KHOA HỌC GIẢI MÃ$',
    r'LINH KIỆN QUANH TA$',
    r'TIỀN BẠC DỄ HIỂU$',
    r'BÍ ẨN BỐN PHƯƠNG$',
    r'THẾ GIỚI THUẬT TOÁN$',
    r'ĐỌC SÁCH CÙNG MÌNH$',
    r'TIN RÕ MỖI NGÀY$',
    r'QUẢN LÝ DỄ HIỂU$',
    r'MẸ BÉ MẶC ĐẸP$',
]

# Từ ghép phổ biến tiếng Việt không được xẻ đôi qua 2 dòng phụ đề
VI_COMPOUND_PAIRS = {
    ('dày', 'đặc'), ('thông', 'minh'), ('mạch', 'máu'), ('nhiệt', 'độ'),
    ('điện', 'trở'), ('tài', 'chính'), ('truyền', 'thuyết'), ('lịch', 'sử'),
    ('cơ', 'thể'), ('tế', 'bào'), ('điện', 'áp'), ('dòng', 'điện'),
    ('nguyên', 'lý'), ('hiện', 'tượng'), ('khoa', 'học'), ('sinh', 'học'),
    ('linh', 'kiện'), ('bước', 'ra'), ('lớp', 'áo'), ('nguy', 'hiểm'),
    ('an', 'toàn'), ('bí', 'ẩn'), ('lừa', 'đảo'), ('lạm', 'phát'),
    ('thuật', 'toán'), ('quản', 'lý'), ('thời', 'sự'), ('chất', 'liệu'),
}

DANGLING_END_VI = {'của', 'và', 'nhưng', 'vì', 'nên', 'để', 'với', 'tại', 'trong', 'trên', 'là', 'mà', 'các', 'những', 'một'}
DANGLING_END_EN = {'the', 'a', 'an', 'of', 'to', 'in', 'on', 'at', 'with', 'for', 'and', 'but', 'or', 'that', 'which'}

EPISODE_CODE_RE = re.compile(
    r'(\|\s*(Science Decoded|Life Around Us|Components Around Us|Electronics Explained|Money Made Clear|World Mysteries Decoded|World of Algorithms|Read and Reflect|News in Context|Management Made Clear|Style for Mum and Little Ones)|\b(KH|LK|SH|TC|LS|TT|SA|TN|QL|MB)[-_]?(S|L|NGAY|LONG)?[-_]?\d{2,3}\b|#\d{2,3}\b|\bEP\.?\s*\d+)',
    re.IGNORECASE,
)

FORBIDDEN_PLATFORMS_RE = re.compile(r'\b(tiktok|tik tok|facebook|instagram|fb reels|ig reels|shopee|web bio|link bio|meta threads|threads app)\b', re.IGNORECASE)
# V6.3: kênh Affiliate (MB, LK, SA) được phép nhắc YouTube/TikTok/Shopee/Facebook Reels; vẫn cấm Instagram/Threads/link-bio.
AFF_FORBIDDEN_PLATFORMS_RE = re.compile(r'\b(instagram|ig reels|web bio|link bio|meta threads|threads app)\b', re.IGNORECASE)
AFF_DISCLOSURE_RE = re.compile(r'(tiếp thị liên kết|liên kết tiếp thị|affiliate|hoa hồng|commission)', re.IGNORECASE)
AFF_SHOPPING_RE = re.compile(r'(shopee\.vn|s\.shopee|shope\.ee|vt\.tiktok|tiktok shop|giỏ hàng|gắn giỏ|link mua|mua tại link|mua ngay|amzn\.|amazon\.com|lazada\.vn|affiliate link|shop now|buy now)', re.IGNORECASE)
AFF_RISKY_CLAIM_RE = re.compile(r'(giảm\s*\d+\s*%|flash sale|chỉ còn \d+|số lượng có hạn|tốt nhất thế giới|100% an toàn|cam kết hiệu quả|\d+\s*% off|limited stock|guaranteed|100% safe|best in the world|works for everyone)', re.IGNORECASE)


def aff_links_enabled() -> bool:
    """V7.0: giai đoạn xây kênh (BUILD_AUDIENCE) thì links_enabled=false → chưa gắn link, chưa cần dòng công bố."""
    try:
        tokens = json.loads(TOKENS_PATH.read_text(encoding='utf-8'))
        return bool(tokens['monetization_tracks']['AFF'].get('phase', {}).get('links_enabled', True))
    except Exception:
        return True


def channel_track(channel: str) -> str:
    """Trả về 'AFF' hoặc 'YPP' theo design_tokens.json (mặc định YPP)."""
    try:
        tokens = json.loads(TOKENS_PATH.read_text(encoding='utf-8'))
        return tokens['channels'][channel].get('monetization_track', 'YPP')
    except Exception:
        return 'AFF' if channel in ('MB', 'LK', 'SA') else 'YPP'


def platform_re_for(channel: str):
    return AFF_FORBIDDEN_PLATFORMS_RE if channel_track(channel) == 'AFF' else FORBIDDEN_PLATFORMS_RE

OUTRO_SPOKEN_VI_RE = re.compile(r'(đăng ký|theo dõi kênh|bấm nút đăng ký|cho kênh một lượt đăng ký|bình luận|comment|com-men|gặp.*tập sau|tập sau nha|hẹn gặp)', re.IGNORECASE)
OUTRO_SPOKEN_EN_RE = re.compile(r'(subscribe|hit subscribe|follow|join me|catch you in the next|comment below|drop a comment|next video|next episode)', re.IGNORECASE)
# V12.0 YPP Swap-Test / Shorts Retention Guard: cảnh báo câu Outro rập khuôn khiến người xem vuốt bỏ ở 3 giây cuối
STEREOTYPE_SHORT_OUTRO_VI_RE = re.compile(
    r'(bình luận\s+bên\s+dưới\s+và\s+đăng\s+ký|đăng\s+ký\s+kênh\s+nha|bình\s+luận\s+và\s+đăng\s+ký|bình\s+luận\s+bên\s+dưới\s+nhé)',
    re.IGNORECASE,
)
YMYL_CHANNELS = {'SH', 'TC', 'MB', 'TN'}


def parse_srt_ts(ts: str) -> float:
    h, m, s_ms = ts.strip().split(':')
    s, ms = s_ms.replace('.', ',').split(',')
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0


def parse_srt(text: str):
    blocks = re.split(r'\r?\n\s*\r?\n', text.strip())
    cues = []
    for blk in blocks:
        lines = [ln.strip() for ln in blk.strip().splitlines() if ln.strip()]
        if len(lines) < 3 or '-->' not in lines[1]:
            continue
        start_s, end_s = [parse_srt_ts(x) for x in lines[1].split('-->')]
        body_lines = lines[2:]
        cues.append({
            'index': lines[0],
            'start': start_s,
            'end': end_s,
            'duration': round(end_s - start_s, 3),
            'lines': body_lines,
            'text': ' '.join(body_lines),
        })
    return cues


def audit_display_srt(path: Path, locale: str, fmt: str, channel: str = 'KH'):
    errors, warnings = [], []
    cues = parse_srt(path.read_text(encoding='utf-8'))
    if not cues:
        return ['SRT hiển thị rỗng hoặc sai định dạng'], []

    max_line_chars = (36 if locale == 'vi' else 38) if fmt == 'short' else 44
    max_cue_dur = 4.2 if fmt == 'short' else 5.2
    prev_end = -1.0
    prev_ended_sentence = True

    for i, c in enumerate(cues, 1):
        if prev_end >= 0 and c['start'] < prev_end - 0.001:
            errors.append(f"Cue {i}: Chồng thời gian ({c['start']:.3f}s < {prev_end:.3f}s)")
        if c['duration'] < 0.7:
            errors.append(f"Cue {i}: Quá ngắn ({c['duration']}s < 0.7s)")
        elif c['duration'] > max_cue_dur:
            warnings.append(f"Cue {i}: Quá dài cho {fmt} ({c['duration']}s > {max_cue_dur}s)")
        if fmt == 'short' and len(c['lines']) > 1:
            errors.append(f"Cue {i}: Vi phạm V10.1 Shorts phụ đề 1 dòng ({len(c['lines'])} dòng) — tách gọn 1 dòng (4–8 từ, ≤34 ký tự)")
        elif len(c['lines']) > 2:
            errors.append(f"Cue {i}: Quá 2 dòng ({len(c['lines'])} dòng)")
        for li, ln in enumerate(c['lines'], 1):
            if len(ln) > max_line_chars + 4:
                errors.append(f"Cue {i} dòng {li}: Quá dài ({len(ln)} > {max_line_chars + 4}): '{ln}'")
            elif len(ln) > max_line_chars:
                warnings.append(f"Cue {i} dòng {li}: Hơi dài ({len(ln)} > {max_line_chars}): '{ln}'")

        stripped_txt = c['text'].strip().lstrip('“"\'([{ ')
        if stripped_txt and prev_ended_sentence and stripped_txt[0].isalpha() and stripped_txt[0].islower():
            errors.append(f"Cue {i}: Đứt mạch phụ đề — bắt đầu chữ thường sau câu đã kết thúc: '{c['text'][:45]}'")

        if len(c['lines']) == 2 and c['lines'][0].split() and c['lines'][1].split():
            last_w = re.sub(r'[^\wÀ-ỹ]', '', c['lines'][0].split()[-1]).lower()
            first_w2 = re.sub(r'[^\wÀ-ỹ]', '', c['lines'][1].split()[0]).lower()
            bad_set = DANGLING_END_VI if locale == 'vi' else DANGLING_END_EN
            if last_w in bad_set:
                warnings.append(f"Cue {i}: Ngắt dòng treo từ '{last_w}' ở cuối dòng 1")
            if locale == 'vi' and (last_w, first_w2) in VI_COMPOUND_PAIRS:
                errors.append(f"Cue {i}: Xẻ đôi từ ghép tiếng Việt '{last_w} / {first_w2}' qua 2 dòng")

        for pat in HARD_CTA_LEAK_PATTERNS:
            if re.search(pat, c['text']):
                errors.append(f"Cue {i}: Nhồi chữ nút bấm cứng vào phụ đề thoại: '{c['text']}'")

        low = c['text'].lower()
        for phrase in (FORBIDDEN_VI_TEXTBOOK if locale == 'vi' else FORBIDDEN_EN_AI_CLICHE):
            if phrase in low:
                warnings.append(f"Cue {i}: Văn phong cứng/liệt kê/AI cliché ('{phrase}') — viết lại tự nhiên có cảm xúc")
        if locale == 'vi':
            for cliché in V9_FORBIDDEN_CLICHES:
                if cliché in low:
                    errors.append(f"Cue {i}: Vi phạm V9.0 chống copy-paste ('{cliché}') — bỏ khuôn mẫu V8 cũ")

        if locale == 'vi' and re.search(r'\b(độ xê|em xê bê|e-rờ|oai-phai|ki-lô-oát|bờ-lu-tút)\b', low):
            errors.append(f"Cue {i}: Lọt chữ phiên âm TTS vào phụ đề hiển thị: '{c['text']}'")

        if platform_re_for(channel).search(c['text']):
            errors.append(f"Cue {i}: Nhắc nền tảng không được phép với kênh {channel} ({channel_track(channel)}): '{c['text']}'")

        prev_end = c['end']
        prev_ended_sentence = bool(re.search(r'[.!?…]["”\']?$', c['text'].strip()))

    # V12.0 Retention & YPP Swap-Test Ending Check (BỎ ép buộc câu "bình luận/đăng ký" ở Shorts!)
    tail_text = ' '.join(c['text'] for c in cues[-3:])
    if fmt == 'short':
        if locale == 'vi' and STEREOTYPE_SHORT_OUTRO_VI_RE.search(tail_text):
            warnings.append(
                'V12.0 Shorts Retention / YPP Swap-Test: Câu kết đang dùng mẫu khuôn sáo ("bình luận bên dưới / đăng ký kênh nha") '
                'dễ làm tụt Loop Rate ở 3s cuối — nên chuyển sang Seamless Loop, Identity Split Debate hoặc Mic-Drop!'
            )
    else:
        outro_re = OUTRO_SPOKEN_VI_RE if locale == 'vi' else OUTRO_SPOKEN_EN_RE
        if not outro_re.search(tail_text):
            warnings.append('Video Long chưa thấy lời dẫn kết nối tập tiếp theo / câu kết thảo luận tự nhiên ở cuối video')

    # V10.2 Viral Vietnamese YouTube Storytelling Pacing Gate (Owner Directive 2026-12-15 — ALL 10 channels · Shorts & Long)
    total_dur_s = max(0.5, cues[-1]['end'] - cues[0]['start'])
    total_words = sum(len(c['text'].split()) for c in cues)
    avg_wps = total_words / total_dur_s
    max_avg_fail = 5.10 if fmt == 'short' else 4.95
    max_avg_warn = 4.80 if fmt == 'short' else 4.65
    min_avg_warn = 3.65 if fmt == 'short' else 3.70
    if total_dur_s >= 15.0:
        if avg_wps > max_avg_fail:
            errors.append(
                f"V10.2 Tốc độ đọc quá gấp ({avg_wps:.2f} từ/giây > {max_avg_fail}) — người xem nghe không kịp hiểu! "
                f"Chuẩn V10.2: Short 4.10–4.75 từ/s · Long 4.00–4.65 từ/s."
            )
        elif avg_wps > max_avg_warn:
            warnings.append(
                f"V10.2 Tốc độ đọc hơi nhanh ({avg_wps:.2f} từ/giây > {max_avg_warn}) — kiểm tra rõ chữ."
            )
        elif avg_wps < min_avg_warn:
            warnings.append(
                f"V10.2 Tốc độ đọc QUÁ CHẬM ({avg_wps:.2f} từ/giây < {min_avg_warn}) — CẤM ép atempo < 0.95, tăng nhịp kể tự nhiên chuẩn YouTube VN!"
            )
    for i, c in enumerate(cues, 1):
        wc = len(c['text'].split())
        if wc > 24:
            warnings.append(f"Cue {i}: Câu quá dài ({wc} từ) — tách ngắn để người nghe hiểu liền 1 lần (V10.2)")

    return errors, warnings


def audit_audio_timing(path: Path, fmt: str):
    """V10.2 Gate: audit audio_timing_v9.json for dragged/slow OR overly rushed beats, LUFS & paragraph cohesion."""
    errors, warnings = [], []
    data = json.loads(path.read_text(encoding='utf-8'))
    wps = float(data.get('overall_wps', 0.0))
    lufs = data.get('master_lufs')
    mode = str(data.get('tts_mode', ''))
    max_avg = 5.10 if fmt == 'short' else 4.95
    min_avg = 3.65 if fmt == 'short' else 3.70
    max_cue = 5.45 if fmt == 'short' else 5.20

    if mode == 'line':
        warnings.append("tts_mode='line' dễ gây nhảy tông giữa các câu — V10.2 khuyến nghị '--mode paragraph'")
    if wps > max_avg:
        errors.append(f"Tốc độ giọng toàn tập quá nhanh ({wps:.2f} từ/s > {max_avg}) — thu lại với nhịp kể tự nhiên V10.2")
    elif wps > 0 and wps < min_avg:
        warnings.append(f"Tốc độ giọng toàn tập QUÁ CHẬM ({wps:.2f} từ/s < {min_avg}) — CẤM ép atempo < 0.95!")
    if lufs is not None and not (-15.5 <= float(lufs) <= -12.8):
        errors.append(f"Âm lượng master lệch chuẩn YouTube ({lufs} LUFS, yêu cầu -15.5 đến -12.8 LUFS, đích -14.0)")

    for ln in data.get('lines', []):
        lwps = float(ln.get('wps', 0.0))
        if lwps > max_cue:
            warnings.append(f"Line {ln.get('index')} ({ln.get('scene_id')}): đọc quá nhanh ({lwps:.2f} từ/s > {max_cue})")
        tempo = ln.get('applied_tempo')
        if tempo is not None:
            tval = float(tempo)
            if tval < 0.95:
                errors.append(f"Line {ln.get('index')} ({ln.get('scene_id')}): Vi phạm V10.2 CẤM ép chậm giọng (atempo={tval:.3f} < 0.95)")
            elif tval > 1.05:
                warnings.append(f"Line {ln.get('index')} ({ln.get('scene_id')}): atempo hơi cao ({tval:.3f} > 1.05, chuẩn V10.2 [0.97, 1.04])")
    for fl in data.get('auto_audit_flags', []):
        if str(fl).startswith('VOLUME_JUMP'):
            warnings.append(f"V10.2 Consistency: {fl}")

    # V12.0 Single-Model-Per-Episode Lock: cấm nhảy model TTS giữa chừng (VD gemini-3.1 -> gemini-2.5)
    models_used = set()
    if data.get('tts_model'):
        models_used.add(str(data['tts_model']).strip())
    for m in data.get('models_used', []) or []:
        if m:
            models_used.add(str(m).strip())
    for ln in data.get('lines', []):
        if ln.get('model'):
            models_used.add(str(ln['model']).strip())
    if len(models_used) > 1:
        errors.append(
            f"V12.0 Single-Model Lock: Phát hiện nhảy qua {len(models_used)} model TTS trong cùng 1 tập ({', '.join(sorted(models_used))}) "
            f"— bắt buộc thu 100% tập trên đúng 1 model duy nhất để không đổi màu giọng!"
        )
    elif len(models_used) == 0:
        warnings.append("V12.1 Single-Model Lock: Chưa ghi nhận tên model TTS trong audio_timing_v9.json (kiểm tra lại --reuse-lines hoặc sidecar meta).")
    return errors, warnings


def audit_word_timestamps(path: Path):
    """V12.1 Gate: verify word_timestamps.json has 0 cue overlap, 0 word overlap & healthy Whisper match rate."""
    errors, warnings = [], []
    if not path.exists():
        return [f'Không tìm thấy file word_timestamps.json: {path}'], []
    data = json.loads(path.read_text(encoding='utf-8'))
    cues = data.get('cues') or []
    fw = data.get('flat_words') or []
    if not cues or not fw:
        return [f'{path.name}: Thiếu mảng cues hoặc flat_words'], []
    for i in range(len(cues) - 1):
        if float(cues[i]['end']) > float(cues[i + 1]['start']) + 0.005:
            errors.append(f"Cue {cues[i].get('index', i+1)} chồng thời gian lên cue sau ({cues[i]['end']}s > {cues[i+1]['start']}s)")
            break
    for i in range(len(fw) - 1):
        if float(fw[i]['end']) > float(fw[i + 1]['start']) + 0.005:
            errors.append(f"Từ #{i+1} ('{fw[i].get('w')}') chồng thời gian lên từ sau ({fw[i]['end']}s > {fw[i+1]['start']}s)")
            break
    rate = float((data.get('stats') or {}).get('exact_match_rate', 1.0))
    if rate < 0.70:
        warnings.append(f"Tỷ lệ khớp Whisper exact_match hơi thấp ({rate*100:.1f}% < 70%) — kiểm tra lệch chính tả giữa audio và phu_de_vi.srt")
    return errors, warnings


def audit_tts_srt(path: Path, locale: str, fmt: str = 'short'):
    errors, warnings = [], []
    raw = path.read_text(encoding='utf-8')
    cues = parse_srt(raw)
    if not cues:
        return ['File SRT TTS rỗng hoặc sai định dạng'], []

    for i, c in enumerate(cues, 1):
        txt = c['text']
        if locale == 'vi':
            for m in re.finditer(r'\d+\s*(?:kWh|Wh|mAh|kW|MW|mW|W|kV|mV|V|mA|A|Ω|kΩ|GHz|MHz|kHz|Hz|°C|°F|dB|km/h|m/s|m²|km²|cm|mm|kg|mg|ml|%|USD|VND|VNĐ)', txt):
                errors.append(f'TTS Cue {i}: Chưa phiên âm đơn vị/số: "{m.group(0)}" (ví dụ W -> oát, °C -> độ xê)')
            if re.search(r'\d', txt):
                errors.append(f'TTS Cue {i}: Còn chữ số thô trong file TTS VI: "{txt[:65]}"')
            for sym in ('°', '%', 'Ω', '²', '³', '→', '≠', '≈', '±', '×', '$'):
                if sym in txt:
                    errors.append(f'TTS Cue {i}: Còn ký hiệu "{sym}" chưa phiên âm: "{txt[:65]}"')
            for m in re.finditer(r'\b(LED|OLED|LCD|USB|CPU|GPU|RAM|PCB|MCU|PWM|MCB|RCCB|BMS|GPS|NFC|RFID|IOT|OTP|QR|CPI|GDP|USD|VND|CO2|DNA|RNA|UV|PH|SPF|WHO|CDC|NASA|NOAA|WIFI|WI-FI)\b', txt, re.IGNORECASE):
                errors.append(f'TTS Cue {i}: Từ viết tắt tiếng Anh "{m.group(0)}" chưa phiên âm trong file TTS VI')
            for m in re.finditer(r'\b(AI|AC|DC)\b', txt):
                errors.append(f'TTS Cue {i}: Từ viết tắt tiếng Anh "{m.group(0)}" chưa phiên âm trong file TTS VI')
        else:
            for sym in ('°C', '°F', 'Ω', '²', '³', '→', '≠', '≈', '±'):
                if sym in txt:
                    errors.append(f'TTS Cue {i}: Raw symbol "{sym}" left in EN TTS file: "{txt[:65]}"')
            if re.search(r'\b\d+,\d{1,2}\b', txt):
                errors.append(f'TTS Cue {i}: Vietnamese decimal comma found in EN TTS: "{txt[:65]}"')

    # V12.0: Bỏ ép buộc câu "đăng ký kênh" ở 2 cue cuối Shorts (giữ cảnh báo nhẹ cho Long nếu thiếu lời kết)
    if fmt == 'long':
        tail_text = ' '.join(c['text'] for c in cues[-3:])
        outro_re = OUTRO_SPOKEN_VI_RE if locale == 'vi' else OUTRO_SPOKEN_EN_RE
        if not outro_re.search(tail_text):
            warnings.append('File TTS Long chưa có lời dẫn kết nối tập tiếp theo / lời kết tự nhiên ở cuối')

    return errors, warnings


def audit_seo(path: Path, locale: str, fmt: str, channel: str = 'KH'):
    errors, warnings = [], []
    txt = path.read_text(encoding='utf-8')
    lines = [ln.strip() for ln in txt.splitlines()]
    low = txt.lower()

    # 1. Cấm nền tảng ngoài YouTube
    track = channel_track(channel)
    if platform_re_for(channel).search(txt):
        if track == 'AFF':
            errors.append('Kênh Affiliate: file xuất bản nhắc nền tảng ngoài phạm vi (Instagram/Threads/link-bio)')
        else:
            errors.append('Vi phạm YouTube-Only (kênh YPP): file xuất bản còn nhắc nền tảng ngoài YouTube (TikTok/Facebook/Reels/Instagram/Shopee/Web Bio)')

    # 1b. V6.3 — kênh Affiliate: bắt buộc dòng công khai affiliate + cảnh báo claim rủi ro
    if track == 'AFF':
        if aff_links_enabled():
            if not AFF_DISCLOSURE_RE.search(txt):
                errors.append('Kênh Affiliate: thiếu dòng công khai liên kết tiếp thị / affiliate disclosure trong file xuất bản (AFFILIATE_HANDBOOK.md §7)')
        else:
            m = AFF_SHOPPING_RE.search(txt)
            if m:
                errors.append(f"Kênh Affiliate đang ở giai đoạn XÂY KÊNH (chưa gắn link): file xuất bản còn link/lời kêu gọi mua '{m.group(0)}' — bỏ đi (design_tokens AFF.phase)")
        for m in AFF_RISKY_CLAIM_RE.finditer(txt):
            warnings.append(f"Kênh Affiliate: claim rủi ro '{m.group(0)}' — chỉ giữ nếu có nguồn kiểm chứng ghi trong nguon_claim.md, cấm giá/giảm giá/khan hiếm bịa")

    # 2. Kiểm tra tiêu đề AI đề xuất tốt nhất + tối thiểu 4 option tham khảo (tổng >= 5)
    best_title = ''
    for idx, ln in enumerate(lines):
        if re.search(r'(TIÊU ĐỀ ĐỀ XUẤT TỐT NHẤT|BEST RECOMMENDED TITLE|RECOMMENDED TITLE|AI CHỌN SẴN)', ln, re.IGNORECASE):
            for nxt in lines[idx + 1: idx + 6]:
                if nxt and not nxt.startswith(('=', '-', '->')):
                    best_title = nxt
                    break
            break
    if not best_title:
        errors.append('Thiếu mục "TIÊU ĐỀ ĐỀ XUẤT TỐT NHẤT (AI CHỌN SẴN)" / "BEST RECOMMENDED TITLE" theo chuẩn V5.1')
    else:
        max_len = 55 if (locale == 'en' and fmt == 'short') else 60
        if len(best_title) > max_len:
            errors.append(f"Tiêu đề chọn sẵn quá dài ({len(best_title)} > {max_len} ký tự): '{best_title}'")
        if '#' in best_title:
            errors.append(f"Tiêu đề chọn sẵn chứa hashtag (cấm): '{best_title}'")
        if locale == 'en' and EPISODE_CODE_RE.search(best_title):
            errors.append(f"Tiêu đề EN chứa mã tập hoặc hậu tố tên kênh: '{best_title}'")

    opt_lines = [ln for ln in lines if re.match(r'^(Option\s*[2-5]|Phương án\s*[2-5])\b', ln, re.IGNORECASE)]
    if len(opt_lines) < 3:
        errors.append(f'Thiếu phương án tiêu đề tham khảo (tìm thấy {len(opt_lines)}, V5.1 yêu cầu 1 chọn sẵn + 3–4 option tham khảo)')

    # 3. Cấm tách dòng HASHTAGS: riêng
    if re.search(r'^HASHTAGS?\s*:', txt, re.IGNORECASE | re.MULTILINE):
        errors.append('Vi phạm V5.1: Vẫn còn mục "HASHTAGS:" tách dòng riêng — bắt buộc nhúng hashtag trực tiếp vào cuối khối MÔ TẢ để copy dán 1 lần')

    # 4. Kiểm tra hashtag nằm trong khối Mô tả
    desc_match = re.search(r'(2\.\s*MÔ TẢ|MÔ TẢ VIDEO|2\.\s*VIDEO DESCRIPTION|DESCRIPTION\s*\()(.*?)(3\.\s*BÌNH LUẬN GHIM|BÌNH LUẬN GHIM|3\.\s*PINNED COMMENT|PINNED COMMENT|$)', txt, re.IGNORECASE | re.DOTALL)
    if not desc_match:
        errors.append('Không tìm thấy khối MÔ TẢ VIDEO / VIDEO DESCRIPTION chuẩn V5.1')
    else:
        desc_body = desc_match.group(2)
        desc_tags = re.findall(r'#[A-Za-zÀ-ỹ0-9_]+', desc_body)
        if len(desc_tags) < 3:
            errors.append(f'Khối MÔ TẢ thiếu hashtag tích hợp sẵn (chỉ có {len(desc_tags)}, cần 3–5 hashtag nằm trực tiếp cuối mô tả)')
        elif len(desc_tags) > 6:
            warnings.append(f'Khối MÔ TẢ hơi nhiều hashtag ({len(desc_tags)} > 6 — khuyến nghị 3–5 hashtag sát ngách)')

    if 'pinned comment' not in low and 'bình luận ghim' not in low:
        errors.append('Thiếu mục BÌNH LUẬN GHIM / PINNED COMMENT')

    if locale == 'en':
        for phrase in FORBIDDEN_EN_AI_CLICHE:
            if phrase in low:
                warnings.append(f"Mô tả EN dùng câu khuôn mẫu AI ('{phrase}') — viết lại tự nhiên bản xứ")

    return errors, warnings


def rects_overlap(a, b, gap=0):
    return not (a[2] + gap <= b[0] or b[2] + gap <= a[0] or a[3] + gap <= b[1] or b[3] + gap <= a[1])


def audit_layout(path: Path, channel: str, fmt: str):
    errors, warnings = [], []
    tokens = json.loads(TOKENS_PATH.read_text(encoding='utf-8'))
    sz_key = 'short_1080x1920' if fmt == 'short' else 'long_1920x1080'
    sz = tokens['safe_zones'][sz_key]
    ch_tok = tokens['channels'][channel]
    data = json.loads(path.read_text(encoding='utf-8'))

    # V6.1+: mỗi tập dùng bảng màu thiên nhiên riêng (không còn ép bg_color khớp màu nền tối brand V5.1).

    for scene in data.get('scenes', []):
        sid = scene.get('id', '?')
        is_outro = bool(scene.get('is_outro', False)) or 'outro' in str(sid).lower() or 'endcard' in str(sid).lower()
        if is_outro and scene.get('has_channel_logo', False):
            errors.append(f"Scene {sid} (OUTRO): Vi phạm OUTRO_NO_LOGO — CẤM hiển thị logo/avatar kênh lúc kêu gọi đăng ký")
        # V8.0 (2026-12-06): cho phép dàn nhân vật hoạt hình cố định kiểu Quà Tặng Cuộc Sống; vẫn cấm logo trên Outro và cấm vẽ người hình học thô.

        boxes = scene.get('boxes', [])
        for b in boxes:
            name = b.get('name', '?')
            x1, y1, x2, y2 = b['rect']
            if is_outro and re.search(r'(logo|avatar|watermark)', name, re.IGNORECASE):
                errors.append(f"Scene {sid} · '{name}': Vi phạm OUTRO_NO_LOGO — phát hiện phần tử logo/avatar trong cảnh Outro")
            if fmt == 'short':
                if y2 > sz['forbidden_bottom_ui_y'][0]:
                    errors.append(f"Scene {sid} · '{name}': Lọt vùng chết UI dưới Shorts (y2={y2} > {sz['forbidden_bottom_ui_y'][0]})")
                if x2 > sz['forbidden_right_ui_x'][0] and y2 > 680:
                    errors.append(f"Scene {sid} · '{name}': Lọt vùng nút phải Shorts (x2={x2} > {sz['forbidden_right_ui_x'][0]})")
                if y1 < sz['top_ui_clear_y'][1]:
                    warnings.append(f"Scene {sid} · '{name}': Sát mép trên Shorts (y1={y1} < {sz['top_ui_clear_y'][1]})")
            if 'text_w' in b and (x2 - x1) < b['text_w'] + 2 * sz['min_box_padding_x']:
                errors.append(f"Scene {sid} · '{name}': Hộp chữ quá chật (w={x2-x1} < {b['text_w'] + 2*sz['min_box_padding_x']})")
            if 'text_h' in b and (y2 - y1) < b['text_h'] + 2 * sz['min_box_padding_y']:
                errors.append(f"Scene {sid} · '{name}': Hộp chữ thấp hơn chữ + padding")
            if b.get('primitive_human', False):
                errors.append(f"Scene {sid} · '{name}': Vi phạm V5.1 — CẤM vẽ người/tay bằng hình học thô")

        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                if boxes[i].get('allow_overlap') or boxes[j].get('allow_overlap'):
                    continue
                if rects_overlap(boxes[i]['rect'], boxes[j]['rect'], gap=0):
                    errors.append(f"Scene {sid}: ĐÈ HÌNH/CHỮ giữa '{boxes[i].get('name')}' và '{boxes[j].get('name')}'")

    return errors, warnings


def audit_banner(path: Path):
    errors, warnings = [], []
    if not path.exists():
        return [f'Không tìm thấy file banner: {path}'], []
    data = path.read_bytes()
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        return [f'File {path.name} không phải PNG hợp lệ'], []
    w, h = struct.unpack('>II', data[16:24])
    if (w, h) != (2560, 1440):
        errors.append(f'Sai kích thước Banner: {w}x{h} (yêu cầu chuẩn YouTube 2560x1440)')
    size_mb = len(data) / (1024 * 1024)
    if size_mb > 5.8:
        errors.append(f'Dung lượng Banner quá giới hạn 6MB của YouTube ({size_mb:.2f} MB)')
    return errors, warnings


def audit_thumbnail(paths_str: str, fmt: str):
    """V12.0 Hard Thumbnail Gate: khóa cứng tỷ lệ 9:16 (>=1080x1920) cho Short, 16:9 (>=1280x720) cho Long & <= 2MB."""
    errors, warnings = [], []
    try:
        from PIL import Image
    except ImportError:
        return ['Thiếu thư viện Pillow (PIL) để kiểm tra Thumbnail'], []

    raw_paths = [Path(p.strip()) for p in str(paths_str).split(',') if p.strip()]
    if not raw_paths:
        return ['Chưa truyền đường dẫn file Thumbnail'], []

    for p in raw_paths:
        if not p.exists():
            errors.append(f'Không tìm thấy file Thumbnail: {p}')
            continue
        try:
            with Image.open(p) as im:
                w, h = im.size
        except Exception as exc:
            errors.append(f'{p.name}: Không đọc được ảnh hợp lệ ({exc})')
            continue

        ratio = w / max(1, h)
        size_mb = p.stat().st_size / (1024 * 1024)
        if fmt == 'short':
            if w >= h:
                errors.append(f'{p.name}: Thumbnail Shorts bị NGANG ({w}x{h}) — V12 BẮT BUỘC ảnh dọc 9:16 (1080x1920)!')
            elif w < 1080 or h < 1920:
                errors.append(f'{p.name}: Thumbnail Shorts thiếu độ phân giải ({w}x{h} < 1080x1920)')
            elif not (0.54 <= ratio <= 0.59):
                errors.append(f'{p.name}: Thumbnail Shorts lệch tỷ lệ 9:16 ({w}x{h}, ratio={ratio:.3f})')
        else:
            if h >= w:
                errors.append(f'{p.name}: Thumbnail Long bị DỌC ({w}x{h}) — V12 BẮT BUỘC ảnh ngang 16:9 (1280x720)!')
            elif w < 1280 or h < 720:
                errors.append(f'{p.name}: Thumbnail Long thiếu độ phân giải ({w}x{h} < 1280x720)')
            elif not (1.74 <= ratio <= 1.82):
                errors.append(f'{p.name}: Thumbnail Long lệch tỷ lệ 16:9 ({w}x{h}, ratio={ratio:.3f})')

        if size_mb > 2.05:
            errors.append(f'{p.name}: Dung lượng vượt trần 2MB của YouTube ({size_mb:.2f} MB) — nén PNG/JPG xuống <= 1.9MB')
        elif size_mb > 1.85:
            warnings.append(f'{p.name}: Dung lượng sát trần 2MB của YouTube ({size_mb:.2f} MB)')

    if fmt == 'long' and len(raw_paths) < 3:
        warnings.append(f'Video Long khuyến nghị 3 phương án Thumbnail A/B test (hiện kiểm {len(raw_paths)} ảnh)')
    return errors, warnings


def audit_claims(path: Path, channel: str):
    """V12.0 Fact-Check Audit Trail Gate: bắt buộc >= 2 URL nguồn kiểm chứng thực tế & kiểm tra đối chiếu đối thủ."""
    errors, warnings = [], []
    if not path.exists():
        return [f'Không tìm thấy file kiểm chứng nguồn: {path}'], []
    txt = path.read_text(encoding='utf-8', errors='ignore')
    if len(txt.splitlines()) < 8:
        errors.append('File nguon_claim.md quá sơ sài (< 8 dòng)')

    raw_urls = re.findall(r'https?://[^\s\)\]>,"\'`]+', txt)
    real_urls = []
    for u in raw_urls:
        low_u = u.lower().rstrip('.,;')
        if any(bad in low_u for bad in ('example.com', 'localhost', '127.0.0.1', 'your-link')):
            continue
        if low_u not in real_urls:
            real_urls.append(low_u)

    yt_urls = [u for u in real_urls if ('youtube.com' in u or 'youtu.be' in u)]
    source_urls = [u for u in real_urls if u not in yt_urls]

    if len(source_urls) < 2:
        tag = 'YMYL BẮT BUỘC' if channel in YMYL_CHANNELS else 'V12 Fact-Check'
        errors.append(
            f'{tag}: Chỉ có {len(source_urls)} URL nguồn kiểm chứng thực tế trong {path.name} '
            f'(yêu cầu >= 2 đường link gốc https://... tới tài liệu/nghiên cứu/báo cáo uy tín!)'
        )
    if not re.search(r'(đối thủ|benchmark|viral|tham khảo)', txt, re.IGNORECASE):
        errors.append(f'Thiếu mục Đối chiếu 2–3 video đối thủ hot (V10.2/V12 Benchmark) trong {path.name}')
    elif len(yt_urls) < 1:
        warnings.append(
            f'Mục Đối chiếu đối thủ trong {path.name} chưa gắn URL video YouTube thực tế '
            f'(nên lưu link video đối thủ + thông số thật để đối chiếu chuẩn)'
        )
    return errors, warnings


def audit_video(path: Path, fmt: str):
    """V12.0 Visual & Stream Auto-Audit: kiểm định MP4 thật (độ phân giải, FPS, A/V sync, chặn nền tối AI xanh navy & HUD Pill)."""
    errors, warnings = [], []
    if not path.exists():
        return [f'Không tìm thấy file video MP4: {path}'], []
    try:
        from PIL import Image
    except ImportError:
        return ['Thiếu thư viện Pillow (PIL) để kiểm tra khung hình video'], []

    # 1. ffprobe stream check (resolution, FPS, Rec.709 color tags, duration, A/V sync)
    try:
        out = subprocess.check_output(
            ['ffprobe', '-v', 'error', '-show_entries',
             'format=duration:stream=codec_type,width,height,r_frame_rate,duration,color_space,color_primaries,color_transfer',
             '-of', 'json', str(path)],
            text=True,
        )
        info = json.loads(out)
    except Exception as exc:
        return [f'ffprobe lỗi khi đọc {path.name}: {exc}'], []

    vstreams = [s for s in info.get('streams', []) if s.get('codec_type') == 'video']
    astreams = [s for s in info.get('streams', []) if s.get('codec_type') == 'audio']
    if not vstreams:
        errors.append('MP4 thiếu luồng video')
        return errors, warnings
    if not astreams:
        errors.append('MP4 thiếu luồng âm thanh (audio)')

    vs = vstreams[0]
    w, h = int(vs.get('width', 0)), int(vs.get('height', 0))
    expected = (1080, 1920) if fmt == 'short' else (1920, 1080)
    if (w, h) != expected:
        errors.append(f'Sai độ phân giải MP4 ({w}x{h}, chuẩn {fmt.upper()} là {expected[0]}x{expected[1]})')

    cspace = str(vs.get('color_space') or '').lower()
    if cspace and cspace != 'bt709':
        warnings.append(f'MP4 không dùng dải màu Rec.709 (color_space={cspace}) — nên xuất bt709 để màu YouTube tươi chuẩn!')
    elif not cspace:
        warnings.append('MP4 chưa gắn cờ màu Rec.709 (bt709) — render qua render_parallel_v12.mjs V12.1 sẽ tự gắn chuẩn.')

    fr = str(vs.get('r_frame_rate', '0/1'))
    try:
        num, den = fr.split('/')
        fps = float(num) / max(1.0, float(den))
    except Exception:
        fps = 0.0
    if not (23.5 <= fps <= 30.5):
        errors.append(f'FPS bất thường ({fps:.2f} fps — chuẩn V12 là 24fps hoặc 30fps CFR)')

    dur = float(info.get('format', {}).get('duration', 0.0) or 0.0)
    if dur <= 1.0:
        errors.append(f'Thời lượng video bất thường ({dur:.2f}s)')
        return errors, warnings

    if fmt == 'short':
        if dur > 61.0:
            errors.append(f'V12.1 Shorts Retention Guard: Video Short dài {dur:.1f}s (> 61s) — dữ liệu YouTube thật chứng minh Short > 61s tụt retention mạnh; rút gọn về 48–58s!')
        elif dur > 59.0:
            warnings.append(f'Short dài {dur:.1f}s (sát trần 60s) — cân nhắc gọt về 52–58s để tối ưu Seamless Loop.')

    if astreams and vs.get('duration') and astreams[0].get('duration'):
        diff = abs(float(vs['duration']) - float(astreams[0]['duration']))
        if diff > 0.55:
            errors.append(f'Lệch độ dài hình và tiếng ({diff:.2f}s > 0.55s) — kiểm tra cắt cụt overlay!')

    # 1b. Measure actual muxed MP4 audio LUFS & True Peak via FFmpeg ebur128
    if astreams:
        p_ln = subprocess.run(
            ['ffmpeg', '-hide_banner', '-nostats', '-i', str(path), '-af', 'ebur128=peak=true', '-f', 'null', '-'],
            capture_output=True, text=True,
        )
        i_m = re.findall(r'I:\s*(-?\d+(?:\.\d+)?)\s*LUFS', p_ln.stderr)
        tp_m = re.findall(r'Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS', p_ln.stderr)
        if i_m:
            mp4_lufs = float(i_m[-1])
            if not (-16.0 <= mp4_lufs <= -12.5):
                errors.append(f'Âm lượng thực tế trong MP4 lệch chuẩn YouTube ({mp4_lufs:.1f} LUFS; yêu cầu -16.0 đến -12.5 LUFS, đích -14.0)')
        if tp_m:
            mp4_tp = float(tp_m[-1])
            if mp4_tp > -0.5:
                errors.append(f'Âm thanh MP4 bị méo/vỡ đỉnh (Peak {mp4_tp:.1f} dBFS > -0.5 dBFS; chuẩn <= -1.5 dBTP)')

    # 2. Sample 10 frames across MP4 & analyze AI-navy theme + HUD pill + luminance clash
    tmp_dir = Path(tempfile.mkdtemp(prefix='qa_vid_v12_'))
    try:
        pcts = [0.08, 0.17, 0.26, 0.35, 0.44, 0.53, 0.62, 0.71, 0.80, 0.89]
        frame_stats = []
        hud_pill_ts = []

        for idx, pct in enumerate(pcts):
            ts = dur * pct
            fp = tmp_dir / f'f_{idx:02d}.jpg'
            subprocess.run(
                ['ffmpeg', '-y', '-ss', f'{ts:.2f}', '-i', str(path),
                 '-frames:v', '1', '-q:v', '5', str(fp)],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            if not fp.exists():
                continue
            with Image.open(fp) as im:
                im_rgb = im.convert('RGB')
                sw = 240
                sh = max(120, int(round(im_rgb.height * sw / im_rgb.width)))
                small = im_rgb.resize((sw, sh))
                raw_rgb = small.tobytes()
                total_px = sw * sh
                luma_sum = 0.0
                navy_px = 0
                for idx_b in range(0, len(raw_rgb), 3):
                    r = raw_rgb[idx_b]
                    g = raw_rgb[idx_b + 1]
                    b = raw_rgb[idx_b + 2]
                    luma = 0.299 * r + 0.587 * g + 0.114 * b
                    luma_sum += luma
                    # Dark-navy AI theme signature (#09101E, #0D1B2A, #101E34): dark + blue-dominant
                    if luma < 64 and (b - r) >= 8 and b >= g - 3:
                        navy_px += 1
                mean_luma = luma_sum / max(1, total_px)
                navy_ratio = navy_px / max(1, total_px)
                frame_stats.append((ts, mean_luma, navy_ratio))

                # Top-center HUD Pill heuristic on Shorts (white/cream floating pill at y: 3%..9%)
                if fmt == 'short':
                    pix = small.load()
                    pill_rows = 0
                    for ry_pct in (0.045, 0.055, 0.065):
                        ry = int(sh * ry_pct)
                        ry_above = max(0, ry - int(sh * 0.028))
                        ry_below = min(sh - 1, ry + int(sh * 0.028))
                        # Measure centered bright horizontal run
                        best_run = 0
                        cur_run = 0
                        x0, x1 = int(sw * 0.16), int(sw * 0.84)
                        for rx in range(x0, x1):
                            r, g, b = pix[rx, ry]
                            if r > 232 and g > 228 and b > 220 and (max(r, g, b) - min(r, g, b)) < 24:
                                cur_run += 1
                                if cur_run > best_run:
                                    best_run = cur_run
                            else:
                                cur_run = 0
                        run_frac = best_run / sw
                        if 0.20 <= run_frac <= 0.68:
                            # Check contrast against rows just above & below the pill band
                            mid_lumas = []
                            for rx in range(int(sw * 0.30), int(sw * 0.70), 3):
                                ra, ga, ba = pix[rx, ry_above]
                                rb, gb, bb = pix[rx, ry_below]
                                mid_lumas.append(0.299 * ra + 0.587 * ga + 0.114 * ba)
                                mid_lumas.append(0.299 * rb + 0.587 * gb + 0.114 * bb)
                            surr = sum(mid_lumas) / max(1, len(mid_lumas))
                            if surr < 195:
                                pill_rows += 1
                    if pill_rows >= 2:
                        hud_pill_ts.append(round(ts, 1))

        if frame_stats:
            bright_frames = sum(1 for _, lum, _ in frame_stats if lum >= 92.0)
            is_daylight_video = bright_frames >= max(3, len(frame_stats) // 3)
            navy_hits = [(ts, nr) for ts, _, nr in frame_stats if nr >= 0.28]
            if navy_hits:
                worst_ts, worst_nr = max(navy_hits, key=lambda x: x[1])
                if is_daylight_video:
                    errors.append(
                        f'V12.0 Anti-AI-Theme: Phát hiện khung nền tối xanh navy kiểu AI ({worst_nr*100:.0f}% diện tích tại ~{worst_ts:.1f}s) '
                        f'nằm xen trong video ban ngày ({bright_frames}/{len(frame_stats)} khung sáng) — đổi sang nền sáng/ảnh thật đồng bộ!'
                    )
                elif worst_nr >= 0.42:
                    warnings.append(
                        f'V12.0 Anti-AI-Theme: Video cảnh đêm có mảng xanh navy lớn ({worst_nr*100:.0f}% tại ~{worst_ts:.1f}s) '
                        f'— kiểm mắt chắc chắn là ảnh đêm thật, KHÔNG phải hộp giao diện AI #0D1B2A!'
                    )

            for i in range(1, len(frame_stats)):
                ts_prev, l_prev, _ = frame_stats[i - 1]
                ts_cur, l_cur, _ = frame_stats[i]
                if abs(l_cur - l_prev) > 150.0:
                    warnings.append(
                        f'Chênh sáng gắt giữa mốc ~{ts_prev:.1f}s (luma {l_prev:.0f}) và ~{ts_cur:.1f}s (luma {l_cur:.0f}) — kiểm tra chuyển cảnh!'
                    )

        if len(hud_pill_ts) >= 2:
            warnings.append(
                f'V12.0 Anti-HUD-Pill: Nghi vấn thẻ Pill HUD AI ở đỉnh khung hình tại {len(hud_pill_ts)} mốc ({hud_pill_ts}s) '
                f'— V12 CẤM tuyệt đối thẻ tiêu đề bo tròn kiểu "• ..." trên đỉnh khung!'
            )

        # 3. V12.4 True-Smoothness Audit (catches BOTH 24/25->30fps pulldown duplicate frames AND zoompan integer-stepping jitter!)
        if dur >= 6.0:
            win_pcts = (0.01, 0.08, 0.16, 0.25, 0.34, 0.44, 0.54, 0.64, 0.74, 0.84, 0.92, 0.96) if dur >= 120.0 else (0.05, 0.22, 0.42, 0.62, 0.82)
            sw, sh = 120, 68
            sfs = sw * sh
            pulldown_hits = []
            zoompan_hits = []
            for wp in win_pcts:
                wts = round(max(0.2, min(dur - 2.6, dur * wp)), 2)
                try:
                    raw_s = subprocess.check_output(
                        ['ffmpeg', '-v', 'error', '-ss', f'{wts:.2f}', '-t', '2.5', '-i', str(path),
                         '-vf', f'scale={sw}:{sh},format=gray', '-f', 'rawvideo', '-'],
                        timeout=15,
                    )
                except Exception:
                    continue
                sn = len(raw_s) // sfs
                if sn < 30:
                    continue
                sframes = [raw_s[i * sfs:(i + 1) * sfs] for i in range(sn)]
                diffs = [
                    sum(abs(a - b) for a, b in zip(sframes[i - 1][::2], sframes[i][::2])) / (sfs // 2)
                    for i in range(1, sn)
                ]
                # Split diffs into contiguous shots separated by hard cuts (d >= 14.0)
                # so calm photos before/after a cut are never misjudged against a fast clip's median!
                shots = []
                cur_shot = []
                for d in diffs:
                    if d >= 14.0:
                        if len(cur_shot) >= 18:
                            shots.append(cur_shot)
                        cur_shot = []
                    else:
                        cur_shot.append(d)
                if len(cur_shot) >= 18:
                    shots.append(cur_shot)
                for sh_d in shots:
                    sd = sorted(sh_d)
                    med = sd[len(sd) // 2]
                    if med < 0.22:
                        continue
                    # A) Pulldown frame-duplication judder (e.g. 24/25fps -> fps=30 repeats every 5th/6th frame)
                    dups = sum(1 for d in sh_d if d < min(0.18, med * 0.24))
                    # B) Zoompan integer-pixel stepping jitter (rapid alternating >2.1x frame-diff spikes)
                    jumps = sum(
                        1 for i in range(1, len(sh_d))
                        if (sh_d[i] / max(sh_d[i - 1], 0.02) > 2.1 or sh_d[i - 1] / max(sh_d[i], 0.02) > 2.1)
                    )
                    if dups >= max(5, int(len(sh_d) * 0.12)):
                        pulldown_hits.append((wts, dups, len(sh_d), round(med, 2)))
                        break
                    elif jumps >= max(16, int(len(sh_d) * 0.30)):
                        zoompan_hits.append((wts, jumps, len(sh_d), round(med, 2)))
                        break
            if pulldown_hits:
                hit_str = ', '.join(f'~{t}s ({dc}/{tot} khung trùng)' for t, dc, tot, _ in pulldown_hits[:5])
                errors.append(
                    f'V12.4 Pulldown-Stutter FAIL: Phát hiện giật/trùng khung (24/25fps→30fps) tại {hit_str} '
                    f'— CẤM dùng fps=30 nhân bản khung trên clip B-roll! Bắt buộc dùng setpts=N/(30*TB) chuẩn hóa 1:1 (hoặc select chẵn cho 60fps)!'
                )
            if zoompan_hits:
                hit_str = ', '.join(f'~{t}s ({jc}/{tot} cú nhảy bước)' for t, jc, tot, _ in zoompan_hits[:5])
                errors.append(
                    f'V12.4 Zoompan-Jitter FAIL: Phát hiện giật bước tọa độ nguyên trên ảnh tĩnh tại {hit_str} '
                    f'— CẤM TUYỆT ĐỐI FFmpeg zoompan! Bắt buộc dùng PIL Image.Transform.AFFINE (64-bit float) hoặc Canvas drawImage!'
                )

        # 4. V12.4 Full-Stream Anti-Black-Drop Scanner (ALL Shorts & Longs up to 30 min — catches 1-3 frame black flashes!)
        if dur >= 3.0 and dur <= 1800.0:
            try:
                bw, bh = (80, 45) if w >= h else (45, 80)
                bsz = bw * bh
                raw_b = subprocess.check_output(
                    ['ffmpeg', '-v', 'error', '-i', str(path),
                     '-vf', f'scale={bw}:{bh},format=gray', '-f', 'rawvideo', '-'],
                    timeout=90,
                )
                bn = len(raw_b) // bsz
                if bn >= 10:
                    bmeans = [sum(raw_b[i * bsz:(i + 1) * bsz]) / bsz for i in range(bn)]
                    drops = [
                        round(i / max(1.0, bn / dur), 2)
                        for i in range(1, bn - 1)
                        if bmeans[i] < 12.0 and (bmeans[i - 1] > 25.0 or bmeans[i + 1] > 25.0)
                    ]
                    if drops:
                        sample_s = ', '.join(f'{t}s' for t in drops[:6])
                        errors.append(
                            f'V12.4 Anti-Black-Drop FAIL: Phát hiện {len(drops)} khung đen chớp giật (drop màn hình) tại {sample_s} '
                            f'— bắt buộc await Promise.resolve(window.renderFrame) trước khi chụp canvas!'
                        )
            except Exception:
                pass
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    return errors, warnings


def main():
    ap = argparse.ArgumentParser(description='QA tự động V12.0 (Auto-QA YPP 2026+) cho Display SRT, TTS SRT, SEO, Layout, Banner, Audio Timing, Copyright, Media HD, Thumbnail, Claims & Video MP4.')
    ap.add_argument('--srt', type=Path, help='File phụ đề hiển thị (.srt)')
    ap.add_argument('--tts-srt', dest='tts_srt', type=Path, help='File SRT phiên âm gửi tool TTS (.srt)')
    ap.add_argument('--seo', type=Path, help='File noi_dung_dang_vi.txt hoặc publishing_en.txt')
    ap.add_argument('--layout', type=Path, help='File layout_boxes.json')
    ap.add_argument('--banner', type=Path, help='File Banner PNG 2560x1440')
    ap.add_argument('--audio-timing', dest='audio_timing', type=Path, help='File audio_timing_v9.json (kiểm nhịp nói, atempo, LUFS, khóa 1 model TTS)')
    ap.add_argument('--copyright', type=Path, help='File LICENSES_CREDITS.md (rà soát bản quyền YouTube 3 tầng + đối chiếu credit trong --seo)')
    ap.add_argument('--media-dir', dest='media_dir', type=Path, help='Thư mục ảnh/clip thực tế (kiểm độ phân giải HD, độ nét & đa dạng chống lặp)')
    ap.add_argument('--storyboard', type=Path, help='Tùy chọn: file storyboard (.md/.json) kiểm tra chống lặp <=2 lần/asset cùng --media-dir')
    ap.add_argument('--thumbnail', default='', help='[V12 NEW] Đường dẫn file Thumbnail (hoặc nhiều file cách nhau dấu phẩy cho Long) kiểm tỷ lệ 9:16 / 16:9 & <=2MB')
    ap.add_argument('--claims', type=Path, help='[V12 NEW] File nguon_claim.md kiểm >=2 URL nguồn thật & đối chiếu đối thủ')
    ap.add_argument('--video', type=Path, help='[V12 NEW] File video MP4 thành phẩm kiểm độ phân giải/FPS/Rec.709/LUFS/A-V sync, nền tối AI & HUD Pill')
    ap.add_argument('--word-timestamps', dest='word_timestamps', type=Path, help='[V12.1 NEW] File word_timestamps.json kiểm 0 overlap từ & độ khớp Whisper')
    ap.add_argument('--cooldown-assets', dest='cooldown_assets', default='', help='Tùy chọn V11/V12: danh sách ID meme/sticker/emoji cách nhau dấu phẩy để kiểm khóa chống lặp')
    ap.add_argument('--cooldown-episode', dest='cooldown_episode', default='', help='Tùy chọn V11/V12: mã tập hiện tại cho kiểm tra cooldown')
    ap.add_argument('--cooldown-archetype', dest='cooldown_archetype', type=int, default=0, help='Tùy chọn V11/V12: Edit Archetype (1..6) tránh lặp tập liền trước')
    ap.add_argument('--locale', choices=['vi', 'en'], default='vi')
    ap.add_argument('--format', choices=['short', 'long'], default='short')
    ap.add_argument('--channel', choices=['KH', 'LK', 'SH', 'TC', 'LS', 'TT', 'SA', 'TN', 'QL', 'MB'], default='KH')
    args = ap.parse_args()

    all_errors, all_warnings = [], []
    if args.srt:
        e, w = audit_display_srt(args.srt, args.locale, args.format, args.channel)
        all_errors += [f'[DISPLAY_SRT] {x}' for x in e]
        all_warnings += [f'[DISPLAY_SRT] {x}' for x in w]
    if args.tts_srt:
        e, w = audit_tts_srt(args.tts_srt, args.locale, args.format)
        all_errors += [f'[TTS_SRT] {x}' for x in e]
        all_warnings += [f'[TTS_SRT] {x}' for x in w]
    if args.seo:
        e, w = audit_seo(args.seo, args.locale, args.format, args.channel)
        all_errors += [f'[SEO] {x}' for x in e]
        all_warnings += [f'[SEO] {x}' for x in w]
    if args.layout:
        e, w = audit_layout(args.layout, args.channel, args.format)
        all_errors += [f'[LAYOUT] {x}' for x in e]
        all_warnings += [f'[LAYOUT] {x}' for x in w]
    if args.banner:
        e, w = audit_banner(args.banner)
        all_errors += [f'[BANNER] {x}' for x in e]
        all_warnings += [f'[BANNER] {x}' for x in w]
    if args.audio_timing:
        e, w = audit_audio_timing(args.audio_timing, args.format)
        all_errors += [f'[AUDIO_V12] {x}' for x in e]
        all_warnings += [f'[AUDIO_V12] {x}' for x in w]
    if args.copyright:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from copyright_audit_v10 import audit_credits_file
        _, ce, cw, _ = audit_credits_file(args.copyright, args.seo, emit_credits=False, media_dir=args.media_dir)
        all_errors += [f'[COPYRIGHT_V12] {x}' for x in ce]
        all_warnings += [f'[COPYRIGHT_V12] {x}' for x in cw]
    if args.media_dir:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from media_curator_v10 import audit_media_directory
        if not args.media_dir.exists():
            all_errors.append(f'[MEDIA_V12] Thư mục không tồn tại: {args.media_dir}')
        else:
            mrep = audit_media_directory(args.media_dir, fmt=args.format, storyboard_path=args.storyboard)
            for res in mrep.get('assets', []):
                all_errors += [f"[MEDIA_V12] {res['file']}: {x}" for x in res.get('fails', [])]
                all_warnings += [f"[MEDIA_V12] {res['file']}: {x}" for x in res.get('warns', [])]
            all_errors += [f'[MEDIA_V12] {x}' for x in mrep.get('global_fails', [])]
            all_warnings += [f'[MEDIA_V12] {x}' for x in mrep.get('global_warns', [])]
    if args.thumbnail:
        e, w = audit_thumbnail(args.thumbnail, args.format)
        all_errors += [f'[THUMBNAIL_V12] {x}' for x in e]
        all_warnings += [f'[THUMBNAIL_V12] {x}' for x in w]
    if args.claims:
        e, w = audit_claims(args.claims, args.channel)
        all_errors += [f'[CLAIMS_V12] {x}' for x in e]
        all_warnings += [f'[CLAIMS_V12] {x}' for x in w]
    if args.video:
        e, w = audit_video(args.video, args.format)
        all_errors += [f'[VIDEO_V12] {x}' for x in e]
        all_warnings += [f'[VIDEO_V12] {x}' for x in w]
    if args.word_timestamps:
        e, w = audit_word_timestamps(args.word_timestamps)
        all_errors += [f'[WORD_TS_V12] {x}' for x in e]
        all_warnings += [f'[WORD_TS_V12] {x}' for x in w]
    if args.cooldown_assets or args.cooldown_archetype:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from asset_cooldown_v11 import check_cooldown_v12
        c_assets = [x.strip() for x in args.cooldown_assets.split(',') if x.strip()]
        ce, cw = check_cooldown_v12(
            args.channel, episode=args.cooldown_episode,
            archetype=args.cooldown_archetype, assets=c_assets,
        )
        all_errors += [f'[COOLDOWN_V12] {x}' for x in ce]
        all_warnings += [f'[COOLDOWN_V12] {x}' for x in cw]

    if not any([args.srt, args.tts_srt, args.seo, args.layout, args.banner, args.audio_timing, args.copyright, args.media_dir, args.thumbnail, args.claims, args.video, args.word_timestamps, args.cooldown_assets, args.cooldown_archetype]):
        ap.print_help()
        sys.exit(2)

    print(f'=== KẾT QUẢ KIỂM ĐỊNH V12.0 ({args.channel} · {args.locale.upper()} · {args.format.upper()}) ===')
    if all_errors:
        print(f'LỖI CHẶN XUẤT ({len(all_errors)}):')
        for e in all_errors:
            print('  [FAIL]', e)
    if all_warnings:
        print(f'CẢNH BÁO TỐI ƯU ({len(all_warnings)}):')
        for w in all_warnings:
            print('  [WARN]', w)
    if not all_errors and not all_warnings:
        print('  [PASS] Đạt 100% chuẩn V12.0!')
    elif not all_errors:
        print('  [PASS WITH WARNINGS] 0 lỗi chặn xuất.')
    sys.exit(1 if all_errors else 0)


if __name__ == '__main__':
    main()
