#!/usr/bin/env python3
"""
voiceover_studio_v9.py — V9.5 Human Storyteller × Jenny Huỳnh Pacing Voice Studio (0-VND Multi-Engine)
======================================================================================================
Upgraded per 2026-12-13 Owner Directive across ALL 10 channels:
  1. Cohesive Paragraph-Mode Default (`--mode paragraph`): synthesizes complete narrative acts in one
     continuous pass so vocal tone, emotion, and storytelling arc flow naturally with ZERO choppy
     sentence-to-sentence tone jumps or random shouting!
  2. Natural Human Conversational Pacing (NO rushed rap-reading, NO atempo > 1.05!):
     - Shorts: `3.65–4.20 w/s` (sweet spot `3.90 w/s`), crisp `0.15s` silence cleanup, `0.16s` connected
       gaps, `0.34s` emphasis/punchline pause, `0.42s` dramatic `TWIST` drop.
     - Long: `3.35–3.80 w/s` (sweet spot `3.55 w/s`), `0.21s` silence cleanup, `0.24s` gaps.
  3. Jenny Huỳnh CapCut BGM Drop-Out (`bgm_cuts`): automatically mutes BGM for `0.35–0.55s` right on
     `TWIST` / `PUNCHLINE` / `DEADPAN` / `SHOCK` beats (or any line with `"bgm_cut": true`) so key reveals
     and SFX punch straight through!
  4. Automatic Consistency Diagnostics + Mandatory Full-Audio 5-Point Comprehension Audit (`audio_audit_v95.md`):
     flags rushed cues, RMS volume jumps (> 4.5 dB), and exports `full_audio_audit_vi.mp3` for mandatory
     0:00→end ear inspection via `read_file`.
"""
import argparse
import base64
import json
import math
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import wave
from pathlib import Path

SYS_DIR = Path(__file__).resolve().parents[1]
V9_IDENTITIES = SYS_DIR / "config" / "v9_channel_identities.json"
MIX_MATRIX_PATH = SYS_DIR / "config" / "audio_mix_matrix_v12.json"
PRONUNCIATION_DICT_PATH = SYS_DIR / "config" / "pronunciation_dict.json"
WORD_ALIGNER_SCRIPT = SYS_DIR / "tools" / "word_aligner_v12.py"
WHISPER_VENV_PY = Path(os.environ.get("WHISPER_VENV_PY", str(Path.home() / ".venvs" / "whisper_align" / "bin" / "python")))
DEFAULT_KEY_FILE = Path.home() / ".config" / "lo_trinh_v8" / "gemini_api_key.txt"
DEFAULT_KEYS_POOL_FILE = Path.home() / ".config" / "lo_trinh_v8" / "gemini_api_keys.txt"
VIENEU_PYTHON = Path(os.environ.get("VIENEU_PYTHON", str(Path.home() / ".venvs" / "vieneu_tts" / "bin" / "python")))

GEMINI_TTS_MODEL_CHAIN = [
    "gemini-3.1-flash-tts-preview",
    "gemini-2.5-flash-preview-tts",
]

_PRON_CACHE: dict | None = None


def normalize_tts_vi(text: str) -> str:
    """Safely normalize Vietnamese units/acronyms/symbols for TTS ONLY using pronunciation_dict.json."""
    global _PRON_CACHE
    if not text or not PRONUNCIATION_DICT_PATH.exists():
        return text
    if _PRON_CACHE is None:
        _PRON_CACHE = json.loads(PRONUNCIATION_DICT_PATH.read_text(encoding="utf-8"))
    out = text
    # 1. Units immediately after numbers (sorted longest-first to avoid partial matches like kWh vs W)
    units = _PRON_CACHE.get("vi_units_after_number", {})
    for unit in sorted(units.keys(), key=len, reverse=True):
        spoken = units[unit]
        pat = re.compile(r"(\d[\d.,]*)\s*" + re.escape(unit) + r"(?![A-Za-zÀ-ỹ0-9/°])")
        out = pat.sub(lambda m, sp=spoken: f"{m.group(1)} {sp}", out)
    # 2. Exact-case technical acronyms & terms (sorted longest-first, whole-token boundaries)
    acronyms = _PRON_CACHE.get("vi_acronyms_and_terms", {})
    for term in sorted(acronyms.keys(), key=len, reverse=True):
        spoken = acronyms[term]
        pat = re.compile(r"(?<![A-Za-zÀ-ỹ0-9])" + re.escape(term) + r"(?![A-Za-zÀ-ỹ0-9])")
        out = pat.sub(spoken, out)
    # 3. Symbols
    symbols = _PRON_CACHE.get("vi_symbols", {})
    for sym, spoken in symbols.items():
        if sym in out:
            out = out.replace(sym, f" {spoken} ")
    # 4. Prevent doubled classifier words when source text already says e.g. "khí CO2" -> "khí xê ô hai"
    out = re.sub(r"\b(khí|điện|tia)\s+\1\b", r"\1", out, flags=re.IGNORECASE)
    return re.sub(r"\s{2,}", " ", out).strip()


def _build_smooth_bgm_cut_expr(
    bgm_cuts: list[tuple[float, float]],
    total_dur: float,
    floor_gain: float = 0.02,
    ramp_s: float = 0.05,
) -> str:
    """Click-free 50ms ramped volume multiplier for BGM_CUT beats."""
    terms: list[str] = []
    for s0, e0 in bgm_cuts:
        s = max(0.0, s0)
        e = min(total_dur, e0)
        if e <= s:
            continue
        r = min(ramp_s, max(0.015, (e - s) * 0.25))
        s_in = s + r
        e_out = e - r
        span = 1.0 - floor_gain
        term = (
            f"if(between(t,{s:.3f},{s_in:.3f}),"
            f"1.0-{span:.3f}*((t-{s:.3f})/{r:.3f}),"
            f"if(between(t,{s_in:.3f},{e_out:.3f}),{floor_gain:.3f},"
            f"if(between(t,{e_out:.3f},{e:.3f}),"
            f"{floor_gain:.3f}+{span:.3f}*((t-{e_out:.3f})/{r:.3f}),1.0)))"
        )
        terms.append(term)
    return "*".join(f"({t})" for t in terms) if terms else ""


def _two_pass_loudnorm_wav(
    in_wav: Path,
    out_wav: Path,
    pre_af: str = "",
    target_lufs: float = -14.0,
    target_tp: float = -1.5,
    target_lra: float = 10.0,
) -> None:
    """Broadcast 2-pass linear loudnorm (zero pumping, exact target LUFS)."""
    with tempfile.TemporaryDirectory(prefix="v12_ln_") as td:
        src = in_wav
        if pre_af:
            staged = Path(td) / "pre.wav"
            subprocess.run(
                ["ffmpeg", "-y", "-loglevel", "error", "-i", str(in_wav),
                 "-af", pre_af, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(staged)],
                check=True,
            )
            src = staged
        p1 = subprocess.run(
            ["ffmpeg", "-hide_banner", "-i", str(src),
             "-af", f"loudnorm=I={target_lufs}:TP={target_tp}:LRA={target_lra}:print_format=json",
             "-f", "null", "-"],
            capture_output=True, text=True, check=True,
        )
        m = re.search(r"\{\s*\"input_i\"[\s\S]*?\}", p1.stderr)
        if m:
            st = json.loads(m.group(0))
            ln_af = (
                f"loudnorm=I={target_lufs}:TP={target_tp}:LRA={target_lra}:"
                f"measured_I={st['input_i']}:measured_LRA={st['input_lra']}:"
                f"measured_TP={st['input_tp']}:measured_thresh={st['input_thresh']}:"
                f"offset={st['target_offset']}:linear=true"
            )
        else:
            ln_af = f"loudnorm=I={target_lufs}:TP={target_tp}:LRA={target_lra}"
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-i", str(src),
             "-af", ln_af, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(out_wav)],
            check=True,
        )


def load_v9_config() -> dict:
    return json.loads(V9_IDENTITIES.read_text(encoding="utf-8"))


