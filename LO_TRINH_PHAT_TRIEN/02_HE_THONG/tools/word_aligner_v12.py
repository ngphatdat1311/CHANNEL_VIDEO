#!/usr/bin/env python3
"""word_aligner_v12.py — V12.0 Offline CPU Word-Level Forced Aligner (faster-whisper int8).

Chạy hoàn toàn offline 0đ trên CPU 12 cores (dùng ~/.venvs/whisper_align/bin/python):
  1. Nhận file audio giọng nói (hoặc MP4/MP3/WAV) + file phụ đề hiển thị chuẩn chính tả (`phu_de_vi.srt`).
  2. Chạy `faster-whisper` (`compute_type="int8"`, `word_timestamps=True`, `language="vi"`) lấy mốc thời gian từng từ chính xác 0.01s.
  3. Dùng Guided Sequence Alignment để giữ 100% chính tả tiếng Việt chuẩn của `phu_de_vi.srt` (không bị lỗi chính tả/số của ASR)
     và gán mốc `[start, end]` chính xác từng từ cho mọi cue phụ đề.
  4. Xuất `word_timestamps.json` cho:
     - Phụ đề Kinetic Word-Highlight (`drawKineticSubtitleV12` trong `capcut_fx_engine_v10.js`)
     - Khớp chính xác 0.01s cho `Step-Zoom`, `SFX Pop`, `Odometer`, `BGM_CUT`.

Usage:
  python3 02_HE_THONG/tools/word_aligner_v12.py --audio voice_master_vi.wav --srt phu_de_vi.srt --out word_timestamps.json --channel KH
"""
import argparse
import difflib
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

WHISPER_VENV_PY = Path(os.environ.get("WHISPER_VENV_PY", str(Path.home() / ".venvs" / "whisper_align" / "bin" / "python")))
MIX_MATRIX_PATH = Path(__file__).resolve().parents[1] / "config" / "audio_mix_matrix_v12.json"


def _ensure_whisper_interpreter():
    """Re-exec under ~/.venvs/whisper_align/bin/python if invoked with system python3."""
    try:
        import faster_whisper  # noqa: F401
        return
    except ImportError:
        if WHISPER_VENV_PY.exists() and Path(sys.executable).resolve() != WHISPER_VENV_PY.resolve():
            os.execv(str(WHISPER_VENV_PY), [str(WHISPER_VENV_PY), *sys.argv])
        raise SystemExit(
            f"[ERROR] faster-whisper chưa được cài trong {sys.executable} và không thấy {WHISPER_VENV_PY}."
        )


def parse_srt_ts(ts: str) -> float:
    h, m, s_ms = ts.strip().split(":")
    s, ms = s_ms.replace(".", ",").split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0


