#!/usr/bin/env bash
set -euo pipefail

BASE="/run/media/nguyendat/USB_DATA/LO_TRINH_PHAT_TRIEN/01_KENH/LK_LINH_KIEN_QUANH_TA/KICH_BAN_V12/LK_NGAY_007_V12"
RM="$BASE/real_media"
MODELS="/tmp/lk007_models.mp4"
OVERLAY="/tmp/lk007_overlays_rgba.mov"
AUDIO="$BASE/audio_v12/final_audio_mix_vi.wav"
OUT="$BASE/build_v12/video_vi.mp4"

ffmpeg -y \
  -i "$RM/real_01_laptop_kb.mp4" \
  -i "$RM/real_03_mainboard_asm.mp4" \
  -i "$RM/real_02_water_flow.mp4" \
  -i "$RM/real_06_copper_mech.mp4" \
  -i "$MODELS" \
  -i "$RM/real_05_typing_work.mp4" \
  -i "$RM/real_04_usb_macro.mp4" \
  -i "$OVERLAY" \
  -i "$AUDIO" \
  -filter_complex "\
    [0:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=3.16,setpts=PTS-STARTPTS,format=yuv420p[v0]; \
    [1:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=4.44,setpts=PTS-STARTPTS,format=yuv420p[v1]; \
    [2:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=3.36,setpts=PTS-STARTPTS,format=yuv420p[v2]; \
    [3:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=4.60,setpts=PTS-STARTPTS,format=yuv420p[v3]; \
    [4:v]trim=start=0.00:end=25.88,setpts=N/(30*TB),setsar=1,format=yuv420p[v4]; \
    [5:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=5.06,setpts=PTS-STARTPTS,format=yuv420p[v5]; \
    [6:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=4.02,setpts=PTS-STARTPTS,format=yuv420p[v6]; \
    [4:v]trim=start=25.88:end=31.694,setpts=N/(30*TB),setsar=1,format=yuv420p[v7]; \
    [v0][v1][v2][v3][v4][v5][v6][v7]concat=n=8:v=1:a=0,setpts=N/(30*TB)[base]; \
    [7:v]setpts=N/(30*TB),format=rgba[ov]; \
    [base][ov]overlay=0:0:shortest=1:format=auto,format=yuv420p[vout] \
  " \
  -map "[vout]" -map 8:a \
  -r 30 \
  -c:v libx264 -profile:v high -level 4.0 -crf 21 -maxrate 5000k -bufsize 10000k -g 60 -bf 2 \
  -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 \
  -shortest -movflags +faststart \
  "$OUT"

echo "[ASSEMBLE V12.4 ZERO-STUTTER OK] $OUT"