def load_mix_profile(channel_code: str) -> dict:
    """V12.0 10-Channel Genre-Matched Audio Mixing Matrix (zero pumping, voice-first clarity)."""
    base = {
        "sfx_db": -3.5,
        "bgm_db": -16.5,
        "bgm_eq_cut_hz": 2400,
        "bgm_eq_cut_db": -3.0,
        "sc_threshold": 0.045,
        "sc_ratio": 1.65,
        "sc_attack_ms": 28,
        "sc_release_ms": 380,
    }
    if MIX_MATRIX_PATH.exists():
        mm = json.loads(MIX_MATRIX_PATH.read_text(encoding="utf-8"))
        base.update(mm.get("defaults", {}))
        base.update(mm.get("channels", {}).get(channel_code.upper(), {}))
    return base


def load_gemini_keys() -> list[str]:
    keys: list[str] = []
    env_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if env_key:
        keys.append(env_key)
    for fp in (DEFAULT_KEYS_POOL_FILE, DEFAULT_KEY_FILE):
        if fp.exists():
            for line in fp.read_text(encoding="utf-8").splitlines():
                k = line.strip()
                if k and not k.startswith("#") and k not in keys:
                    keys.append(k)
    return keys


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
        text=True,
    )
    return float(json.loads(out)["format"]["duration"])


def measure_lufs(path: Path) -> tuple[float | None, float | None]:
    p = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    i_m = re.findall(r"I:\s*(-?\d+\.\d+)\s*LUFS", p.stderr)
    tp_m = re.findall(r"Peak:\s*(-?\d+\.\d+)\s*dBFS", p.stderr)
    return (float(i_m[-1]) if i_m else None, float(tp_m[-1]) if tp_m else None)


def fmt_srt_ts(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def synthesize_gemini_line(
    api_keys: list[str],
    voice_name: str,
    acting_prompt: str,
    spoken_text: str,
    out_wav: Path,
    fmt: str = "short",
    exhausted_pairs: set[tuple[int, str]] | None = None,
    locked_model: str | None = None,
) -> str:
    """V12.0 Single-Model-Locked multi-key Gemini TTS synthesizer (NEVER mixes 3.1 + 2.5 mid-episode!)."""
    if exhausted_pairs is None:
        exhausted_pairs = set()
    if not api_keys:
        raise RuntimeError("No Gemini API keys configured.")

    pace_rule = (
        "NHỊP KỂ CHUYỆN YOUTUBE SHORTS TỰ NHIÊN, SẮC GỌN & CUỐN HÚT (V12.0 — phong cách storyteller triệu view VN): "
        "nói tự nhiên, dứt khoát và giàu năng lượng (~4,2–4,6 từ/giây), "
        "rõ từng chữ, có đầu có đuôi, NHẤN NHÁ cảm xúc thật ở từ khóa bất ngờ, cú lật và câu đùa, "
        "giữ hơi thở ngắt nhịp tự nhiên để người nghe hiểu liền — TUYỆT ĐỐI không kéo chậm rề rà, không đọc liên thanh vô hồn!"
        if fmt == "short"
        else "NHỊP KỂ CHUYỆN PHIM TÀI LIỆU / EXPLAINER CUỐN HÚT (V12.0 — ngang tầm CDTeam / Kiến Thức Thú Vị): "
        "truyền cảm, sắc gọn, mạch lạc (~4,1–4,5 từ/giây ở tốc độ tự nhiên 1,00x), lên xuống giọng linh hoạt theo từng nút thắt, "
        "nhấn mạnh đúng trọng tâm và ngắt nghỉ tự nhiên — TUYỆT ĐỐI không đọc chậm rề hay buồn ngủ!"
    )

    # V12.0 HARD LOCK: once paragraph 1 succeeds on a model, all subsequent paragraphs MUST stay on that exact model!
    model_chain = [locked_model] if locked_model else list(GEMINI_TTS_MODEL_CHAIN)
    last_err = "unknown"
    for mdl in model_chain:
        # Allow a second cool-down sweep across keys if locked to a single model and hit transient 429
        sweeps = 2 if locked_model else 1
        for sweep in range(sweeps):
            if sweep == 1:
                print(f"    [GEMINI V12 LOCK RETRY] Waiting 3.0s before retrying locked model '{mdl}' across key pool...", flush=True)
                time.sleep(3.0)
                for kidx in range(len(api_keys)):
                    exhausted_pairs.discard((kidx, mdl))
            for kidx, api_key in enumerate(api_keys):
                if (kidx, mdl) in exhausted_pairs:
                    continue
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{mdl}:generateContent?key={api_key}"
                if "lite-tts" in mdl or "3.8-flash-tts" in mdl:
                    payload = {
                        "contents": [{"role": "user", "parts": [{"text": spoken_text.strip()}]}],
                        "generationConfig": {
                            "responseModalities": ["AUDIO"],
                            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice_name}}},
                        },
                    }
                else:
                    prompt_text = (
                        f"Bạn là host kể chuyện YouTube chuyên nghiệp người Việt.\n"
                        f"- Phong cách & cảm xúc: {acting_prompt}\n"
                        f"- Nhịp độ bắt buộc: {pace_rule}\n"
                        f"- Chỉ đọc đúng câu tiếng Việt sau (không thêm lời bình hay mở đầu):\n{spoken_text.strip()}"
                    )
                    payload = {
                        "contents": [{"role": "user", "parts": [{"text": prompt_text}]}],
                        "generationConfig": {
                            "responseModalities": ["AUDIO"],
                            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice_name}}},
                        },
                    }
                body = json.dumps(payload).encode("utf-8")
                req_timeout = 80 if fmt == "long" else 65
                for attempt in range(2):
                    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"}, method="POST")
                    try:
                        print(f"    [GEMINI TRY] {mdl}#k{kidx+1} ({voice_name})...", flush=True)
                        with urllib.request.urlopen(req, timeout=req_timeout) as resp:
                            data = json.loads(resp.read().decode("utf-8"))
                        cands = data.get("candidates") or []
                        parts = (cands[0].get("content") or {}).get("parts") or [] if cands else []
                        audio_part = next((pt for pt in parts if isinstance(pt, dict) and "inlineData" in pt), None)
                        if not audio_part:
                            raise RuntimeError(f"No inlineData audio in Gemini response: {str(data)[:180]}")
                        raw = base64.b64decode(audio_part["inlineData"]["data"])
                        if raw[:4] == b"RIFF":
                            out_wav.write_bytes(raw)
                        else:
                            with wave.open(str(out_wav), "wb") as wf:
                                wf.setnchannels(1)
                                wf.setsampwidth(2)
                                wf.setframerate(24000)
                                wf.writeframes(raw)
                        if out_wav.stat().st_size > 512:
                            dur_chk = probe_duration(out_wav)
                            max_ok = max(7.5, len(spoken_text.split()) / 1.70 + 3.5)
                            if dur_chk > max_ok and attempt == 0:
                                print(f"    [GEMINI RETRY] Possible duplicate loop ({dur_chk:.2f}s > {max_ok:.2f}s), retrying...", flush=True)
                                continue
                            print(f"    [GEMINI OK] {mdl}#k{kidx+1} -> {out_wav.stat().st_size} B ({dur_chk:.2f}s)", flush=True)
                            return f"{mdl}#k{kidx+1}"
                    except urllib.error.HTTPError as exc:
                        err_txt = exc.read().decode("utf-8", errors="ignore")[:220]
                        last_err = f"{mdl}#k{kidx+1} HTTP {exc.code}: {err_txt}"
                        print(f"    [GEMINI ERR] {last_err}", flush=True)
                        if exc.code == 429 and attempt == 0 and "quota" not in err_txt.lower():
                            time.sleep(2.5)
                            continue
                        if exc.code in (400, 403, 404, 429):
                            exhausted_pairs.add((kidx, mdl))
                            break
                        time.sleep(1.0)
                    except Exception as exc:
                        last_err = f"{mdl}#k{kidx+1}: {exc}"
                        print(f"    [GEMINI EXC] {last_err}", flush=True)
                        if attempt == 0:
                            time.sleep(1.2)
                            continue
                        exhausted_pairs.add((kidx, mdl))
                        break
    raise RuntimeError(f"Gemini TTS failed under V12 Single-Model Lock ({locked_model or 'auto'} / {voice_name}): {last_err}")


