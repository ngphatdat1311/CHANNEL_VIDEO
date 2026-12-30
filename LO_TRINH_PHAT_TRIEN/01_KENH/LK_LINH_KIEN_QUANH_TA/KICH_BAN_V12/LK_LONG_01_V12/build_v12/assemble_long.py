#!/usr/bin/env python3
"""
assemble_long.py — V12.4 Zero-Jitter Parallel Full-HD 1920x1080 @ 30fps Long Assembler for LK_LONG_01
- Exact audio sync to audio_v12/final_audio_mix_vi.wav (719.272s)
- ZERO FFmpeg zoompan! Uses 64-bit float PIL Image.Transform.AFFINE (Resampling.BILINEAR) piped to FFmpeg
  for mathematically smooth sub-pixel Ken Burns motion (0 Zoompan-Jitter!).
- Skips fade-from-black intros on Wikimedia videos (-ss 1.8) -> 0 Anti-Black-Drop!
- Removes dark-navy bokeh photo_27_light_bulb.jpg -> 0 Anti-AI-Theme!
- Native setpts=N/(30*TB) on all real videos -> 0 Pulldown-Stutter!
"""
import concurrent.futures
import pathlib
import subprocess
from PIL import Image

ROOT = pathlib.Path("/run/media/nguyendat/USB_DATA/LO_TRINH_PHAT_TRIEN")
EP = ROOT / "01_KENH/LK_LINH_KIEN_QUANH_TA/KICH_BAN_V12/LK_LONG_01_V12"
RM = EP / "real_media"
AUDIO = EP / "audio_v12/final_audio_mix_vi.wav"
MODELS = pathlib.Path("/tmp/lk_long01_models.mp4")
CHAPS = pathlib.Path("/tmp/lk_long01_chapters.mp4")
OUT = EP / "build_v12/video_vi.mp4"
SEG_DIR = pathlib.Path("/tmp/lk_long01_segs_v2")
SEG_DIR.mkdir(parents=True, exist_ok=True)

AUDIO_DUR = float(subprocess.check_output([
    "ffprobe", "-v", "error", "-show_entries", "format=duration",
    "-of", "default=noprint_wrappers=1:nokey=1", str(AUDIO)
], text=True).strip())
print(f"[ASSEMBLE LONG V12.4 AFFINE] Target exact audio duration: {AUDIO_DUR:.3f}s")

