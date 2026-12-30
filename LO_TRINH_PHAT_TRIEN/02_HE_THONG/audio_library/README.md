# THƯ VIỆN NHẠC NỀN (BGM) & FOLEY MIỄN BẢN QUYỀN — CHUẨN V10.0

- `bgm/`: Nhạc nền miễn phí (ưu tiên **YouTube Audio Library — No Attribution Required**, **Incompetech CC BY 4.0**, **Pixabay Non-ContentID**).
- `foley/`: Tiếng động đời thật thu âm chuẩn **CC0 / Public Domain** (màn trập máy ảnh, xé giấy, nước sôi, mưa gió, giao thông, mở cửa, gõ phím...).
- `manifest.json`: Sổ cái bản quyền tự động kiểm bởi `copyright_audit_v10.py`.

Đăng ký file mới (tự chuẩn hóa 48 kHz stereo):
```bash
python3 02_HE_THONG/tools/audio_library_v10.py --register bgm --file /path/to/track.mp3 \
  --id bgm_curious_01 --mood curious_upbeat --author "YouTube Audio Library" \
  --license "YouTube Audio Library (No Attribution)" --tier TIER_1_SAFE --url "https://studio.youtube.com/"
```