def synthesize_vieneu_v9_batch(
    jobs: list[dict],
    default_temp: float = 0.52,
    silence_p: float = 0.05,
) -> None:
    """Synthesize lines using local VieNeu-TTS v3 Turbo (supports both preset voices and Zero-Shot ref_audio cloning)."""
    if not jobs:
        return
    if not VIENEU_PYTHON.exists():
        raise RuntimeError(f"VieNeu-TTS venv python not found at {VIENEU_PYTHON}")

    helper = r'''
import json, sys
from pathlib import Path
from vieneu import Vieneu

cfg = json.loads(sys.stdin.read())
try:
    tts = Vieneu(mode="v3turbo", precision="int8")
except TypeError:
    tts = Vieneu()

vcache = {}
for j in cfg["jobs"]:
    ref_audio = j.get("ref_audio")
    temp = float(j.get("temperature", cfg["default_temp"]))
    top_k = int(j.get("top_k", 25))
    top_p = float(j.get("top_p", 0.92))
    sil_p = float(j.get("silence_p", cfg["silence_p"]))
    if ref_audio and Path(ref_audio).exists():
        audio = tts.infer(
            text=j["text"],
            ref_audio=str(ref_audio),
            denoise=True,
            temperature=temp,
            top_k=top_k,
            top_p=top_p,
            repetition_penalty=1.18,
            silence_p=sil_p,
        )
        tag = f"CLONE:{Path(ref_audio).name}"
    else:
        vn = j["voice"]
        if vn not in vcache:
            vcache[vn] = tts.get_preset_voice(vn)
        audio = tts.infer(
            text=j["text"],
            voice=vcache[vn],
            temperature=temp,
            top_k=top_k,
            top_p=top_p,
            repetition_penalty=1.18,
            silence_p=sil_p,
        )
        tag = f"PRESET:{vn}"
    tts.save(audio, j["out_wav"])
    print(f"  [VIENEU V9 OK] {j['label']} ({tag}, T={temp:.2f}) -> {len(audio)/48000:.2f}s", flush=True)
tts.close()
'''
    payload = json.dumps({"jobs": jobs, "default_temp": default_temp, "silence_p": silence_p}, ensure_ascii=False)
    subprocess.run([str(VIENEU_PYTHON), "-c", helper], input=payload, text=True, check=True)


def measure_rms_db(wav_path: Path) -> float:
    """Measure average RMS loudness in dBFS for segment consistency audit."""
    with wave.open(str(wav_path), "rb") as wf:
        ch = wf.getnchannels()
        nframes = wf.getnframes()
        raw = wf.readframes(nframes)
    if nframes == 0:
        return -90.0
    samples = struct.unpack(f"<{nframes * ch}h", raw)
    if ch > 1:
        samples = samples[::ch]
    mean_sq = sum(s * s for s in samples) / max(1, len(samples))
    rms = math.sqrt(mean_sq) / 32768.0
    return round(20.0 * math.log10(max(1e-6, rms)), 2)


def trim_youtube_pacing(
    raw_wav: Path,
    clean_wav: Path,
    gender: str = "male",
    spoken_text: str = "",
    fmt: str = "short",
    max_tempo: float = 1.04,
    min_tempo: float = 0.97,
) -> tuple[float, float]:
    """V10.4 Natural Viral Vietnamese YouTube Pacing + Clean Single-Pass Prep (ZERO metallic 3.2kHz boost, ZERO double compression).
    Enforces V10.2 HARD BAN on atempo < 0.95 (clamped to [0.97, 1.04]):
      - Shorts: 4.10–4.75 w/s (sweet 4.35 w/s)
      - Long:   4.00–4.65 w/s (sweet 4.25 w/s)
    Returns (duration_s, applied_tempo)."""
    hp = 92 if gender == "female" else 72
    # V12.0 Natural Breath Preservation: avoid chopping off natural human micro-breaths!
    stop_dur = 0.18 if fmt == "short" else 0.24
    target_wps_min = 4.10 if fmt == "short" else 4.00
    target_wps_sweet = 4.35 if fmt == "short" else 4.25
    target_wps_max = 4.75 if fmt == "short" else 4.65
    # Hard safety floor: NEVER slow audio below 0.95x (V10.2/V12 Supreme Law)
    eff_min_tempo = max(0.95, min_tempo)

    tmp1 = clean_wav.with_suffix(".tmp_jumpcut.wav")
    af1 = (
        f"highpass=f={hp},lowpass=f=13500,"
        f"silenceremove=start_periods=1:start_duration=0.02:start_threshold=-45dB:"
        f"stop_periods=-1:stop_duration={stop_dur:.2f}:stop_threshold=-44dB,"
        f"areverse,silenceremove=start_periods=1:start_duration=0.02:start_threshold=-45dB,areverse"
    )
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw_wav),
         "-af", af1, "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", str(tmp1)],
        check=True,
    )
    dur1 = probe_duration(tmp1)
    tempo = 1.00
    if spoken_text and dur1 > 0.35:
        wps = len(spoken_text.split()) / dur1
        if wps > target_wps_max:
            tempo = max(eff_min_tempo, target_wps_sweet / wps)
        elif wps < target_wps_min:
            tempo = min(max_tempo, target_wps_sweet / max(wps, 1.5))

    # Single gentle de-ess & edge micro-fade only; gentle warmth + 1.5:1 compression + -14 LUFS happen ONCE in assemble_and_master()
    af_parts = []
    if abs(tempo - 1.0) >= 0.005:
        af_parts.append(f"atempo={tempo:.3f}")
    af_parts += [
        "equalizer=f=7200:t=q:w=1.8:g=-1.2",
        f"afade=t=in:d=0.010,afade=t=out:st={max(0.05, dur1/tempo - 0.015):.3f}:d=0.012",
    ]
    af2 = ",".join(af_parts)
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp1),
         "-af", af2, "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", str(clean_wav)],
        check=True,
    )
    tmp1.unlink(missing_ok=True)
    return probe_duration(clean_wav), round(tempo, 3)