TIMELINE = [
    # === CHƯƠNG 1: HOOK 0.2s & NÚT "T" (0.00 -> 48.16s) ===
    ("img",   "photo_04_bathroom_shower.jpg",   0.0,  4.2, "zin"),
    ("img",   "wm_01_rccb_front_test.jpg",      0.0,  5.5, "zin"),
    ("img",   "wm_03_mcb_panel_hager.jpg",      0.0,  4.8, "zout"),
    ("img",   "photo_05_hotpot_steam.jpg",      0.0,  3.3, "zin"),
    ("vid",   "real_01_electric_meter.mp4",     1.0,  3.3, "vid"),
    # Re-Hook #1 (21.10s) -> Model #1: Pháo đài 5 lớp (22.0s)
    ("model", "models",                         0.0, 22.0, "copy"),
    ("img",   "photo_01_panel_din_rail.jpg",    0.0,  5.06, "zin"),

    # === CHƯƠNG 2: VỆ SĨ #1 — MCB (48.16 -> 241.54s) ===
    ("chap",  "chaps",                          0.0,  3.0, "copy"),
    ("img",   "wm_04_mcb_four_breakers.jpg",    0.0,  6.5, "zin"),
    ("vid",   "real_04_dip_switch.mp4",         2.0,  6.5, "vid"),   # Skip fade-in black!
    ("img",   "photo_02_mcb_row_busbar.jpg",    0.0,  6.0, "zout"),
    ("img",   "photo_29_stove_cooking.jpg",     0.0,  5.5, "zin"),
    ("img",   "photo_07_kettle_black.jpg",      0.0,  5.5, "zout"),
    ("vid",   "real_03_induction_redhot.mp4",   1.2,  5.56, "vid"),
    # 86.72s -> Model #2A: MCB Thanh lưỡng kim (30.0s: m_t 22..52)
    ("model", "models",                        22.0, 30.0, "copy"),
    # 116.72 -> 138.34s (21.62s)
    ("img",   "photo_28_fridge_kitchen.jpg",    0.0,  5.5, "zin"),
    ("img",   "photo_22_ac_compressor.jpg",     0.0,  5.5, "zout"),
    ("img",   "photo_23_ac_indoor.jpg",         0.0,  5.3, "zin"),
    ("vid",   "real_02_vu_meters.mp4",          1.0,  5.32, "vid"),
    # 138.34s -> Model #2B: MCB Cuộn điện từ & Buồng dập hồ quang (28.0s: m_t 52..80)
    ("model", "models",                        52.0, 28.0, "copy"),
    # 166.34 -> 192.20s (25.86s)
    ("img",   "photo_17_sparks_arc.jpg",        0.0,  5.2, "zin"),
    ("img",   "wm_05_mcb_arc_chute_4k.jpg",     0.0,  7.0, "zin"),
    ("img",   "wm_06_mcb_arc_chute_open.jpg",   0.0,  7.0, "zout"),
    ("img",   "photo_18_sparks_spray.jpg",      0.0,  6.66, "zin"),
    # 192.20s -> Model #3: Cú lật rùng mình 50mA vs 16.000mA (26.0s: m_t 80..106)
    ("model", "models",                        80.0, 26.0, "copy"),
    # 218.20 -> 241.54s (23.34s) — Bright daylight shots (no dark-navy light bulb!)
    ("img",   "photo_04_bathroom_shower.jpg",   0.0,  7.5, "zout"),
    ("img",   "wm_04_mcb_four_breakers.jpg",    0.0,  8.0, "zout"),
    ("vid",   "real_01_electric_meter.mp4",     5.0,  7.84, "vid"),

    # === CHƯƠNG 3: VỆ SĨ #2 — RCCB / RCBO & NÚT "T" (241.54 -> 390.64s) ===
    ("chap",  "chaps",                          3.0,  3.0, "copy"),
    ("img",   "wm_01_rccb_front_test.jpg",      0.0,  6.0, "zout"),
    ("img",   "wm_02_rccb_inside_toroid.jpg",   0.0,  5.46, "zin"),
    # 256.00s -> Model #4: Lõi biến dòng xuyến + Kính lúp thật (32.0s: m_t 106..138)
    ("model", "models",                       106.0, 32.0, "copy"),
    # 288.00 -> 333.42s (45.42s)
    ("img",   "photo_20_copper_coil_macro.jpg", 0.0,  7.5, "zin"),
    ("vid",   "real_11_arduino_hbridge.mp4",    1.5,  7.5, "vid"),
    ("img",   "wm_12_gfci_tester_cc0.jpg",      0.0,  8.0, "zin"),
    ("img",   "photo_24_eye_macro.jpg",         0.0,  8.0, "zin"),
    ("img",   "wm_03_mcb_panel_hager.jpg",      0.0,  7.2, "zin"),
    ("img",   "photo_03_tech_test_breaker.jpg", 0.0,  7.22, "zout"),
    # 333.42s -> Model #5: Mạch điện trở nút T & Điểm mù L+N (26.0s: m_t 138..164)
    ("model", "models",                       138.0, 26.0, "copy"),
    # 359.42 -> 390.64s (31.22s) — Bright daylight shots + skip fade-in on real_09!
    ("vid",   "real_10_boiler_steam.mp4",       1.5,  8.0, "vid"),
    ("img",   "wm_16_smart_panel_cc0.jpg",      0.0,  7.5, "zin"),
    ("img",   "photo_28_fridge_kitchen.jpg",    0.0,  7.5, "zout"),
    ("vid",   "real_09_timer_motor.mp4",        2.5,  8.22, "vid"),  # Skip fade-in black!

    # === CHƯƠNG 4: VỆ SĨ #3 — DÂY NỐI ĐẤT PE & BẺ CHÂN THỨ 3 (390.64 -> 510.26s) ===
    ("chap",  "chaps",                          6.0,  3.0, "copy"),
    ("img",   "photo_11_plug_3pin_outlet.jpg",  0.0,  7.5, "zin"),
    ("img",   "photo_15_pliers_workbench.jpg",  0.0,  7.5, "zin"),
    ("img",   "photo_16_wire_cutter.jpg",       0.0,  7.0, "zout"),
    ("img",   "wm_11_plug_3pin_asian.jpg",      0.0,  7.5, "zin"),
    ("img",   "wm_10_pe_ground_rod.jpg",        0.0,  7.5, "zin"),
    ("img",   "photo_13_washing_machine.jpg",   0.0,  6.5, "zout"),
    ("img",   "photo_14_washing_closeup.jpg",   0.0,  4.86, "zin"),
    # 442.00s -> Model #6: 2 Thế giới song song Không PE vs Có PE (28.0s: m_t 164..192)
    ("model", "models",                       164.0, 28.0, "copy"),
    # 470.00 -> 510.26s (40.26s)
    ("img",   "photo_19_laptop_aluminum.jpg",   0.0,  8.5, "zin"),
    ("img",   "photo_21_cables_bundle.jpg",     0.0,  8.0, "zout"),
    ("img",   "wm_15_power_strip_overload.jpg", 0.0,  8.0, "zin"),
    ("img",   "wm_13_multimeter_digital.jpg",   0.0,  8.0, "zout"),
    ("img",   "photo_10_power_strip_messy.jpg", 0.0,  7.76, "zin"),

    # === CHƯƠNG 5: VỆ SĨ #4 & #5 — CẦU CHÌ NHIỆT TCO & THANH ĐỒNG (510.26 -> 638.06s) ===
    ("chap",  "chaps",                          9.0,  3.0, "copy"),
    ("img",   "photo_06_hotpot_overhead.jpg",   0.0,  6.5, "zin"),
    ("vid",   "real_06_fire_flame.mp4",         1.5,  6.5, "vid"),
    ("img",   "wm_07_thermal_fuse_tco.jpg",     0.0,  7.74, "zin"),
    # 534.00s -> Model #7: Mặt cắt ống TCO + Kính lúp thật (26.0s: m_t 192..218)
    ("model", "models",                       192.0, 26.0, "copy"),
    # 560.00 -> 586.00s (26.0s)
    ("vid",   "real_05_candle_slowmo.mp4",      1.5,  7.0, "vid"),
    ("img",   "wm_08_thermal_switches_cc0.jpg", 0.0,  6.5, "zin"),
    ("img",   "photo_08_kettle_boiling.jpg",    0.0,  6.0, "zout"),
    ("img",   "photo_09_power_strip_studio.jpg",0.0,  6.5, "zin"),
    # 586.00s -> Model #8: Ruột ổ cắm lá sắt vs thanh đồng + Joule (30.0s: m_t 218..248)
    ("model", "models",                       218.0, 30.0, "copy"),
    # 616.00 -> 638.06s (22.06s)
    ("vid",   "real_07_cooking_wok_cc0.mp4",    1.5,  7.5, "vid"),
    ("img",   "photo_26_fire_extinguisher.jpg", 0.0,  7.2, "zout"),
    ("img",   "photo_20_copper_coil_macro.jpg", 0.0,  7.36, "zout"),

    # === CHƯƠNG 6: CHECKLIST 2 PHÚT & LONG BINGE BRIDGE (638.06 -> 719.272s) ===
    ("chap",  "chaps",                         12.0,  3.0, "copy"),
    ("img",   "photo_03_tech_test_breaker.jpg", 0.0,  3.0, "zin"),
    # 644.06s -> Scene 10: Checklist 4 Bước (30.0s: m_t 248..278)
    ("model", "models",                       248.0, 30.0, "copy"),
    # 674.06 -> 709.272s (35.21s)
    ("img",   "wm_12_gfci_tester_cc0.jpg",      0.0,  7.5, "zout"),
    ("img",   "photo_09_power_strip_studio.jpg",0.0,  7.5, "zout"),
    ("img",   "photo_13_washing_machine.jpg",   0.0,  7.5, "zin"),
    ("img",   "photo_01_panel_din_rail.jpg",    0.0,  6.5, "zout"),
    ("img",   "photo_02_mcb_row_busbar.jpg",    0.0,  6.21, "zin"),
    # 709.272 -> 719.272s (10.0s): Long Binge Bridge (OUTRO_NO_LOGO -> LK_NGAY_006 50K vs 500K!)
    ("chap",  "chaps",                         15.0, 10.0, "copy"),
]