def parse_srt(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    blocks = re.split(r"\r?\n\s*\r?\n", text.strip())
    cues = []
    for blk in blocks:
        lines = [ln.strip() for ln in blk.strip().splitlines() if ln.strip()]
        if len(lines) < 3 or "-->" not in lines[1]:
            continue
        start_s, end_s = [parse_srt_ts(x) for x in lines[1].split("-->")]
        body = " ".join(lines[2:])
        cues.append({
            "index": len(cues) + 1,
            "start": round(start_s, 3),
            "end": round(end_s, 3),
            "text": body,
        })
    return cues


def norm_token(tok: str) -> str:
    """Chuẩn hóa âm tiết tiếng Việt (bỏ dấu thanh & ký tự câu) để so khớp mạnh với đầu ra ASR."""
    t = tok.lower().replace("đ", "d")
    t = unicodedata.normalize("NFD", t)
    t = "".join(ch for ch in t if unicodedata.category(ch) != "Mn")
    t = re.sub(r"[^a-z0-9]", "", t)
    return t


def expand_display_tokens(cues: list[dict]) -> list[dict]:
    """Tách toàn bộ cue hiển thị thành danh sách từ có giữ nguyên chính tả + chỉ số cue."""
    tokens = []
    for c in cues:
        words = [w for w in c["text"].split() if w.strip()]
        for wi, w in enumerate(words):
            tokens.append({
                "cue_index": c["index"],
                "word_in_cue": wi,
                "w": w,
                "norm": norm_token(w),
                "cue_start": c["start"],
                "cue_end": c["end"],
            })
    return tokens


def align_script_to_whisper(
    script_tokens: list[dict],
    whisper_words: list[dict],
    audio_dur: float,
) -> tuple[list[dict], dict]:
    """Guided alignment: giữ nguyên 100% văn bản chuẩn từ SRT, gán mốc thời gian 0.01s từ faster-whisper."""
    n = len(script_tokens)
    if n == 0:
        return [], {"matched": 0, "total": 0, "match_rate": 0.0}

    s_norms = [t["norm"] for t in script_tokens]
    w_norms = [norm_token(w["word"]) for w in whisper_words]

    # SequenceMatcher finds monotonic optimal matching blocks between script syllables and ASR words
    sm = difflib.SequenceMatcher(None, s_norms, w_norms, autojunk=False)
    assigned: list[tuple[float, float] | None] = [None] * n
    matched = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                ww = whisper_words[j1 + k]
                assigned[i1 + k] = (float(ww["start"]), float(ww["end"]))
                matched += 1
        elif tag == "replace" and (i2 - i1) > 0 and (j2 - j1) > 0:
            # Map replaced span proportionally across the exact whisper time window (handles numbers like "35°C" -> "ba mươi lăm độ xê")
            t0 = float(whisper_words[j1]["start"])
            t1 = float(whisper_words[j2 - 1]["end"])
            span = max(0.08, t1 - t0)
            weights = [max(1, len(script_tokens[i]["w"])) for i in range(i1, i2)]
            wsum = sum(weights)
            cur = t0
            for idx_rel, i in enumerate(range(i1, i2)):
                nxt = t1 if idx_rel == (i2 - i1 - 1) else cur + span * (weights[idx_rel] / wsum)
                assigned[i] = (cur, max(cur + 0.04, nxt))
                cur = nxt

    # Fill any remaining None gaps smoothly using neighboring anchors or original SRT cue bounds
    i = 0
    while i < n:
        if assigned[i] is not None:
            i += 1
            continue
        j = i
        while j < n and assigned[j] is None:
            j += 1
        left_t = assigned[i - 1][1] if i > 0 and assigned[i - 1] is not None else max(0.0, script_tokens[i]["cue_start"])
        right_t = assigned[j][0] if j < n and assigned[j] is not None else min(audio_dur, script_tokens[j - 1]["cue_end"])
        if right_t <= left_t + 0.04:
            right_t = min(audio_dur, left_t + 0.22 * (j - i))
        span = max(0.06, right_t - left_t)
        step = span / (j - i)
        for k in range(j - i):
            t0 = left_t + k * step
            t1 = left_t + (k + 1) * step
            assigned[i + k] = (t0, max(t0 + 0.04, t1))
        i = j

    # Ensure strictly monotonic, zero word-to-word overlap, sanity-clamped against extreme drift, rounded to 0.01s
    flat_words = []
    prev_end = 0.0
    max_drift_s = 12.0 if audio_dur > 120.0 else 6.0
    for tok, pair in zip(script_tokens, assigned):
        s, e = pair if pair is not None else (prev_end, prev_end + 0.15)
        # Guard against multi-second difflib jumps on repeated Vietnamese function words in Long videos
        if tok["cue_end"] > tok["cue_start"] and audio_dur > 15.0:
            if abs(s - tok["cue_start"]) > max_drift_s and abs(e - tok["cue_end"]) > max_drift_s:
                s = max(prev_end, tok["cue_start"])
                e = max(s + 0.06, min(tok["cue_end"], s + 0.25))
        s = max(prev_end, round(s, 2))
        e = max(round(s + 0.04, 2), round(e, 2))
        e = min(round(audio_dur, 2), e) if audio_dur > 0 else e
        if e < s:
            e = s
        flat_words.append({
            "cue_index": tok["cue_index"],
            "w": tok["w"],
            "start": s,
            "end": e,
        })
        prev_end = e

    # Final pass: guarantee consecutive words never overlap (w[i].end <= w[i+1].start)
    for k in range(len(flat_words) - 1):
        if flat_words[k]["end"] > flat_words[k + 1]["start"]:
            mid = round(min(flat_words[k + 1]["start"], flat_words[k]["end"]), 2)
            flat_words[k]["end"] = max(flat_words[k]["start"], mid)

    stats = {
        "exact_matched": matched,
        "total_words": n,
        "exact_match_rate": round(matched / max(1, n), 3),
        "whisper_raw_words": len(whisper_words),
    }
    return flat_words, stats


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        text=True,
    ).strip()
    return float(out)


