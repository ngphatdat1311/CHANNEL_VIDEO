#!/usr/bin/env python3
"""
soundscape_mixer_v3.py — V12.1 3-Layer Broadcast Cinema Soundscape Mixer
========================================================================
Voice + Calibrated Room-Tone Ambience + Precision Foley SFX + Dynamic BGM + 2-Pass Linear Loudnorm:
  - Layer 1: Natural 1.00x Voiceover (clean highpass 75Hz, 0 aecho, sidechain key only when BGM present)
  - Layer 2: Channel-matched psychoacoustic Room-Tone Ambience (-36 to -39 dBFS calibrated) so BGM_CUT
             moments stay cinematic & alive instead of sterile digital silence
  - Layer 3: Dynamic Mood BGM (reads exact V12 `audio_mix_matrix_v12.json` keys + Vocal-Pocket EQ carve
             + click-free 50ms ramped BGM_CUT windows + gentle zero-pumping sidechain ducking)
             + 0.01s precision Foley SFX hits (with J-Cut support)
  - Master : True Broadcast 2-Pass Linear Loudnorm to -14.0 LUFS (TP -1.5 dBTP) verified via ebur128.

Usage:
  python3 02_HE_THONG/tools/soundscape_mixer_v3.py --channel TC \
      --voice voice.wav --bgm bgm.mp3 --out master_mix.m4a \
      --bgm-cut 4.8:5.25 --sfx sfx1.wav@0.05:-9 --sfx sfx2.wav@4.75:-8
"""
import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MATRIX_PATH = ROOT / "02_HE_THONG" / "config" / "audio_mix_matrix_v12.json"

# Calibrated psychoacoustic room-tone presets (amplitude=1.0 base -> exact dBFS target after bandpass)
AMBIENCE_PRESETS = {
    "KH": {"noise": "pink", "band": "highpass=f=120,lowpass=f=950", "vol_db": -38.0},
    "LK": {"noise": "pink", "band": "highpass=f=110,lowpass=f=880", "vol_db": -38.0},
    "TT": {"noise": "pink", "band": "highpass=f=140,lowpass=f=1100", "vol_db": -38.5},
    "LS": {"noise": "brown", "band": "highpass=f=70,lowpass=f=420", "vol_db": -36.0},
    "TN": {"noise": "brown", "band": "highpass=f=80,lowpass=f=500", "vol_db": -37.0},
    "MB": {"noise": "pink", "band": "highpass=f=200,lowpass=f=1500", "vol_db": -38.5},
    "SA": {"noise": "pink", "band": "highpass=f=180,lowpass=f=1300", "vol_db": -37.5},
    "SH": {"noise": "pink", "band": "highpass=f=160,lowpass=f=1250", "vol_db": -38.0},
    "TC": {"noise": "pink", "band": "highpass=f=150,lowpass=f=1100", "vol_db": -38.0},
    "QL": {"noise": "pink", "band": "highpass=f=140,lowpass=f=1000", "vol_db": -38.0},
}


def ffprobe_duration(path: Path) -> float:
    p = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(p.stdout.strip())


