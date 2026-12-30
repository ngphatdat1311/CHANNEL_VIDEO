#!/usr/bin/env python3
"""
capcut_sfx_studio.py — V9.5 Jenny Huỳnh × CapCut Pro SFX & Foley Timeline Studio (0-VND · 48 kHz Stereo)
========================================================================================================
Generates crisp, organic, viral YouTube / CapCut-grade sound effects (NOT harsh 8-bit beeps!) and mixes
them frame-accurately onto a 48 kHz stereo timeline ready for `voiceover_studio_v9.py --sfx`.

Presets (18 CapCut / Jenny Huỳnh signature accents):
  - pop          : Crisp bubble/sticker pop (pop-up cutout, note, visual gag)
  - pop_double   : Snappy double pop-pop (2 items appearing back-to-back)
  - whoosh_fast  : Fast whip-pan / crash-zoom air whoosh (0.22s)
  - whoosh_deep  : Cinematic transition swoop (0.42s)
  - punch_zoom   : Tight punch-in zoom sub-thump + air snap (0.16s)
  - vine_boom    : Controlled dramatic bass drop for twists & shock facts (0.72s)
  - record_stop  : Comedic vinyl/tape slowdown stop for deadpan "khoan đã?!" beats (0.38s)
  - shutter      : Crisp DSLR camera shutter click (freeze-frame / evidence photo)
  - ding         : Bright warm realization / "Aha!" chime
  - wrong_buzz   : Subtle playful myth-busting "sai bét" double low blip
  - tick_clock   : Sharp tension clock tick (use repeatedly for countdowns)
  - paper_rip    : Tactile paper tear / cutout slide Foley
  - marker_draw  : Quick red-pen / highlighter circle scribble Foley
  - riser_short  : 0.85s filtered-noise + harmonic tension riser before a twist
  - typing       : Crisp 5-keystroke keyboard / search-bar tap burst
  - cash_ping    : Metallic coin/register ping (TC/money beats)
  - glitch_snap  : Micro digital snap/stutter (TT/KH/LK beats)
  - sparkle_end  : Warm shimmer chord accent for clean payoff/outro

Usage:
  # 1. Build a timeline SFX track from a JSON plan:
  python3 02_HE_THONG/tools/capcut_sfx_studio.py --plan sfx_plan_v95.json --out sfx_capcut_vi.wav

  # 2. Export a 10-second showcase demo of all core presets to ear-audit:
  python3 02_HE_THONG/tools/capcut_sfx_studio.py --demo /tmp/capcut_sfx_demo.wav
"""
import argparse
from array import array
import json
import math
import random
import struct
import subprocess
import wave
from pathlib import Path

SR = 48000
AUDIO_LIB_DIR = Path(__file__).resolve().parents[1] / "audio_library"
FOLEY_MANIFEST = AUDIO_LIB_DIR / "manifest.json"


def _clamp(v: float) -> float:
    return max(-1.0, min(1.0, v))


def _one_pole_lp(samples: list[float], cutoff_hz: float) -> list[float]:
    rc = 1.0 / (2.0 * math.pi * max(20.0, cutoff_hz))
    dt = 1.0 / SR
    alpha = dt / (rc + dt)
    out = [0.0] * len(samples)
    y = 0.0
    for i, x in enumerate(samples):
        y += alpha * (x - y)
        out[i] = y
    return out


def _one_pole_hp(samples: list[float], cutoff_hz: float) -> list[float]:
    rc = 1.0 / (2.0 * math.pi * max(20.0, cutoff_hz))
    dt = 1.0 / SR
    alpha = rc / (rc + dt)
    out = [0.0] * len(samples)
    y = 0.0
    prev_x = 0.0
    for i, x in enumerate(samples):
        y = alpha * (y + x - prev_x)
        prev_x = x
        out[i] = y
    return out


def _normalize(samples: list[float], target_peak: float = 0.85) -> list[float]:
    pk = max((abs(s) for s in samples), default=0.0)
    if pk < 1e-6:
        return samples
    g = target_peak / pk
    return [s * g for s in samples]


