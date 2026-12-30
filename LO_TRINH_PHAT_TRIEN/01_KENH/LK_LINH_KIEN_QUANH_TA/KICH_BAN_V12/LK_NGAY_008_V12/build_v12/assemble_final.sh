#!/usr/bin/env bash
set -euo pipefail

BASE="/run/media/nguyendat/USB_DATA/LO_TRINH_PHAT_TRIEN/01_KENH/LK_LINH_KIEN_QUANH_TA/KICH_BAN_V12/LK_NGAY_008_V12"
RM="$BASE/real_media"
MODELS="/tmp/lk008_models.mp4"
OVERLAY="/tmp/lk008_overlays_rgba.mov"
AUDIO="$BASE/audio_v12/final_audio_mix_vi.wav"
OUT="$BASE/build_v12/video_vi.mp4"

ffmpeg -y \
  -i "$RM/real_01_boiling_water.mp4" \
  -i "$RM/real_02_boiling_bubbles.mp4" \
  -i "$RM/real_05_boiling_pot_vert.mp4" \
  -i "$RM/real_04_hot_steam_vert.mp4" \
  -i "$RM/real_06_steam_mech.mp4" \
  -i "$MODELS" \
  -i "$RM/photo_02_kettle_jet_steam.jpg" \
  -i "$RM/real_01_boiling_water.mp4" \
  -i "$OVERLAY" \
  -i "$AUDIO" \
  -filter_complex "\
    [0:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=1.20,setpts=PTS-STARTPTS,format=yuv420p[v0]; \
    [1:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=1.20,setpts=PTS-STARTPTS,format=yuv420p[v1]; \
    [2:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=1.20,setpts=PTS-STARTPTS,format=yuv420p[v2]; \
    [3:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=2.22,setpts=PTS-STARTPTS,format=yuv420p[v3]; \
    [4:v]setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=duration=5.24,setpts=PTS-STARTPTS,format=yuv420p[v4]; \
    [5:v]trim=start=0.00:end=24.42,setpts=N/(30*TB),setsar=1,format=yuv420p[v5]; \
    [6:v]scale=1620:2880:force_original_aspect_ratio=increase,crop=1620:2880,zoompan=z='min(1.0+0.0011*on,1.14)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=114:s=1080x1920:fps=30,setpts=N/(30*TB),setsar=1,format=yuv420p[v6]; \
    [7:v]trim=start=4.0:duration=3.68,setpts=N/(30*TB),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,format=yuv420p[v7]; \
    [5:v]trim=start=24.42:end=28.897,setpts=N/(30*TB),setsar=1,format=yuv420p[v8]; \
    [v0][v1][v2][v3][v4][v5][v6][v7][v8]concat=n=9:v=1:a=0,setpts=N/(30*TB)[base]; \
    [8:v]setpts=N/(30*TB),format=rgba[ov]; \
    [base][ov]overlay=0:0:shortest=1:format=auto,format=yuv420p[vout] \
  " \
  -map "[vout]" -map 9:a \
  -r 30 \
  -c:v libx264 -profile:v high -level 4.0 -crf 21 -maxrate 5000k -bufsize 10000k -g 60 -bf 2 \
  -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 \
  -shortest -movflags +faststart \
  "$OUT"

echo "[ASSEMBLE V12.4 ZERO-STUTTER OK] $OUT"