def measure_lufs(path: Path) -> tuple[float | None, float | None]:
    p = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    i_m = re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", p.stderr)
    tp_m = re.findall(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS", p.stderr)
    return (float(i_m[-1]) if i_m else None, float(tp_m[-1]) if tp_m else None)


def build_smooth_bgm_cut_expr(
    bgm_cuts: list[tuple[float, float]],
    floor_gain: float = 0.02,
    ramp_s: float = 0.05,
) -> str:
    """Build click-free ramped FFmpeg volume expression for BGM_CUT windows (50ms entry/exit ramps)."""
    terms: list[str] = []
    for s, e in bgm_cuts:
        if e <= s:
            continue
        r = min(ramp_s, max(0.015, (e - s) * 0.25))
        s_in = s + r
        e_out = e - r
        span = 1.0 - floor_gain
        # Entry ramp [s, s+r] -> floor [s+r, e-r] -> Exit ramp [e-r, e]
        term = (
            f"if(between(t,{s:.3f},{s_in:.3f}),"
            f"1.0-{span:.3f}*((t-{s:.3f})/{r:.3f}),"
            f"if(between(t,{s_in:.3f},{e_out:.3f}),{floor_gain:.3f},"
            f"if(between(t,{e_out:.3f},{e:.3f}),"
            f"{floor_gain:.3f}+{span:.3f}*((t-{e_out:.3f})/{r:.3f}),1.0)))"
        )
        terms.append(term)
    if not terms:
        return ""
    # Multiply gains across multiple windows so overlapping cuts remain smooth & bounded
    return "*".join(f"({t})" for t in terms)


def load_channel_mix_cfg(channel: str) -> dict:
    """Load exact V12 channel mix profile from audio_mix_matrix_v12.json (defaults + channel override)."""
    cfg = {
        "bgm_db": -16.5,
        "bgm_eq_cut_hz": 2400,
        "bgm_eq_cut_db": -3.0,
        "sc_threshold": 0.045,
        "sc_ratio": 1.65,
        "sc_attack_ms": 28,
        "sc_release_ms": 380,
    }
    if MATRIX_PATH.exists():
        matrix = json.loads(MATRIX_PATH.read_text(encoding="utf-8"))
        cfg.update(matrix.get("defaults", {}))
        cfg.update(matrix.get("channels", {}).get(channel.upper(), {}))
    return {
        "bgm_db": float(cfg.get("bgm_db", cfg.get("bgm_level_db", -16.5))),
        "bgm_eq_cut_hz": int(cfg.get("bgm_eq_cut_hz", 2400)),
        "bgm_eq_cut_db": float(cfg.get("bgm_eq_cut_db", -3.0)),
        "sc_threshold": float(cfg.get("sc_threshold", 0.045)),
        "sc_ratio": float(cfg.get("sc_ratio", cfg.get("sidechain_ratio", 1.65))),
        "sc_attack_ms": int(cfg.get("sc_attack_ms", 28)),
        "sc_release_ms": int(cfg.get("sc_release_ms", cfg.get("sidechain_release_ms", 380))),
    }


def apply_two_pass_loudnorm(
    in_wav: Path,
    out_path: Path,
    target_lufs: float = -14.0,
    target_tp: float = -1.5,
    target_lra: float = 9.0,
) -> dict:
    """True broadcast 2-pass linear loudnorm (zero pumping, exact target LUFS)."""
    p1 = subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-i", str(in_wav),
            "-af", f"loudnorm=I={target_lufs}:TP={target_tp}:LRA={target_lra}:print_format=json",
            "-f", "null", "-",
        ],
        capture_output=True, text=True, check=True,
    )
    m = re.search(r"\{\s*\"input_i\"[\s\S]*?\}", p1.stderr)
    ext = out_path.suffix.lower()
    codec_args = (
        ["-c:a", "aac", "-b:a", "192k"]
        if ext in (".m4a", ".mp4")
        else (["-c:a", "libmp3lame", "-b:a", "192k"] if ext == ".mp3" else ["-c:a", "pcm_s24le"])
    )

    if m:
        stats = json.loads(m.group(0))
        ln_flt = (
            f"loudnorm=I={target_lufs}:TP={target_tp}:LRA={target_lra}:"
            f"measured_I={stats['input_i']}:measured_LRA={stats['input_lra']}:"
            f"measured_TP={stats['input_tp']}:measured_thresh={stats['input_thresh']}:"
            f"offset={stats['target_offset']}:linear=true:print_format=summary"
        )
        mode = "2pass_linear"
    else:
        ln_flt = f"loudnorm=I={target_lufs}:TP={target_tp}:LRA={target_lra}"
        mode = "1pass_fallback"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
            "-i", str(in_wav), "-af", ln_flt,
            "-ar", "48000", "-ac", "2", *codec_args, str(out_path),
        ],
        check=True,
    )
    lufs, tp = measure_lufs(out_path)
    return {"mode": mode, "measured_lufs": lufs, "measured_peak_dbfs": tp}