def _synth_pop(seed: int = 1, pitch_mul: float = 1.0) -> list[float]:
    """Crisp CapCut bubble/sticker pop: rapid upward pitch chirp + soft air click."""
    n = int(SR * 0.11)
    rng = random.Random(seed)
    out = []
    phase = 0.0
    for i in range(n):
        t = i / SR
        env = math.sin(min(1.0, t / 0.008) * math.pi * 0.5) * math.exp(-t * 38.0)
        freq = (240.0 + 920.0 * (1.0 - math.exp(-t * 48.0))) * pitch_mul
        phase += 2.0 * math.pi * freq / SR
        body = math.sin(phase) + 0.25 * math.sin(phase * 2.0)
        click = (rng.uniform(-1.0, 1.0) * math.exp(-t * 220.0)) * 0.22
        out.append((body * 0.85 + click) * env)
    return _normalize(_one_pole_lp(out, 6500.0), 0.88)


def _synth_pop_double() -> list[float]:
    p1 = _synth_pop(seed=11, pitch_mul=0.95)
    p2 = _synth_pop(seed=12, pitch_mul=1.22)
    gap = int(SR * 0.085)
    n = max(len(p1), gap + len(p2))
    out = [0.0] * n
    for i, v in enumerate(p1):
        out[i] += v
    for i, v in enumerate(p2):
        out[gap + i] += v * 0.95
    return _normalize(out, 0.88)


def _synth_whoosh(dur_s: float = 0.24, bright: bool = True, seed: int = 2) -> list[float]:
    """Organic wind/whip-pan whoosh using swept bandpass filtered noise + subtle tonal air."""
    n = int(SR * dur_s)
    rng = random.Random(seed)
    raw_noise = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    # Soft pre-smoothing
    base_lp = _one_pole_lp(raw_noise, 5500.0 if bright else 2400.0)
    base_bp = _one_pole_hp(base_lp, 180.0 if bright else 95.0)
    out = [0.0] * n
    y = 0.0
    phase = 0.0
    peak_pos = 0.42 if bright else 0.48
    for i in range(n):
        u = i / max(1, n - 1)
        # Asymmetric bell envelope
        if u < peak_pos:
            env = math.sin((u / peak_pos) * math.pi * 0.5) ** 1.4
        else:
            env = math.cos(((u - peak_pos) / (1.0 - peak_pos)) * math.pi * 0.5) ** 1.8
        # Swept cutoff for real Doppler feel
        cf = (320.0 + 3800.0 * env) if bright else (140.0 + 1600.0 * env)
        rc = 1.0 / (2.0 * math.pi * cf)
        alpha = (1.0 / SR) / (rc + 1.0 / SR)
        y += alpha * (base_bp[i] - y)
        air_f = (160.0 + 220.0 * env) if bright else (75.0 + 110.0 * env)
        phase += 2.0 * math.pi * air_f / SR
        out[i] = (y * 1.4 + 0.14 * math.sin(phase)) * env
    return _normalize(out, 0.85)


def _synth_punch_zoom() -> list[float]:
    """Tight CapCut punch-in impact: controlled chest thump + snappy air transient."""
    n = int(SR * 0.18)
    rng = random.Random(3)
    out = []
    phase = 0.0
    for i in range(n):
        t = i / SR
        freq = 155.0 * math.exp(-t * 24.0) + 46.0
        phase += 2.0 * math.pi * freq / SR
        env = math.sin(min(1.0, t / 0.004) * math.pi * 0.5) * math.exp(-t * 22.0)
        snap = rng.uniform(-1.0, 1.0) * math.exp(-t * 95.0) * 0.35
        out.append((math.sin(phase) * 0.9 + snap) * env)
    return _normalize(_one_pole_lp(out, 3200.0), 0.90)


def _synth_vine_boom() -> list[float]:
    """Subtle, broadcast-clean dramatic bass impact (controlled sub, zero distortion)."""
    n = int(SR * 0.72)
    rng = random.Random(4)
    out = []
    phase = 0.0
    for i in range(n):
        t = i / SR
        freq = 118.0 * math.exp(-t * 14.0) + 44.0
        phase += 2.0 * math.pi * freq / SR
        env = math.sin(min(1.0, t / 0.005) * math.pi * 0.5) * math.exp(-t * 4.8)
        sub = math.tanh(math.sin(phase) * 1.55 + 0.32 * math.sin(phase * 2.0))
        hit = rng.uniform(-1.0, 1.0) * math.exp(-t * 65.0) * 0.40
        out.append((sub * 0.88 + hit) * env)
    return _normalize(_one_pole_hp(_one_pole_lp(out, 1800.0), 34.0), 0.90)