def align_lines_inside_paragraph(clean_wav: Path, para_lines: list[dict], fps: int = 24) -> list[tuple[float, float, list[float]]]:
    """Locate natural sentence boundaries inside a continuous paragraph WAV by snapping proportional
    word-count estimates to the quietest 60ms RMS valley within +-22% of expected split points."""
    with wave.open(str(clean_wav), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        nframes = wf.getnframes()
        raw = wf.readframes(nframes)
    samples = struct.unpack(f"<{nframes * ch}h", raw)
    if ch > 1:
        samples = samples[::ch]
    dur = len(samples) / sr
    if len(para_lines) <= 1:
        return [(0.0, round(dur, 3), extract_amplitude_24fps(clean_wav, fps=fps))]

    # Compute 20ms RMS energy envelope for crisp silence-valley snapping
    hop = max(1, int(sr * 0.02))
    win = max(1, int(sr * 0.06))
    n_bins = max(1, (len(samples) - win) // hop + 1)
    rms = []
    for b in range(n_bins):
        seg = samples[b * hop : b * hop + win]
        rms.append(math.sqrt(sum(s * s for s in seg) / max(1, len(seg))) / 32768.0)

    weights = [max(1, len((ln.get("text_tts") or ln["text_display"]).split())) for ln in para_lines]
    tot_w = sum(weights)
    cuts = [0.0]
    cum_w = 0
    for wi in weights[:-1]:
        cum_w += wi
        expected = dur * (cum_w / tot_w)
        lo = max(cuts[-1] + 0.45, expected - min(1.3, dur * 0.14))
        hi = min(dur - 0.45, expected + min(1.3, dur * 0.14))
        b_lo = max(0, int(lo / 0.02))
        b_hi = min(len(rms) - 1, int(hi / 0.02))
        if b_hi > b_lo:
            # Prefer quietest valley weighted gently toward expected position
            best_b = min(
                range(b_lo, b_hi + 1),
                key=lambda b: rms[b] + 0.015 * abs((b * 0.02 + 0.03) - expected),
            )
            cut_t = round(best_b * 0.02 + 0.03, 3)
        else:
            cut_t = round(expected, 3)
        cuts.append(cut_t)
    cuts.append(round(dur, 3))

    full_amp = extract_amplitude_24fps(clean_wav, fps=fps)
    out = []
    for i in range(len(para_lines)):
        s0, s1 = cuts[i], cuts[i + 1]
        f0 = max(0, int(round(s0 * fps)))
        f1 = min(len(full_amp), max(f0 + 1, int(round(s1 * fps))))
        out.append((s0, s1, full_amp[f0:f1]))
    return out


def extract_amplitude_24fps(wav_path: Path, fps: int = 24) -> list[float]:
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        nframes = wf.getnframes()
        raw = wf.readframes(nframes)
    samples = struct.unpack(f"<{nframes * ch}h", raw)
    if ch > 1:
        samples = samples[::ch]
    step = max(1, int(round(sr / fps)))
    rms = []
    for i in range(0, len(samples), step):
        chunk = samples[i:i + step]
        if not chunk:
            break
        rms.append(math.sqrt(sum(s * s for s in chunk) / len(chunk)) / 32768.0)
    if not rms:
        return [0.0]
    peak = max(0.06, sorted(rms)[int(len(rms) * 0.92)])
    return [round(min(1.0, v / peak), 3) for v in rms]


def wrap_vi_srt_chunks(text: str, max_line_chars: int = 34, max_lines: int = 2) -> list[str]:
    words = text.strip().split()
    if not words:
        return []
    lines: list[str] = []
    cur = ""
    for w in words:
        cand = f"{cur} {w}".strip()
        if len(cand) <= max_line_chars or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return ["\n".join(lines[i:i + max_lines]) for i in range(0, len(lines), max_lines)]


def assemble_and_master(
    line_wavs: list[tuple[float, Path]],
    total_dur: float,
    out_master: Path,
    sfx_wav: Path | None = None,
    bgm_wav: Path | None = None,
    out_mix: Path | None = None,
    bgm_cuts: list[tuple[float, float]] | None = None,
    channel_code: str = "KH",
) -> dict:
    mix_prof = load_mix_profile(channel_code)
    bgm_db = float(mix_prof["bgm_db"])
    sfx_db = float(mix_prof["sfx_db"])
    eq_hz = int(mix_prof["bgm_eq_cut_hz"])
    eq_db = float(mix_prof["bgm_eq_cut_db"])
    sc_thr = float(mix_prof["sc_threshold"])
    sc_rat = float(mix_prof["sc_ratio"])
    sc_atk = int(mix_prof["sc_attack_ms"])
    sc_rel = int(mix_prof["sc_release_ms"])

    tmp = Path(tempfile.mkdtemp(prefix="v12_master_"))
    try:
        raw_dialogue = tmp / "dialogue_raw.wav"
        cmd = ["ffmpeg", "-y", "-loglevel", "error"]
        filters, labels = [], []
        for i, (t0, wpath) in enumerate(line_wavs):
            cmd += ["-i", str(wpath)]
            delay_ms = max(0, int(round(t0 * 1000)))
            filters.append(f"[{i}:a]aformat=channel_layouts=stereo,adelay={delay_ms}|{delay_ms}[v{i}]")
            labels.append(f"[v{i}]")
        filters.append(
            "".join(labels)
            + f"amix=inputs={len(labels)}:normalize=0:dropout_transition=0,"
              f"apad=whole_dur={total_dur:.3f},atrim=duration={total_dur:.3f}[vraw]"
        )
        subprocess.run(
            cmd + ["-filter_complex", ";".join(filters), "-map", "[vraw]",
                   "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(raw_dialogue)],
            check=True,
        )
        # Broadcast 2-pass linear loudnorm for Dialogue Master (zero dynamic pumping, exact -14.0 LUFS)
        _two_pass_loudnorm_wav(
            raw_dialogue,
            out_master,
            pre_af="highpass=f=75,equalizer=f=200:t=q:w=1.5:g=0.8,acompressor=threshold=-24dB:ratio=1.5:attack=15:release=180:makeup=1.1",
            target_lufs=-14.0,
            target_tp=-1.5,
            target_lra=11.0,
        )
        # Smooth 50ms ramped BGM drop-out windows on TWIST / PUNCHLINE / DEADPAN beats (ZERO digital click/pop!)
        cut_flt = ""
        if bgm_cuts:
            expr = _build_smooth_bgm_cut_expr(bgm_cuts, total_dur=total_dur, floor_gain=0.02, ramp_s=0.05)
            if expr:
                cut_flt = f",volume='{expr}':eval=frame"

        fade_out_st = max(0.1, total_dur - 0.35)
        # V12.1 Zero-Pumping Genre-Matched Mix (seamless loop on Long videos + vocal-pocket EQ carve + smooth fades)
        bgm_chain = (
            f"atrim=0:{total_dur:.3f},asetpts=PTS-STARTPTS,"
            f"aresample=48000,aformat=channel_layouts=stereo,"
            f"loudnorm=I=-14:TP=-1.5:LRA=9,"
            f"equalizer=f={eq_hz}:t=q:w=1.1:g={eq_db:.1f},"
            f"volume={bgm_db:.1f}dB{cut_flt},"
            f"afade=t=in:st=0:d=0.20,afade=t=out:st={fade_out_st:.2f}:d=0.35"
        )
        sc_bgm = f"sidechaincompress=threshold={sc_thr:.3f}:ratio={sc_rat:.2f}:attack={sc_atk}:release={sc_rel}:makeup=1"

        if out_mix is not None:
            pre_mix = tmp / "pre_mix.wav"
            if sfx_wav and sfx_wav.exists() and bgm_wav and bgm_wav.exists():
                mix_flt = (
                    "[0:a]asplit=3[v_m][v_sc1][v_sc2];"
                    f"[1:a]aresample=48000,aformat=channel_layouts=stereo,volume={sfx_db:.1f}dB,apad=whole_dur={total_dur:.3f},atrim=duration={total_dur:.3f}[sfx_in];"
                    "[sfx_in][v_sc1]sidechaincompress=threshold=0.040:ratio=2.4:attack=15:release=260:makeup=1[sfx_d];"
                    f"[2:a]{bgm_chain}[bgm_in];"
                    f"[bgm_in][v_sc2]{sc_bgm}[bgm_d];"
                    "[v_m][sfx_d][bgm_d]amix=inputs=3:normalize=0:dropout_transition=0,alimiter=limit=0.95:level=0:latency=1,"
                    f"atrim=duration={total_dur:.3f}[out]"
                )
                subprocess.run(
                    ["ffmpeg", "-y", "-loglevel", "error", "-i", str(out_master), "-i", str(sfx_wav), "-stream_loop", "-1", "-i", str(bgm_wav),
                     "-filter_complex", mix_flt, "-map", "[out]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(pre_mix)],
                    check=True,
                )
                _two_pass_loudnorm_wav(pre_mix, out_mix, target_lufs=-14.0, target_tp=-1.5, target_lra=10.0)
            elif sfx_wav and sfx_wav.exists():
                mix_flt = (
                    "[0:a]asplit=2[v_m][v_sc1];"
                    f"[1:a]aresample=48000,aformat=channel_layouts=stereo,volume={sfx_db:.1f}dB,apad=whole_dur={total_dur:.3f},atrim=duration={total_dur:.3f}[sfx_in];"
                    "[sfx_in][v_sc1]sidechaincompress=threshold=0.040:ratio=2.4:attack=15:release=260:makeup=1[sfx_d];"
                    "[v_m][sfx_d]amix=inputs=2:normalize=0:dropout_transition=0,alimiter=limit=0.95:level=0:latency=1,"
                    f"atrim=duration={total_dur:.3f}[out]"
                )
                subprocess.run(
                    ["ffmpeg", "-y", "-loglevel", "error", "-i", str(out_master), "-i", str(sfx_wav),
                     "-filter_complex", mix_flt, "-map", "[out]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(pre_mix)],
                    check=True,
                )
                _two_pass_loudnorm_wav(pre_mix, out_mix, target_lufs=-14.0, target_tp=-1.5, target_lra=10.0)
            elif bgm_wav and bgm_wav.exists():
                mix_flt = (
                    "[0:a]asplit=2[v_m][v_sc];"
                    f"[1:a]{bgm_chain}[bgm_in];"
                    f"[bgm_in][v_sc]{sc_bgm}[bgm_d];"
                    "[v_m][bgm_d]amix=inputs=2:normalize=0:dropout_transition=0,alimiter=limit=0.95:level=0:latency=1,"
                    f"atrim=duration={total_dur:.3f}[out]"
                )
                subprocess.run(
                    ["ffmpeg", "-y", "-loglevel", "error", "-i", str(out_master), "-stream_loop", "-1", "-i", str(bgm_wav),
                     "-filter_complex", mix_flt, "-map", "[out]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(pre_mix)],
                    check=True,
                )
                _two_pass_loudnorm_wav(pre_mix, out_mix, target_lufs=-14.0, target_tp=-1.5, target_lra=10.0)
            else:
                shutil.copy2(out_master, out_mix)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return mix_prof


def build_v9_audio(
    script_path: Path,
    channel_code: str,
    out_dir: Path,
    fmt: str = "short",
    engine: str = "auto",
    ref_audio: Path | None = None,
    sfx_wav: Path | None = None,
    bgm_wav: Path | None = None,
    fps: int = 24,
    reuse_lines: bool = False,
    mode: str = "paragraph",
    gender: str = "auto",
) -> dict:
    cfg = load_v9_config()
    ch_code = channel_code.upper()
    ch = cfg["channels"][ch_code]
    vp = dict(ch["voice_profile"])
    defaults = cfg["audio_defaults"]

    # Owner 2-Voice Lock (2026-12-20): allow per-episode --gender male|female override (Puck / Aoede)
    unified = (cfg.get("unified_voices_v12_2") or {}).get("voices") or {}
    eff_gender = gender if gender in ("male", "female") else vp.get("default_gender", "male")
    if eff_gender in unified:
        uv = unified[eff_gender]
        vp["gemini_voice"] = uv["gemini_voice"]
        vp["vieneu_preset"] = uv["vieneu_preset"]
        vp["active_gender"] = eff_gender
    else:
        vp["active_gender"] = eff_gender

    script = json.loads(script_path.read_text(encoding="utf-8"))
    lines = script["lines"]

    out_dir.mkdir(parents=True, exist_ok=True)
    lines_dir = out_dir / "lines"
    lines_dir.mkdir(parents=True, exist_ok=True)

    # Resolve engine (Owner-approved V10.2/V10.4 Lock: Gemini 3.1 Flash TTS primary for BOTH Shorts & Long; VieNeu T=0.52 1.00x fallback only)
    if engine == "auto":
        eff_engine = str(vp.get("primary_engine", "gemini"))
    else:
        eff_engine = engine
    ref_path = ref_audio or (SYS_DIR.parent / vp["vieneu_ref_audio"])
    if eff_engine == "vieneu_clone" and not ref_path.exists():
        print(f"  [INFO] Reference audio {ref_path} not found -> using expressive VieNeu INT8 preset '{vp['vieneu_preset']}'")
        eff_engine = "vieneu"

    api_keys = load_gemini_keys()
    if eff_engine == "gemini" and not api_keys:
        print("  [WARN] No Gemini API key found -> switching to local VieNeu-TTS v3 Turbo (T=0.52, 1.00x)")
        eff_engine = "vieneu"

    # Use line mode automatically if import_wav or multi-voice override is present
    eff_mode = "line" if eff_engine == "import_wav" else mode
    exhausted_pairs: set[tuple[int, str]] = set()
    locked_gemini_model: str | None = None
    timeline = []
    line_wavs = []
    cursor = float(script.get("lead_in_s", 0.16 if fmt == "short" else 0.25))
    models_used: set[str] = set()
    raw_model_tags: set[str] = set()
    base_gap = float(defaults.get("short_inter_line_gap_s", 0.22) if fmt == "short" else defaults.get("long_inter_line_gap_s", 0.30))
    emphasis_gap = float(defaults.get("emphasis_pause_s", 0.38))
    twist_gap = float(defaults.get("twist_pause_s", 0.44))
    EMPHASIS_BEATS = {"HOOK", "REHOOK", "DATA_BOMB", "TWIST", "PAYOFF", "ANALOGY_TURN"}

    if eff_mode == "paragraph":
        # Group consecutive beats into 3-4 cohesive storytelling paragraphs (zero tone jumps + 70% API savings!)
        groups: list[list[tuple[int, dict]]] = []
        if any("paragraph" in ln for ln in lines):
            cur_pid = None
            for idx, ln in enumerate(lines, 1):
                pid = ln.get("paragraph", 1)
                if not groups or pid != cur_pid:
                    groups.append([(idx, ln)])
                    cur_pid = pid
                else:
                    groups[-1].append((idx, ln))
        else:
            chunk_sz = 3 if len(lines) <= 12 else 4
            for i in range(0, len(lines), chunk_sz):
                groups.append([(i + j + 1, ln) for j, ln in enumerate(lines[i : i + chunk_sz])])

        # Pre-batch VieNeu if local engine chosen
        if eff_engine in ("vieneu", "vieneu_clone"):
            vjobs = []
            for p_idx, grp in enumerate(groups, 1):
                raw_wav = lines_dir / f"raw_para_{p_idx:02d}.wav"
                if reuse_lines and raw_wav.exists() and raw_wav.stat().st_size > 512:
                    continue
                para_spoken = " ".join(normalize_tts_vi((ln.get("text_tts") or ln["text_display"]).strip()) for _, ln in grp)
                temp = float(vp.get("vieneu_temp", 0.52))
                vjobs.append({
                    "label": f"P{p_idx:02d}/{len(groups):02d} [{ch_code}]",
                    "voice": vp["vieneu_preset"],
                    "ref_audio": str(ref_path) if eff_engine == "vieneu_clone" else None,
                    "text": para_spoken,
                    "temperature": temp,
                    "out_wav": str(raw_wav),
                })
            if vjobs:
                synthesize_vieneu_v9_batch(vjobs, default_temp=vp.get("vieneu_temp", 0.52), silence_p=0.05)

        for p_idx, grp in enumerate(groups, 1):
            raw_wav = lines_dir / f"raw_para_{p_idx:02d}.wav"
            raw_meta = lines_dir / f"raw_para_{p_idx:02d}.wav.meta.json"
            clean_wav = lines_dir / f"clean_para_{p_idx:02d}.wav"
            para_spoken = " ".join(normalize_tts_vi((ln.get("text_tts") or ln["text_display"]).strip()) for _, ln in grp)
            first_bt = str(grp[0][1].get("beat_type", "NORMAL")).upper()

            if eff_engine == "gemini":
                if not (reuse_lines and raw_wav.exists() and raw_wav.stat().st_size > 512):
                    acting = grp[0][1].get("acting_direction") or vp["gemini_acting_vi"]
                    used_m = synthesize_gemini_line(
                        api_keys=api_keys,
                        voice_name=grp[0][1].get("gemini_voice") or vp["gemini_voice"],
                        acting_prompt=acting,
                        spoken_text=para_spoken,
                        out_wav=raw_wav,
                        fmt=fmt,
                        exhausted_pairs=exhausted_pairs,
                        locked_model=locked_gemini_model,
                    )
                    base_mdl = used_m.split("#")[0]
                    if locked_gemini_model is None:
                        locked_gemini_model = base_mdl
                    models_used.add(base_mdl)
                    raw_model_tags.add(used_m)
                    raw_meta.write_text(json.dumps({"model": base_mdl, "raw_tag": used_m}), encoding="utf-8")
                    time.sleep(0.9)
                else:
                    if raw_meta.exists():
                        cm = json.loads(raw_meta.read_text(encoding="utf-8"))
                        cm_mdl = cm.get("model", "")
                        if cm_mdl:
                            if locked_gemini_model is None:
                                locked_gemini_model = cm_mdl
                            models_used.add(cm_mdl)
                        raw_model_tags.add(cm.get("raw_tag", "CACHED_GEMINI"))
                    else:
                        models_used.add(locked_gemini_model or GEMINI_TTS_MODEL_CHAIN[0])
                        raw_model_tags.add("CACHED_GEMINI")
            else:
                models_used.add(f"VIENEU_V12_{eff_engine.upper()}")
                raw_model_tags.add(f"VIENEU_V12_{eff_engine.upper()}")

            if first_bt == "TWIST" and p_idx > 1:
                cursor += max(0.18, twist_gap - emphasis_gap)

            para_dur, tempo = trim_youtube_pacing(
                raw_wav, clean_wav, gender=vp.get("gender", "male"), spoken_text=para_spoken, fmt=fmt
            )
            p_start = round(cursor, 3)
            line_wavs.append((p_start, clean_wav))
            aligned = align_lines_inside_paragraph(clean_wav, [ln for _, ln in grp], fps=fps)
            for (idx, ln), (s0, s1, amp_24) in zip(grp, aligned):
                spoken = ln.get("text_tts") or ln["text_display"]
                bt = str(ln.get("beat_type", "NORMAL")).upper()
                t0 = round(p_start + s0, 3)
                t1 = round(p_start + s1, 3)
                ldur = max(0.2, round(t1 - t0, 3))
                timeline.append({
                    "index": idx,
                    "paragraph": p_idx,
                    "scene_id": ln.get("scene_id", f"B{idx:02d}"),
                    "beat_type": bt,
                    "text_display": ln["text_display"],
                    "text_tts": spoken,
                    "start": t0,
                    "end": t1,
                    "duration": ldur,
                    "applied_tempo": tempo,
                    "wps": round(len(spoken.split()) / ldur, 2),
                    "amp_24fps": amp_24,
                })
            # Cognitive breathing pause between paragraphs!
            last_pause = float(grp[-1][1].get("pause_after_s", emphasis_gap))
            cursor = p_start + para_dur + last_pause
    else:
        # Legacy / fine-grained per-line mode (still upgraded with V10 cognitive pacing & breathing!)
        if eff_engine in ("vieneu", "vieneu_clone"):
            vjobs = []
            for idx, ln in enumerate(lines, 1):
                raw_wav = lines_dir / f"raw_{idx:03d}.wav"
                if reuse_lines and raw_wav.exists() and raw_wav.stat().st_size > 512:
                    continue
                spoken = normalize_tts_vi(ln.get("text_tts") or ln["text_display"])
                temp = float(ln.get("temperature", vp.get("vieneu_temp", 0.52)))
                if ln.get("strict_pronunciation"):
                    temp = min(temp, 0.52)
                vjobs.append({
                    "label": f"{idx:02d}/{len(lines):02d} [{ch_code}]",
                    "voice": ln.get("vieneu_voice") or vp["vieneu_preset"],
                    "ref_audio": str(ref_path) if eff_engine == "vieneu_clone" else None,
                    "text": spoken,
                    "temperature": temp,
                    "out_wav": str(raw_wav),
                })
            if vjobs:
                synthesize_vieneu_v9_batch(vjobs, default_temp=vp.get("vieneu_temp", 0.52), silence_p=0.05)

        for idx, ln in enumerate(lines, 1):
            raw_wav = lines_dir / f"raw_{idx:03d}.wav"
            raw_meta = lines_dir / f"raw_{idx:03d}.wav.meta.json"
            clean_wav = lines_dir / f"clean_{idx:03d}.wav"
            spoken = normalize_tts_vi(ln.get("text_tts") or ln["text_display"])
            beat_type = str(ln.get("beat_type", "NORMAL")).upper()

            if eff_engine == "import_wav":
                src = Path(ln["import_wav"])
                shutil.copy2(src, raw_wav)
                models_used.add("IMPORT_EXTERNAL_WAV")
                raw_model_tags.add("IMPORT_EXTERNAL_WAV")
            elif eff_engine == "gemini":
                if not (reuse_lines and raw_wav.exists() and raw_wav.stat().st_size > 512):
                    acting = ln.get("acting_direction") or vp["gemini_acting_vi"]
                    used_m = synthesize_gemini_line(
                        api_keys=api_keys,
                        voice_name=ln.get("gemini_voice") or vp["gemini_voice"],
                        acting_prompt=acting,
                        spoken_text=spoken,
                        out_wav=raw_wav,
                        fmt=fmt,
                        exhausted_pairs=exhausted_pairs,
                        locked_model=locked_gemini_model,
                    )
                    base_mdl = used_m.split("#")[0]
                    if locked_gemini_model is None:
                        locked_gemini_model = base_mdl
                    models_used.add(base_mdl)
                    raw_model_tags.add(used_m)
                    raw_meta.write_text(json.dumps({"model": base_mdl, "raw_tag": used_m}), encoding="utf-8")
                    time.sleep(0.9)
                else:
                    if raw_meta.exists():
                        cm = json.loads(raw_meta.read_text(encoding="utf-8"))
                        cm_mdl = cm.get("model", "")
                        if cm_mdl:
                            if locked_gemini_model is None:
                                locked_gemini_model = cm_mdl
                            models_used.add(cm_mdl)
                        raw_model_tags.add(cm.get("raw_tag", "CACHED_GEMINI"))
                    else:
                        models_used.add(locked_gemini_model or GEMINI_TTS_MODEL_CHAIN[0])
                        raw_model_tags.add("CACHED_GEMINI")
            else:
                models_used.add(f"VIENEU_V12_{eff_engine.upper()}")
                raw_model_tags.add(f"VIENEU_V12_{eff_engine.upper()}")

            if beat_type == "TWIST" and idx > 1:
                cursor += max(0.18, twist_gap - base_gap)

            dur, tempo = trim_youtube_pacing(
                raw_wav, clean_wav, gender=vp.get("gender", "male"), spoken_text=spoken, fmt=fmt
            )
            amp_24 = extract_amplitude_24fps(clean_wav, fps=fps)
            t0 = round(cursor, 3)
            t1 = round(cursor + dur, 3)
            timeline.append({
                "index": idx,
                "scene_id": ln.get("scene_id", f"B{idx:02d}"),
                "beat_type": beat_type,
                "text_display": ln["text_display"],
                "text_tts": spoken,
                "start": t0,
                "end": t1,
                "duration": round(dur, 3),
                "applied_tempo": tempo,
                "wps": round(len(spoken.split()) / max(0.2, dur), 2),
                "amp_24fps": amp_24,
            })
            line_wavs.append((t0, clean_wav))
            default_p = emphasis_gap if beat_type in EMPHASIS_BEATS else base_gap
            pause_after = float(ln.get("pause_after_s", default_p))
            cursor = t1 + pause_after

    total_dur = round(cursor + float(script.get("tail_out_s", 0.50)), 3)
    master_wav = out_dir / "dialogue_master_vi.wav"
    final_mix = out_dir / "final_audio_mix_vi.wav"

    # Compute Jenny Huỳnh CapCut BGM drop-out windows (0.40s silence before/on TWIST/PUNCHLINE/DEADPAN beats)
    bgm_cuts: list[tuple[float, float]] = []
    if defaults.get("bgm_cut_on_twist", True):
        for ln_orig, item in zip(lines, timeline):
            bt = str(item.get("beat_type", "NORMAL")).upper()
            if ln_orig.get("bgm_cut") or bt in {"TWIST", "PUNCHLINE", "DEADPAN", "SHOCK"}:
                cut_start = max(0.0, item["start"] - 0.32)
                cut_end = min(total_dur, item["start"] + min(0.55, item["duration"] * 0.45))
                bgm_cuts.append((round(cut_start, 3), round(cut_end, 3)))

    mix_prof = assemble_and_master(
        line_wavs, total_dur, master_wav,
        sfx_wav=sfx_wav, bgm_wav=bgm_wav, out_mix=final_mix, bgm_cuts=bgm_cuts,
        channel_code=ch_code,
    )

    # Export lightweight MP3 for mandatory 0:00->end Full-Audio Comprehension Audit via read_file
    preview_mp3 = out_dir / "full_audio_audit_vi.mp3"
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(final_mix), "-b:a", "192k", str(preview_mp3)],
        check=True,
    )

    # Automatic V10.4 segment consistency & pacing pre-audit
    seg_rms = [measure_rms_db(wp) for _, wp in line_wavs]
    med_rms = sorted(seg_rms)[len(seg_rms) // 2] if seg_rms else -20.0
    max_wps_cap = 5.10 if fmt == "short" else 4.95
    min_wps_cap = 3.65 if fmt == "short" else 3.70
    audit_flags: list[str] = []
    for seg_i, rms_val in enumerate(seg_rms, 1):
        if abs(rms_val - med_rms) > 4.5:
            audit_flags.append(f"VOLUME_JUMP: Segment {seg_i:02d} RMS={rms_val:.1f} dBFS (median {med_rms:.1f} dBFS) — check for sudden shouting/mumbling")
    for item in timeline:
        if item["wps"] > max_wps_cap:
            audit_flags.append(f"SPEED_TOO_FAST: Line {item['index']:02d} ({item['scene_id']}) = {item['wps']} w/s (> {max_wps_cap}) — '{item['text_display'][:50]}'")
        elif item["wps"] < min_wps_cap:
            audit_flags.append(f"SPEED_TOO_SLOW: Line {item['index']:02d} ({item['scene_id']}) = {item['wps']} w/s (< {min_wps_cap}) — '{item['text_display'][:50]}'")

    # Exact audio-aligned display SRT (V10.1 Lock: Shorts = STRICTLY 1 LINE <= 34 chars; Long = Soft CC <= 42 chars, max 2 lines)
    srt_path = out_dir / "phu_de_vi.srt"
    max_chars = 34 if fmt == "short" else 42
    max_lines_srt = 1 if fmt == "short" else 2
    srt_blocks, sub_cues = [], []
    cue_idx = 1
    for item in timeline:
        chunks = wrap_vi_srt_chunks(item["text_display"], max_line_chars=max_chars, max_lines=max_lines_srt)
        weights = [max(1, len(c.replace("\n", " "))) for c in chunks]
        total_w = sum(weights) or 1
        t_cur = item["start"]
        span = max(0.2, item["end"] - item["start"])
        for ci, (ch_txt, w) in enumerate(zip(chunks, weights)):
            t_next = item["end"] if ci == len(chunks) - 1 else round(t_cur + span * (w / total_w), 3)
            srt_blocks.append(f"{cue_idx}\n{fmt_srt_ts(t_cur)} --> {fmt_srt_ts(t_next)}\n{ch_txt}")
            sub_cues.append({
                "index": cue_idx,
                "scene_id": item["scene_id"],
                "beat_type": item["beat_type"],
                "start": round(t_cur, 3),
                "end": round(t_next, 3),
                "text": ch_txt,
            })
            cue_idx += 1
            t_cur = t_next
    srt_path.write_text("\n\n".join(srt_blocks) + "\n", encoding="utf-8")

    # V12.0 Auto Word-Level Forced Alignment (faster-whisper int8 CPU -> word_timestamps.json 0.01s)
    word_ts_path = out_dir / "word_timestamps.json"
    word_align_status = "SKIPPED"
    if WORD_ALIGNER_SCRIPT.exists() and WHISPER_VENV_PY.exists():
        try:
            subprocess.run(
                [
                    str(WHISPER_VENV_PY), str(WORD_ALIGNER_SCRIPT),
                    "--audio", str(master_wav),
                    "--srt", str(srt_path),
                    "--out", str(word_ts_path),
                    "--sync-srt-out", str(srt_path),
                    "--channel", ch_code,
                ],
                check=True,
            )
            word_align_status = "OK"
            # Sync word-aligned 0.01s timestamps back into sub_cues so audio_timing_v9.json matches phu_de_vi.srt!
            if word_ts_path.exists():
                wt_data = json.loads(word_ts_path.read_text(encoding="utf-8"))
                by_idx = {c["index"]: c for c in wt_data.get("cues", [])}
                for sc in sub_cues:
                    al = by_idx.get(sc["index"])
                    if al:
                        sc["start"] = al["start"]
                        sc["end"] = al["end"]
        except Exception as exc:
            word_align_status = f"WARN: {exc}"
            print(f"  [V12 WORD ALIGN WARN] {exc}", flush=True)

    total_words = sum(len(x["text_display"].split()) for x in timeline)
    dialogue_lufs, dialogue_tp = measure_lufs(master_wav)
    lufs, tp = measure_lufs(final_mix)
    sorted_models = sorted(models_used)
    meta = {
        "version": "12.1",
        "tts_mode": eff_mode,
        "channel": ch_code,
        "format": fmt,
        "engine_used": eff_engine,
        "tts_model": sorted_models[0] if len(sorted_models) == 1 else "",
        "models_used": sorted_models,
        "raw_model_tags": sorted(raw_model_tags),
        "mix_profile_v12": {
            "bgm_db": mix_prof.get("bgm_db"),
            "sc_ratio": mix_prof.get("sc_ratio"),
            "sc_release_ms": mix_prof.get("sc_release_ms"),
        },
        "word_timestamps_json": str(word_ts_path) if word_ts_path.exists() else "",
        "word_align_status": word_align_status,
        "total_duration_s": total_dur,
        "total_words": total_words,
        "overall_wps": round(total_words / max(0.5, total_dur), 2),
        "master_lufs": lufs,
        "master_peak_dbfs": tp,
        "dialogue_master_lufs": dialogue_lufs,
        "dialogue_master_peak_dbfs": dialogue_tp,
        "bgm_cuts": bgm_cuts,
        "segment_rms_dbfs": seg_rms,
        "auto_audit_flags": audit_flags,
        "full_audio_audit_mp3": str(preview_mp3),
        "preview_mp3": str(preview_mp3),
        "lines": timeline,
        "subtitle_cues": sub_cues,
    }
    (out_dir / "audio_timing_v9.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Mandatory Full-Audio 5-Point Comprehension Audit sheet (PART H Honesty: defaults to CHUA_NGHE until read_file ear audit!)
    flags_md = "\n".join(f"- [WARN] {f}" for f in audit_flags) if audit_flags else "- 0 cảnh báo tự động (RMS đồng đều, nhịp nói nằm trong chuẩn V10.4)."
    audit_md = f"""# KIỂM ĐỊNH TOÀN BỘ ÂM THANH V10.4 (FULL-AUDIO COMPREHENSION & FLOW AUDIT)
- **Kênh / Định dạng:** `{ch_code}` · `{fmt.upper()}` · **Mode:** `{eff_mode}` · **Engine:** `{eff_engine}`
- **File nghe kiểm toàn bộ (0:00 → {total_dur:.2f}s):** `{preview_mp3.name}`
- **Thông số kỹ thuật đo thực:** Thời lượng `{total_dur:.2f}s` · Tổng từ `{total_words}` · Nhịp TB `{meta['overall_wps']} từ/giây` · Loudness `{lufs} LUFS` / Peak `{tp} dBFS` · BGM Drop-Outs `{len(bgm_cuts)}`
- **Trạng thái kiểm tai thật (PART H):** `CHUA_NGHE` *(AI BẮT BUỘC mở nghe hết `{preview_mp3.name}` qua `read_file` rồi cập nhật `DA_NGHE_PASS` hoặc thu lại câu lỗi!)*

## Cảnh báo kỹ thuật tự động
{flags_md}

## 5 Tiêu chí BẮT BUỘC sau khi nghe toàn bộ 0:00 → {total_dur:.2f}s
1. [ ] **Nghe 1 lần hiểu liền:** Không thuật ngữ khó hiểu chưa ví von, không giải thích dài dòng vòng vo.
2. [ ] **Có đầu có đuôi:** Mở hook hút → bối cảnh dễ hình dung → giải thích mạch lạc từng bước → cú lật & chốt ý trọn vẹn.
3. [ ] **Nhấn nhá & Cảm xúc thật:** Có điểm nhấn giọng tự nhiên ở từ khóa/cú lật/câu đùa, không đều đều vô hồn, không nhảy tông/hét to bất thường giữa các đoạn.
4. [ ] **Rõ từng từ & Nhịp kể tự nhiên V10.2 (0 ép chậm `atempo < 0.95`):** 0 từ nuốt âm/đọc sai (`4.10–4.75 từ/s` Short · `4.00–4.65 từ/s` Long).
5. [ ] **Phối âm CapCut sống động:** SFX & BGM drop-out ăn khớp nhịp kể, không lấn bất kỳ chữ nào của lời thoại.
"""
    (out_dir / "audio_audit_v95.md").write_text(audit_md, encoding="utf-8")
    if audit_flags:
        print("  [V9.5 AUTO-AUDIT FLAGS]")
        for fl in audit_flags:
            print(f"    ! {fl}")
    return meta


def run_ab_test(channel_code: str, out_dir: Path, ref_audio: Path | None = None) -> None:
    """Generate real side-by-side V9.0 A/B voice samples on a punchy 18–22s YouTube hook."""
    ch = channel_code.upper()
    hooks = {
        "TC": [
            {"scene_id": "H1", "beat_type": "HOOK", "text_display": "Tại sao một tỷ phú sở hữu tài sản hàng tỷ đô… nhưng lại đóng thuế thu nhập gần như bằng không, hoàn toàn hợp pháp?", "text_tts": "Tại sao một tỷ phú sở hữu tài sản hàng tỷ đô, nhưng lại đóng thuế thu nhập gần như bằng không, hoàn toàn hợp pháp?"},
            {"scene_id": "H2", "beat_type": "STAKES", "text_display": "Trong khi bạn vừa nhận lương cuối tháng là thuế đã trừ thẳng tay.", "text_tts": "Trong khi bạn vừa nhận lương cuối tháng là thuế đã trừ thẳng tay."},
            {"scene_id": "H3", "beat_type": "TWIST", "text_display": "Bí mật không nằm ở thiên đường thuế. Nó nằm ở ba từ ngân hàng cực kỳ yêu thích: Mua, Vay, và Chết!", "text_tts": "Bí mật không nằm ở thiên đường thuế. Nó nằm ở ba từ ngân hàng cực kỳ yêu thích: Mua, Vay, và Chết!"},
        ],
        "LS": [
            {"scene_id": "H1", "beat_type": "HOOK", "text_display": "Vào năm 536 sau Công Nguyên: mặt trời đột ngột biến mất suốt 18 tháng trời.", "text_tts": "Vào năm năm trăm ba mươi sáu sau Công Nguyên: mặt trời đột ngột biến mất suốt mười tám tháng trời."},
            {"scene_id": "H2", "beat_type": "STAKES", "text_display": "Giữa mùa hè nóng nhất, tuyết rơi dày ở Trung Quốc, mùa màng chết sạch từ Á sang Âu.", "text_tts": "Giữa mùa hè nóng nhất, tuyết rơi dày ở Trung Quốc, mùa màng chết sạch từ Á sang Âu."},
            {"scene_id": "H3", "beat_type": "TWIST", "text_display": "Suốt 1.500 năm không ai biết thủ phạm là ai — cho tới khi các nhà khoa học khoan vào lõi băng Thụy Sĩ!", "text_tts": "Suốt một nghìn năm trăm năm không ai biết thủ phạm là ai, cho tới khi các nhà khoa học khoan vào lõi băng Thụy Sĩ!"},
        ],
    }
    sample_lines = hooks.get(ch, hooks["TC"])
    out_dir.mkdir(parents=True, exist_ok=True)
    script_p = out_dir / f"ab_script_{ch}.json"
    script_p.write_text(json.dumps({"channel": ch, "lines": sample_lines}, ensure_ascii=False, indent=2), encoding="utf-8")

    engines_to_test = ["gemini", "vieneu"]
    if ref_audio and ref_audio.exists():
        engines_to_test.append("vieneu_clone")

    report = []
    for eng in engines_to_test:
        sub = out_dir / f"{ch}_{eng}"
        print(f"\n=== V9 AUDIO A/B TEST: channel={ch} engine={eng} ===")
        try:
            meta = build_v9_audio(script_p, ch, sub, fmt="short", engine=eng, ref_audio=ref_audio)
            report.append({
                "engine": eng,
                "status": "OK",
                "duration_s": meta["total_duration_s"],
                "wps": meta["overall_wps"],
                "lufs": meta["master_lufs"],
                "preview_mp3": meta["preview_mp3"],
                "models_used": meta["models_used"],
            })
            print(f"  -> OK: dur={meta['total_duration_s']}s | pace={meta['overall_wps']} w/s | LUFS={meta['master_lufs']} | {meta['preview_mp3']}")
        except Exception as exc:
            report.append({"engine": eng, "status": f"ERROR: {exc}"})
            print(f"  -> FAILED: {exc}")

    (out_dir / f"ab_report_{ch}.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\n[A/B TEST DONE] Report saved to {out_dir / f'ab_report_{ch}.json'}")


def main():
    ap = argparse.ArgumentParser(description="V9.5 Human Storyteller × Jenny Huỳnh Pacing Voice Studio")
    ap.add_argument("--channel", required=True, help="Channel code (KH, LS, SH, LK, TC, TT, SA, TN, QL, MB)")
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--script", type=Path, default=None, help="JSON script with lines[]")
    ap.add_argument("--format", choices=["short", "long"], default="short")
    ap.add_argument("--engine", choices=["auto", "gemini", "vieneu", "vieneu_clone", "import_wav"], default="auto")
    ap.add_argument("--ref-audio", type=Path, default=None, help="Optional 5-8s WAV for Zero-Shot Voice Cloning")
    ap.add_argument("--sfx", type=Path, default=None)
    ap.add_argument("--bgm", type=Path, default=None)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--mode", choices=["paragraph", "line"], default="paragraph", help="V9.5 default: cohesive story-paragraph narration (zero tone jumps)")
    ap.add_argument("--gender", choices=["auto", "male", "female"], default="auto", help="Owner 2-Voice Lock (2026-12-20): male=Puck, female=Aoede, auto=channel default")
    ap.add_argument("--reuse-lines", action="store_true")
    ap.add_argument("--ab-test", action="store_true", help="Run real A/B voice test on a dramatic V9.5 hook")
    args = ap.parse_args()

    if args.ab_test:
        run_ab_test(args.channel, args.out_dir, ref_audio=args.ref_audio)
        return
    if not args.script:
        ap.error("--script is required unless --ab-test is set")
    meta = build_v9_audio(
        args.script, args.channel, args.out_dir,
        fmt=args.format, engine=args.engine, ref_audio=args.ref_audio,
        sfx_wav=args.sfx, bgm_wav=args.bgm, fps=args.fps, reuse_lines=args.reuse_lines, mode=args.mode,
        gender=args.gender,
    )
    print(f"[V9.5 AUDIO OK] ch={meta['channel']} eng={meta['engine_used']} mode={meta['tts_mode']} dur={meta['total_duration_s']}s pace={meta['overall_wps']}w/s LUFS={meta['master_lufs']} flags={len(meta['auto_audit_flags'])}")


if __name__ == "__main__":
    main()