def parse_bgm_cuts(cut_specs: list[str]) -> list[tuple[float, float]]:
    cuts = []
    for sp in cut_specs:
        if ":" not in sp:
            continue
        a, b = sp.split(":", 1)
        s, e = float(a), float(b)
        if e > s >= 0:
            cuts.append((s, e))
    return cuts


def parse_sfx_specs(sfx_specs: list[str]) -> list[tuple[Path, float, float]]:
    out = []
    for sp in sfx_specs:
        # Format: path@time_s[:gain_db]
        if "@" not in sp:
            continue
        p_str, rest = sp.rsplit("@", 1)
        if ":" in rest:
            t_str, g_str = rest.split(":", 1)
            gain_db = float(g_str)
        else:
            t_str, gain_db = rest, -10.0
        p = Path(p_str)
        if p.exists():
            out.append((p, max(0.0, float(t_str)), gain_db))
    return out


def mix_soundscape(
    channel: str,
    voice_path: Path,
    bgm_path: Path | None,
    out_path: Path,
    bgm_cuts: list[tuple[float, float]],
    sfx_items: list[tuple[Path, float, float]],
    target_lufs: float = -14.0,
) -> dict:
    ch = channel.upper()
    ch_cfg = load_channel_mix_cfg(ch)
    bgm_db = ch_cfg["bgm_db"]
    eq_hz = ch_cfg["bgm_eq_cut_hz"]
    eq_db = ch_cfg["bgm_eq_cut_db"]
    sc_thr = ch_cfg["sc_threshold"]
    sc_ratio = ch_cfg["sc_ratio"]
    sc_atk = ch_cfg["sc_attack_ms"]
    sc_release = ch_cfg["sc_release_ms"]
    amb_cfg = AMBIENCE_PRESETS.get(ch, AMBIENCE_PRESETS["KH"])

    dur = ffprobe_duration(voice_path)
    total_dur = round(dur + 0.25, 3)

    has_bgm = bool(bgm_path and bgm_path.exists())
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "warning"]
    # Input 0: Voice
    cmd += ["-i", str(voice_path)]
    # Input 1: Calibrated subtle room-tone ambience (amplitude=1.0 -> exact vol_db after bandpass)
    cmd += [
        "-f", "lavfi",
        "-i", f"anoisesrc=color={amb_cfg['noise']}:sample_rate=48000:amplitude=1.0:duration={total_dur}",
    ]

    next_idx = 2
    bgm_idx = None
    if has_bgm:
        cmd += ["-stream_loop", "-1", "-i", str(bgm_path)]
        bgm_idx = next_idx
        next_idx += 1

    sfx_indices = []
    for p, ts, gdb in sfx_items:
        cmd += ["-i", str(p)]
        sfx_indices.append((next_idx, ts, gdb))
        next_idx += 1

    filters = []
    # Layer 1: Voice clean (highpass 75Hz, stereo 48kHz; only asplit when BGM consumes [v_sc]!)
    if has_bgm:
        filters.append(
            f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=75,"
            f"apad=whole_dur={total_dur:.3f},atrim=duration={total_dur:.3f},asplit=2[v_main][v_sc]"
        )
    else:
        filters.append(
            f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=75,"
            f"apad=whole_dur={total_dur:.3f},atrim=duration={total_dur:.3f}[v_main]"
        )

    # Layer 2: Calibrated room-tone ambience with smooth fade-in/out
    fade_out_st = max(0.1, total_dur - 0.35)
    filters.append(
        f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,{amb_cfg['band']},"
        f"volume={amb_cfg['vol_db']}dB,afade=t=in:st=0:d=0.25,afade=t=out:st={fade_out_st:.2f}:d=0.35[amb]"
    )

    mix_inputs = ["[v_main]", "[amb]"]

    # Layer 3A: Dynamic BGM with Vocal-Pocket EQ carve + 50ms click-free BGM_CUT ramps + zero-pumping sidechain
    if bgm_idx is not None:
        cut_expr = build_smooth_bgm_cut_expr(bgm_cuts, floor_gain=0.02, ramp_s=0.05)
        cut_filter = f",volume='{cut_expr}':eval=frame" if cut_expr else ""
        filters.append(
            f"[{bgm_idx}:a]atrim=0:{total_dur:.3f},asetpts=PTS-STARTPTS,"
            f"aformat=sample_rates=48000:channel_layouts=stereo,"
            f"loudnorm=I=-14:TP=-1.5:LRA=9,"
            f"equalizer=f={eq_hz}:t=q:w=1.1:g={eq_db:.1f},"
            f"volume={bgm_db:.1f}dB{cut_filter},"
            f"afade=t=in:st=0:d=0.20,afade=t=out:st={fade_out_st:.2f}:d=0.35[bgm_raw]"
        )
        filters.append(
            f"[bgm_raw][v_sc]sidechaincompress=threshold={sc_thr:.3f}:ratio={sc_ratio:.2f}:"
            f"attack={sc_atk}:release={sc_release}:makeup=1[bgm_duck]"
        )
        mix_inputs.append("[bgm_duck]")

    # Layer 3B: 0.01s precision Foley SFX hits
    for k, (idx, ts, gdb) in enumerate(sfx_indices):
        ms = int(round(ts * 1000))
        filters.append(
            f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
            f"volume={gdb:.1f}dB,adelay={ms}|{ms}[sfx{k}]"
        )
        mix_inputs.append(f"[sfx{k}]")

    # Combine all layers cleanly into 24-bit pre-master WAV, then run true 2-pass linear loudnorm
    filters.append(
        f"{''.join(mix_inputs)}amix=inputs={len(mix_inputs)}:duration=first:dropout_transition=0:normalize=0,"
        f"alimiter=limit=0.95:level=0:latency=1,atrim=duration={total_dur:.3f}[pre_master]"
    )

    with tempfile.TemporaryDirectory(prefix="v12_soundscape_") as td:
        pre_wav = Path(td) / "pre_master.wav"
        cmd += ["-filter_complex", ";".join(filters), "-map", "[pre_master]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s24le", str(pre_wav)]
        subprocess.run(cmd, check=True)
        norm_res = apply_two_pass_loudnorm(pre_wav, out_path, target_lufs=target_lufs, target_tp=-1.5, target_lra=9.0)

    return {
        "channel": ch,
        "duration_s": total_dur,
        "bgm_level_db": bgm_db,
        "bgm_eq_cut_hz": eq_hz,
        "bgm_eq_cut_db": eq_db,
        "sc_ratio": sc_ratio,
        "sc_release_ms": sc_release,
        "ambience_db": amb_cfg["vol_db"],
        "bgm_cuts_count": len(bgm_cuts),
        "sfx_count": len(sfx_indices),
        "loudnorm_mode": norm_res["mode"],
        "measured_lufs": norm_res["measured_lufs"],
        "measured_peak_dbfs": norm_res["measured_peak_dbfs"],
        "output": str(out_path),
    }


def main():
    ap = argparse.ArgumentParser(description="V12.1 3-Layer Broadcast Soundscape Storytelling Mixer")
    ap.add_argument("--channel", required=True, help="Channel code (KH..MB)")
    ap.add_argument("--voice", required=True, help="Voiceover audio path (1.00x clean)")
    ap.add_argument("--bgm", default="", help="Genre-matched BGM path")
    ap.add_argument("--out", required=True, help="Output master audio (.m4a/.mp3/.wav)")
    ap.add_argument("--bgm-cut", action="append", default=[], help="BGM mute window 'start:end' in seconds (repeatable)")
    ap.add_argument("--sfx", action="append", default=[], help="Foley hit 'path@sec:gain_db' (repeatable)")
    ap.add_argument("--target-lufs", type=float, default=-14.0)
    args = ap.parse_args()

    res = mix_soundscape(
        channel=args.channel,
        voice_path=Path(args.voice),
        bgm_path=Path(args.bgm) if args.bgm else None,
        out_path=Path(args.out),
        bgm_cuts=parse_bgm_cuts(args.bgm_cut),
        sfx_items=parse_sfx_specs(args.sfx),
        target_lufs=args.target_lufs,
    )
    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