def _synth_record_stop() -> list[float]:
    """Comedic vinyl/tape brake stop for Jenny Huỳnh deadpan twists."""
    n = int(SR * 0.36)
    rng = random.Random(5)
    out = []
    phase1 = 0.0
    phase2 = 0.0
    for i in range(n):
        u = i / max(1, n - 1)
        speed = max(0.04, (1.0 - u) ** 1.9)
        f1 = 520.0 * speed
        f2 = 780.0 * speed
        phase1 += 2.0 * math.pi * f1 / SR
        phase2 += 2.0 * math.pi * f2 / SR
        env = math.sin(min(1.0, u / 0.04) * math.pi * 0.5) * (1.0 - u ** 2.6)
        scratch = (math.sin(phase1) * 0.6 + math.sin(phase2) * 0.35 + rng.uniform(-0.18, 0.18)) * env
        out.append(scratch)
    return _normalize(_one_pole_hp(_one_pole_lp(out, 3600.0), 120.0), 0.82)


def _synth_shutter() -> list[float]:
    """Realistic dual-blade DSLR camera shutter click (freeze-frame / evidence snap)."""
    n = int(SR * 0.14)
    rng = random.Random(6)
    raw = [0.0] * n
    # First mechanical curtain click (0.000s) + second curtain click (0.042s)
    for start_s, amp in [(0.0, 1.0), (0.042, 0.72)]:
        s0 = int(start_s * SR)
        for j in range(int(0.032 * SR)):
            if s0 + j >= n:
                break
            t = j / SR
            atk = min(1.0, t / 0.001)
            env = atk * math.exp(-t * 165.0)
            click = (rng.uniform(-1.0, 1.0) * 0.75 + math.sin(2.0 * math.pi * 2150.0 * t) * 0.25) * env * amp
            raw[s0 + j] += click
    return _normalize(_one_pole_hp(_one_pole_lp(raw, 7800.0), 420.0), 0.88)


def _synth_ding() -> list[float]:
    """Warm clean realization chime (harmonic bell, zero shrillness)."""
    n = int(SR * 0.55)
    out = []
    freqs = [(1046.5, 1.0, 6.5), (1567.98, 0.45, 9.0), (2093.0, 0.28, 12.0), (3135.96, 0.12, 16.0)]
    for i in range(n):
        t = i / SR
        atk = min(1.0, t / 0.005)
        v = sum(amp * math.sin(2.0 * math.pi * f * t) * math.exp(-t * dec) for f, amp, dec in freqs)
        out.append(v * atk)
    return _normalize(out, 0.82)


def _synth_wrong_buzz() -> list[float]:
    """Playful subtle 'sai bét!' double soft low tone (modern creator style, not harsh game-show horn)."""
    n = int(SR * 0.34)
    out = [0.0] * n
    for start_s, dur, f0 in [(0.0, 0.11, 220.0), (0.14, 0.17, 175.0)]:
        s0 = int(start_s * SR)
        m = int(dur * SR)
        for j in range(m):
            if s0 + j >= n:
                break
            t = j / SR
            env = math.sin(min(1.0, t / 0.008) * math.pi * 0.5) * math.exp(-t * 11.0)
            v = (math.sin(2.0 * math.pi * f0 * t) * 0.7 + math.sin(2.0 * math.pi * f0 * 1.5 * t) * 0.25) * env
            out[s0 + j] += v
    return _normalize(_one_pole_lp(out, 1600.0), 0.80)


def _synth_tick_clock() -> list[float]:
    """Sharp wooden/mechanical tension tick."""
    n = int(SR * 0.07)
    rng = random.Random(7)
    out = []
    for i in range(n):
        t = i / SR
        atk = min(1.0, t / 0.001)
        env = atk * math.exp(-t * 140.0)
        v = (math.sin(2.0 * math.pi * 1650.0 * t) * 0.65 + rng.uniform(-0.4, 0.4)) * env
        out.append(v)
    return _normalize(_one_pole_hp(out, 600.0), 0.85)