tot = sum(x[3] for x in TIMELINE)
diff = AUDIO_DUR - tot
kind, src, st, d, m = TIMELINE[-2]
TIMELINE[-2] = (kind, src, st, round(d + diff, 3), m)
print(f"[TIMELINE] {len(TIMELINE)} segments | exact sum = {sum(x[3] for x in TIMELINE):.3f}s")

ENC_FLAGS = [
    "-r", "30", "-video_track_timescale", "30000",
    "-c:v", "libx264", "-profile:v", "high", "-level", "4.0",
    "-crf", "21", "-maxrate", "4800k", "-bufsize", "9600k", "-g", "60", "-bf", "2",
    "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    "-an",
]

def render_affine_photo(img_path: pathlib.Path, frames: int, mode: str, out_seg: pathlib.Path):
    """64-bit float PIL Image.Transform.AFFINE sub-pixel Ken Burns -> ZERO zoompan integer jitter!"""
    im = Image.open(img_path).convert("RGB")
    tw, th = 1920, 1080
    # Pre-cover-crop cleanly to exact 16:9 at <= 2560x1440 for crisp fast 64-bit affine resampling
    ar, tr = im.width / im.height, tw / th
    if ar > tr:
        nw = int(round(im.height * tr))
        x0 = (im.width - nw) // 2
        im = im.crop((x0, 0, x0 + nw, im.height))
    else:
        nh = int(round(im.width / tr))
        y0 = (im.height - nh) // 2
        im = im.crop((0, y0, im.width, y0 + nh))
    if im.width > 2400:
        im = im.resize((2400, 1350), Image.Resampling.LANCZOS)
    sw, sh = im.size

    proc = subprocess.Popen([
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{tw}x{th}", "-r", "30", "-i", "pipe:0",
        *ENC_FLAGS, str(out_seg)
    ], stdin=subprocess.PIPE)

    try:
        for f in range(frames):
            u = f / max(1, frames - 1)
            z = (1.00 + 0.075 * u) if mode == "zin" else (1.075 - 0.075 * u)
            # Subtle smooth horizontal drift too so motion is silky documentary cinema
            pan_x = (u - 0.5) * 0.016 * sw if mode == "zin" else (0.5 - u) * 0.016 * sw
            inv_s = (sw / tw) / z
            cx_src = sw * 0.5 + pan_x
            cy_src = sh * 0.5
            x_off = cx_src - (tw * 0.5) * inv_s
            y_off = cy_src - (th * 0.5) * inv_s
            frame_im = im.transform(
                (tw, th),
                Image.Transform.AFFINE,
                (inv_s, 0.0, x_off, 0.0, inv_s, y_off),
                resample=Image.Resampling.BILINEAR,
            )
            proc.stdin.write(frame_im.tobytes())
    finally:
        proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"FFmpeg affine pipe failed rc={rc} on {img_path.name}")