def fmt_srt_ts(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def decode_audio_ffmpeg_16k(audio_path: Path):
    """Decode any audio/video file to 16kHz mono float32 numpy array via FFmpeg (immune to PyAV version breaks)."""
    import numpy as np
    raw = subprocess.check_output(
        [
            "ffmpeg", "-v", "error", "-i", str(audio_path),
            "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-",
        ]
    )
    return np.frombuffer(raw, dtype=np.float32)


def run_alignment(
    audio_path: Path,
    srt_path: Path | None,
    out_json: Path,
    channel: str = "KH",
    model_size: str = "large-v3-turbo",
    language: str = "vi",
    sync_srt_out: Path | None = None,
    cpu_threads: int = 10,
) -> dict:
    from faster_whisper import WhisperModel

    t_start = time.perf_counter()
    audio_dur = probe_duration(audio_path)
    audio_arr = decode_audio_ffmpeg_16k(audio_path)

    # Build Vietnamese domain initial_prompt from SRT (if provided) to boost proper-noun & number recognition
    cues_pre = parse_srt(srt_path) if (srt_path and srt_path.exists()) else []
    prompt_hint = None
    if cues_pre:
        joined = " ".join(c["text"] for c in cues_pre[:8])
        # Include any capitalized/technical/numeric tokens from full script so Whisper recognizes domain terms
        specials = list(dict.fromkeys(re.findall(r"\b[A-Z][A-Za-z0-9-]{1,}\b|\b\d+(?:[.,]\d+)?[%°A-Za-z]+\b", " ".join(c["text"] for c in cues_pre))))[:25]
        hint_parts = [joined[:180].strip()]
        if specials:
            hint_parts.append("Từ khóa: " + ", ".join(specials))
        prompt_hint = " | ".join(p for p in hint_parts if p)[:320]

    try:
        model = WhisperModel(model_size, device="cpu", compute_type="int8", cpu_threads=cpu_threads)
    except Exception as exc:
        if model_size != "small":
            print(f"  [ALIGN WARN] Không nạp được '{model_size}' ({exc}) -> tự động dự phòng 'small'", flush=True)
            model_size = "small"
            model = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=cpu_threads)
        else:
            raise
    segments, info = model.transcribe(
        audio_arr,
        language=language,
        word_timestamps=True,
        beam_size=2,
        initial_prompt=prompt_hint,
        vad_filter=True,
        vad_parameters={"min_silence_duration_ms": 220},
    )

    whisper_words = []
    for seg in segments:
        if seg.words:
            for w in seg.words:
                txt = (w.word or "").strip()
                if txt:
                    whisper_words.append({
                        "word": txt,
                        "start": round(float(w.start), 3),
                        "end": round(float(w.end), 3),
                        "prob": round(float(getattr(w, "probability", 1.0)), 3),
                    })

    # Load channel highlight color from audio_mix_matrix_v12.json
    accent_hex = "#FFE156"
    if MIX_MATRIX_PATH.exists():
        mm = json.loads(MIX_MATRIX_PATH.read_text(encoding="utf-8"))
        accent_hex = mm.get("channels", {}).get(channel.upper(), {}).get("subtitle_highlight_hex", accent_hex)

    cues_out = []
    flat_words = []
    align_stats = {"whisper_raw_words": len(whisper_words)}

    if srt_path and srt_path.exists():
        cues = cues_pre
        script_tokens = expand_display_tokens(cues)
        flat_words, align_stats = align_script_to_whisper(script_tokens, whisper_words, audio_dur)
        by_cue: dict[int, list[dict]] = {}
        for fw in flat_words:
            by_cue.setdefault(fw["cue_index"], []).append({
                "w": fw["w"],
                "start": fw["start"],
                "end": fw["end"],
            })
        for c in cues:
            wlist = by_cue.get(c["index"], [])
            c_start = wlist[0]["start"] if wlist else c["start"]
            c_end = wlist[-1]["end"] if wlist else c["end"]
            cues_out.append({
                "index": c["index"],
                "start": round(c_start, 2),
                "end": round(c_end, 2),
                "text": c["text"],
                "words": wlist,
            })
        # Always enforce overlap-free cue boundaries & >= 0.72s readable floor in BOTH cues_out AND sync_srt_out!
        min_dur = 0.72
        for i in range(len(cues_out)):
            s, e = cues_out[i]["start"], cues_out[i]["end"]
            nxt_s = cues_out[i + 1]["start"] if i + 1 < len(cues_out) else max(audio_dur, e + 0.5)
            if e > nxt_s - 0.01:
                e = max(s + 0.12, round(nxt_s - 0.01, 2))
            if e - s < min_dur:
                e_ext = min(round(nxt_s - 0.01, 2), round(s + min_dur, 2))
                e = max(e, e_ext)
                if e - s < min_dur and i > 0:
                    need = round(min_dur - (e - s), 2)
                    prev_s, prev_e = cues_out[i - 1]["start"], cues_out[i - 1]["end"]
                    slack = max(0.0, round((prev_e - prev_s) - min_dur, 2))
                    take = min(need, slack)
                    if take > 0:
                        cues_out[i - 1]["end"] = round(prev_e - take, 2)
                        s = round(cues_out[i - 1]["end"] + 0.01, 2)
            cues_out[i]["start"], cues_out[i]["end"] = round(s, 2), round(e, 2)
        if sync_srt_out:
            blocks = [f"{c['index']}\n{fmt_srt_ts(c['start'])} --> {fmt_srt_ts(c['end'])}\n{c['text']}" for c in cues_out]
            sync_srt_out.write_text("\n\n".join(blocks) + "\n", encoding="utf-8")
    else:
        # Pure ASR output grouped into ~6-word 1-line cues
        flat_words = [{"cue_index": (i // 6) + 1, "w": w["word"], "start": round(w["start"], 2), "end": round(w["end"], 2)} for i, w in enumerate(whisper_words)]
        for i in range(0, len(flat_words), 6):
            grp = flat_words[i:i + 6]
            cues_out.append({
                "index": (i // 6) + 1,
                "start": grp[0]["start"],
                "end": grp[-1]["end"],
                "text": " ".join(x["w"] for x in grp),
                "words": [{"w": x["w"], "start": x["start"], "end": x["end"]} for x in grp],
            })

    elapsed = round(time.perf_counter() - t_start, 2)
    payload = {
        "version": "12.0",
        "engine": f"faster-whisper-{model_size}-int8-cpu",
        "channel": channel.upper(),
        "highlight_color": accent_hex,
        "audio_file": str(audio_path.name),
        "audio_duration_s": round(audio_dur, 2),
        "align_elapsed_s": elapsed,
        "stats": align_stats,
        "cues": cues_out,
        "flat_words": flat_words,
    }
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return payload


def main():
    _ensure_whisper_interpreter()
    ap = argparse.ArgumentParser(description="V12.0 Offline CPU Word-Level Aligner (faster-whisper int8)")
    ap.add_argument("--audio", type=Path, required=True, help="Audio/MP4 đầu vào (.wav/.mp3/.mp4)")
    ap.add_argument("--srt", type=Path, default=None, help="File phu_de_vi.srt chuẩn chính tả để Guided Alignment")
    ap.add_argument("--out", type=Path, required=True, help="File word_timestamps.json đầu ra")
    ap.add_argument("--sync-srt-out", type=Path, default=None, help="Tùy chọn: xuất thêm file .srt có mốc câu căn chuẩn 0.01s")
    ap.add_argument("--channel", default="KH", help="Mã kênh (KH, LS, SH, LK, TC, TT, SA, TN, QL, MB)")
    ap.add_argument("--model", default="large-v3-turbo", choices=["tiny", "base", "small", "medium", "large-v3-turbo", "turbo"], help="Model Whisper (mặc định large-v3-turbo int8 cho độ chính xác tiếng Việt cao nhất)")
    ap.add_argument("--language", default="vi")
    ap.add_argument("--threads", type=int, default=10)
    args = ap.parse_args()

    res = run_alignment(
        audio_path=args.audio,
        srt_path=args.srt,
        out_json=args.out,
        channel=args.channel,
        model_size=args.model,
        language=args.language,
        sync_srt_out=args.sync_srt_out,
        cpu_threads=args.threads,
    )
    st = res["stats"]
    print(
        f"[ALIGN V12 OK] {res['audio_file']} ({res['audio_duration_s']}s) -> {args.out.name} "
        f"| model={args.model}-int8 | elapsed={res['align_elapsed_s']}s "
        f"| cues={len(res['cues'])} | words={len(res['flat_words'])} "
        f"| exact_match={st.get('exact_match_rate', 0)*100:.1f}%"
    )


if __name__ == "__main__":
    main()