def _synth_paper_rip() -> list[float]:
    """Organic paper cutout slide / tear Foley."""
    n = int(SR * 0.24)
    rng = random.Random(8)
    raw = []
    for i in range(n):
        u = i / max(1, n - 1)
        env = math.sin(u * math.pi) ** 0.7 * (0.65 + 0.35 * math.sin(u * 42.0))
        raw.append(rng.uniform(-1.0, 1.0) * env)
    filt = _one_pole_hp(_one_pole_lp(raw, 6200.0), 950.0)
    return _normalize(filt, 0.78)


def _synth_marker_draw() -> list[float]:
    """Quick felt-tip highlighter / red-pen scribble Foley."""
    n = int(SR * 0.26)
    rng = random.Random(9)
    raw = []
    for i in range(n):
        u = i / max(1, n - 1)
        env = math.sin(u * math.pi) * (0.75 + 0.25 * math.sin(u * 26.0))
        raw.append(rng.uniform(-1.0, 1.0) * env)
    filt = _one_pole_hp(_one_pole_lp(raw, 3600.0), 1150.0)
    return _normalize(filt, 0.72)


def _synth_riser_short() -> list[float]:
    """0.85s smooth tension riser leading into a reveal or twist."""
    dur = 0.85
    n = int(SR * dur)
    rng = random.Random(10)
    noise = _one_pole_hp(_one_pole_lp([rng.uniform(-1.0, 1.0) for _ in range(n)], 5200.0), 220.0)
    out = [0.0] * n
    y = 0.0
    phase = 0.0
    for i in range(n):
        u = i / max(1, n - 1)
        env = (u ** 2.2) * (1.0 if u < 0.96 else max(0.0, (1.0 - u) / 0.04))
        cf = 280.0 + 4600.0 * (u ** 1.8)
        rc = 1.0 / (2.0 * math.pi * cf)
        alpha = (1.0 / SR) / (rc + 1.0 / SR)
        y += alpha * (noise[i] - y)
        tone_f = 180.0 + 420.0 * (u ** 1.6)
        phase += 2.0 * math.pi * tone_f / SR
        out[i] = (y * 1.1 + 0.22 * math.sin(phase)) * env
    return _normalize(out, 0.80)


def _synth_typing() -> list[float]:
    """Crisp 5-keystroke mechanical/laptop typing burst."""
    n = int(SR * 0.42)
    rng = random.Random(13)
    out = [0.0] * n
    offsets = [0.0, 0.075, 0.145, 0.23, 0.305]
    for k, st in enumerate(offsets):
        s0 = int(st * SR)
        f = 1900.0 + (k % 3) * 280.0
        for j in range(int(0.028 * SR)):
            if s0 + j >= n:
                break
            t = j / SR
            env = math.exp(-t * 175.0)
            out[s0 + j] += (rng.uniform(-0.8, 0.8) + 0.35 * math.sin(2.0 * math.pi * f * t)) * env
    return _normalize(_one_pole_hp(_one_pole_lp(out, 6800.0), 500.0), 0.82)


def _synth_cash_ping() -> list[float]:
    """Crisp metallic coin / register ping."""
    n = int(SR * 0.48)
    out = []
    parts = [(2637.0, 0.85, 8.0), (3951.0, 0.55, 11.0), (5274.0, 0.32, 15.0)]
    for i in range(n):
        t = i / SR
        atk = min(1.0, t / 0.003)
        v = sum(a * math.sin(2.0 * math.pi * f * t) * math.exp(-t * d) for f, a, d in parts)
        out.append(v * atk)
    return _normalize(out, 0.80)