def render_seg(args):
    idx, (kind, src, st, dur, mode) = args
    out_seg = SEG_DIR / f"seg_{idx:03d}.mp4"
    frames = max(1, int(round(dur * 30)))
    exact_dur = frames / 30.0

    if kind == "model":
        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-ss", f"{st:.3f}", "-t", f"{exact_dur:.3f}", "-i", str(MODELS),
            "-vf", "setpts=N/(30*TB),setsar=1,format=yuv420p",
            *ENC_FLAGS, str(out_seg)
        ]
        subprocess.run(cmd, check=True)
    elif kind == "chap":
        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-ss", f"{st:.3f}", "-t", f"{exact_dur:.3f}", "-i", str(CHAPS),
            "-vf", "setpts=N/(30*TB),setsar=1,format=yuv420p",
            *ENC_FLAGS, str(out_seg)
        ]
        subprocess.run(cmd, check=True)
    elif kind == "vid":
        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-stream_loop", "-1", "-ss", f"{st:.3f}", "-i", str(RM / src),
            "-vf", f"setpts=N/(30*TB),scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1,trim=end_frame={frames},setpts=N/(30*TB),format=yuv420p",
            *ENC_FLAGS, str(out_seg)
        ]
        subprocess.run(cmd, check=True)
    else:
        render_affine_photo(RM / src, frames, mode, out_seg)

    return idx, out_seg

with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    results = list(ex.map(render_seg, enumerate(TIMELINE)))

results.sort(key=lambda x: x[0])
lst = SEG_DIR / "concat.txt"
lst.write_text("\n".join(f"file '{p.as_posix()}'" for _, p in results) + "\n", encoding="utf-8")

subprocess.run([
    "ffmpeg", "-y", "-v", "error",
    "-f", "concat", "-safe", "0", "-i", str(lst),
    "-i", str(AUDIO),
    "-map", "0:v:0", "-map", "1:a:0",
    "-c:v", "copy",
    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
    "-shortest", "-movflags", "+faststart",
    str(OUT)
], check=True)

sz_mb = OUT.stat().st_size / (1024 * 1024)
print(f"[ASSEMBLE LONG V12.4 AFFINE OK] {OUT} ({sz_mb:.2f} MB)")
