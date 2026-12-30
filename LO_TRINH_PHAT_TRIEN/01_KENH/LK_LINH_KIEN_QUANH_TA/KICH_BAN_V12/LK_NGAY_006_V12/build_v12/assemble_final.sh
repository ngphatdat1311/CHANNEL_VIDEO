#!/usr/bin/env bash
set -euo pipefail

BASE="/run/media/nguyendat/USB_DATA/LO_TRINH_PHAT_TRIEN/01_KENH/LK_LINH_KIEN_QUANH_TA/KICH_BAN_V12/LK_NGAY_006_V12"
RM="$BASE/real_media"
MODELS="/tmp/lk006_models.mp4"
OVERLAY="/tmp/lk006_overlays_rgba.mov"
AUDIO="$BASE/audio_v12/final_audio_mix_vi.wav"
OUT="$BASE/build_v12/video_vi.mp4"

rm -f "$RM/real_08_lab_workbench.mp4"

ffmpeg -y \
  -i "$RM/real_01_power_outlet.mp4" \
  -i "$MODELS" \
  -i "$RM/real_02_hydro_dam.mp4" \
  -i "$RM/real_03_phone_desk.mp4" \
  -i "$RM/real_04_pcb_dense.mp4" \
  -i "$RM/real_05_pcb_macro2.mp4" \
  -i "$RM/real_06_humidity.mp4" \
  -i "$RM/real_07_sparks.mp4" \
  -i "$RM/real_04_pcb_dense.mp4" \
  -i "$RM/real_05_pcb_macro2.mp4" \
  -i "$RM/real_09_asian_phone.mp4" \
  -i "$OVERLAY" \
  -i "$AUDIO" \
  -filter_complex "\
    [0:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=2.86,setpts=PTS-STARTPTS,format=yuv420p[v0]; \
    [1:v]trim=start=0.00:end=4.12,setpts=N/(30*TB),setsar=1,format=yuv420p[v1]; \
    [2:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=4.02,setpts=PTS-STARTPTS,format=yuv420p[v2]; \
    [3:v]mpdecimate,setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=3.20,setpts=PTS-STARTPTS,format=yuv420p[v3]; \
    [4:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=3.80,setpts=PTS-STARTPTS,format=yuv420p[v4]; \
    [5:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=3.84,setpts=PTS-STARTPTS,format=yuv420p[v5]; \
    [1:v]trim=start=4.12:end=16.46,setpts=N/(30*TB),setsar=1,format=yuv420p[v6]; \
    [6:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=3.54,setpts=PTS-STARTPTS,format=yuv420p[v7]; \
    [7:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=2.56,setpts=PTS-STARTPTS,format=yuv420p[v8]; \
    [8:v]trim=start=14.0:duration=3.12,setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,format=yuv420p[v9]; \
    [9:v]trim=start=18.0:duration=3.06,setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,format=yuv420p[v10]; \
    [10:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=6.40,setpts=PTS-STARTPTS,format=yuv420p[v11]; \
    [1:v]trim=start=16.46:end=21.506,setpts=N/(30*TB),setsar=1,format=yuv420p[v12]; \
    [v0][v1][v2][v3][v4][v5][v6][v7][v8][v9][v10][v11][v12]concat=n=13:v=1:a=0,setpts=N/(30*TB)[base]; \
    [11:v]setpts=N/(30*TB),format=rgba[ov]; \
    [base][ov]overlay=0:0:shortest=1:format=auto,format=yuv420p[vout] \
  " \
  -map "[vout]" -map 12:a \
  -r 30 \
  -c:v libx264 -profile:v high -level 4.0 -crf 21 -maxrate 5000k -bufsize 10000k -g 60 -bf 2 \
  -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 \
  -shortest -movflags +faststart \
  "$OUT"

echo "[ASSEMBLE V12.4 ZERO-STUTTER OK] $OUT"