def _synth_glitch_snap() -> list[float]:
    """Micro digital data-cut snap (0.12s)."""
    n = int(SR * 0.12)
    rng = random.Random(14)
    out = []
    for i in range(n):
        t = i / SR
        u = i / max(1, n - 1)
        gate = 1.0 if ((i // 420) % 2 == 0) else 0.2
        env = math.sin(u * math.pi)
        v = (math.sin(2.0 * math.pi * (880.0 + 620.0 * gate) * t) * 0.5 + rng.uniform(-0.5, 0.5)) * gate * env
        out.append(v)
    return _normalize(_one_pole_lp(out, 5400.0), 0.78)


def _synth_sparkle_end() -> list[float]:
    """Warm subtle major-9 shimmer accent for payoff/outro."""
    n = int(SR * 0.75)
    out = [0.0] * n
    notes = [(0.0, 523.25), (0.055, 659.25), (0.11, 783.99), (0.165, 1174.66)]
    for st, f in notes:
        s0 = int(st * SR)
        for j in range(n - s0):
            t = j / SR
            env = min(1.0, t / 0.008) * math.exp(-t * 5.2)
            out[s0 + j] += (math.sin(2.0 * math.pi * f * t) * 0.65 + math.sin(2.0 * math.pi * f * 2.0 * t) * 0.18) * env
    return _normalize(out, 0.76)


PRESETS = {
    "pop": lambda: _synth_pop(1, 1.0),
    "pop_double": _synth_pop_double,
    "whoosh_fast": lambda: _synth_whoosh(0.22, bright=True, seed=21),
    "whoosh_deep": lambda: _synth_whoosh(0.42, bright=False, seed=22),
    "punch_zoom": _synth_punch_zoom,
    "vine_boom": _synth_vine_boom,
    "record_stop": _synth_record_stop,
    "shutter": _synth_shutter,
    "ding": _synth_ding,
    "wrong_buzz": _synth_wrong_buzz,
    "tick_clock": _synth_tick_clock,
    "paper_rip": _synth_paper_rip,
    "marker_draw": _synth_marker_draw,
    "riser_short": _synth_riser_short,
    "typing": _synth_typing,
    "cash_ping": _synth_cash_ping,
    "glitch_snap": _synth_glitch_snap,
    "sparkle_end": _synth_sparkle_end,
}


def _load_real_foley_mono(foley_ref: str) -> list[float]:
    """Load a real CC0 Foley stem (by manifest ID or file path) decoded to normalized 48 kHz mono float samples."""
    p = Path(foley_ref)
    if not p.exists() and FOLEY_MANIFEST.exists():
        mf = json.loads(FOLEY_MANIFEST.read_text(encoding="utf-8"))
        for entry in mf.get("foley", []):
            if entry.get("id") == foley_ref or Path(entry.get("file", "")).stem == foley_ref:
                cand = AUDIO_LIB_DIR / entry["file"]
                if cand.exists():
                    p = cand
                    break
    if not p.exists():
        cand = AUDIO_LIB_DIR / "foley" / (foley_ref if foley_ref.endswith(".wav") else f"{foley_ref}.wav")
        if cand.exists():
            p = cand
    if not p.exists():
        raise FileNotFoundError(f"Real Foley asset not found: '{foley_ref}'")

    raw = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", str(p), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    )
    arr = array("f")
    arr.frombytes(raw)
    # Cap overly long ambience stems if accidentally dropped as a single hit (keep up to 4.5s with smooth tail fade)
    max_n = int(SR * 4.5)
    if len(arr) > max_n:
        arr = arr[:max_n]
        fade_n = int(SR * 0.15)
        for k in range(fade_n):
            arr[max_n - fade_n + k] *= (fade_n - k) / fade_n
    return _normalize(list(arr), 0.88)


def render_sfx_timeline(duration_s: float, cues: list[dict], out_wav: Path) -> dict:
    """Mix procedural CapCut SFX presets + real CC0 Foley WAVs into a 48 kHz stereo WAV (low-RAM array('f') engine)."""
    n_total = max(1, int(round(duration_s * SR)))
    left = array("f", [0.0]) * n_total
    right = array("f", [0.0]) * n_total
    cache: dict[str, list[float]] = {}
    placed = 0
    real_foley_used = 0

    for c in cues:
        foley_ref = c.get("foley") or c.get("file")
        if foley_ref:
            key = f"FOLEY::{foley_ref}"
            if key not in cache:
                cache[key] = _load_real_foley_mono(str(foley_ref))
            mono = cache[key]
            real_foley_used += 1
        else:
            name = str(c["sfx"]).strip().lower()
            if name not in PRESETS:
                raise ValueError(f"Unknown SFX preset '{name}'. Available: {sorted(PRESETS.keys())}")
            if name not in cache:
                cache[name] = PRESETS[name]()
            mono = cache[name]

        t0 = max(0.0, float(c["time_s"]) - float(c.get("j_cut_s", 0.0)))
        gain_db = float(c.get("gain_db", -10.0))
        pan = max(-0.85, min(0.85, float(c.get("pan", 0.0))))  # -1=L, 0=C, +1=R
        lin = 10.0 ** (gain_db / 20.0)
        gl = lin * math.cos((pan + 1.0) * math.pi * 0.25)
        gr = lin * math.sin((pan + 1.0) * math.pi * 0.25)
        s0 = int(round(t0 * SR))
        end_i = min(len(mono), n_total - s0)
        start_i = max(0, -s0)
        for i in range(start_i, end_i):
            idx = s0 + i
            v = mono[i]
            left[idx] += v * gl
            right[idx] += v * gr
        placed += 1

    # Soft safety limiter at -1.5 dBFS (0.84)
    pk_l = max((abs(x) for x in left), default=0.0)
    pk_r = max((abs(x) for x in right), default=0.0)
    pk = max(pk_l, pk_r)
    scale = (0.84 / pk) if pk > 0.84 else 1.0

    out_wav.parent.mkdir(parents=True, exist_ok=True)
    # Chunked stereo PCM16 packing (fast & low memory even on 12-minute Long videos)
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        chunk = 48000
        for off in range(0, n_total, chunk):
            end = min(n_total, off + chunk)
            inter = array("h", [0]) * ((end - off) * 2)
            j = 0
            for i in range(off, end):
                lv = left[i] * scale
                rv = right[i] * scale
                if lv > 1.0:
                    lv = 1.0
                elif lv < -1.0:
                    lv = -1.0
                if rv > 1.0:
                    rv = 1.0
                elif rv < -1.0:
                    rv = -1.0
                inter[j] = int(lv * 32767.0)
                inter[j + 1] = int(rv * 32767.0)
                j += 2
            wf.writeframes(inter.tobytes())

    return {
        "out_wav": str(out_wav),
        "duration_s": round(n_total / SR, 3),
        "cues_placed": placed,
        "real_foley_cues": real_foley_used,
        "peak_dbfs": round(20.0 * math.log10(max(1e-6, min(pk, 0.84))), 2),
    }


def main():
    ap = argparse.ArgumentParser(description="V9.5 Jenny Huỳnh × CapCut Pro SFX Studio (48 kHz Stereo)")
    ap.add_argument("--plan", type=Path, help="JSON file with {duration_s, cues: [{time_s, sfx, gain_db, pan}]}")
    ap.add_argument("--out", type=Path, help="Output 48 kHz stereo WAV path")
    ap.add_argument("--demo", type=Path, help="Render a 10s demo showcasing core CapCut SFX presets")
    ap.add_argument("--list", action="store_true", help="List all available SFX presets")
    args = ap.parse_args()

    if args.list:
        print("Available V9.5 CapCut SFX presets:", ", ".join(sorted(PRESETS.keys())))
        return

    if args.demo:
        demo_cues = [
            {"time_s": 0.20, "sfx": "whoosh_fast", "gain_db": -6.0},
            {"time_s": 0.65, "sfx": "pop", "gain_db": -5.0, "pan": -0.2},
            {"time_s": 1.00, "sfx": "pop_double", "gain_db": -5.0, "pan": 0.2},
            {"time_s": 1.65, "sfx": "punch_zoom", "gain_db": -4.0},
            {"time_s": 2.25, "sfx": "shutter", "gain_db": -5.0},
            {"time_s": 2.85, "sfx": "record_stop", "gain_db": -5.0},
            {"time_s": 3.55, "sfx": "wrong_buzz", "gain_db": -6.0},
            {"time_s": 4.25, "sfx": "paper_rip", "gain_db": -5.0},
            {"time_s": 4.85, "sfx": "marker_draw", "gain_db": -5.0},
            {"time_s": 5.50, "sfx": "typing", "gain_db": -6.0},
            {"time_s": 6.20, "sfx": "riser_short", "gain_db": -6.0},
            {"time_s": 7.05, "sfx": "vine_boom", "gain_db": -4.0},
            {"time_s": 8.05, "sfx": "ding", "gain_db": -5.0},
            {"time_s": 8.80, "sfx": "sparkle_end", "gain_db": -5.0},
        ]
        info = render_sfx_timeline(9.8, demo_cues, args.demo)
        print(f"[CAPCUT SFX DEMO OK] {info}")
        return

    if not args.plan or not args.out:
        ap.error("--plan and --out are required (or pass --demo / --list)")

    plan = json.loads(args.plan.read_text(encoding="utf-8"))
    info = render_sfx_timeline(float(plan["duration_s"]), plan["cues"], args.out)
    print(f"[CAPCUT SFX OK] {info}")


if __name__ == "__main__":
    main()
