# AUDIO 5-POINT EAR AUDIT — `LK_LONG_01` (V12.4)

- **Model TTS:** `100%` Single-Model `gemini-3.1-flash-tts-preview` (`Puck`, giọng nam miền Bắc, `1.00×`, `--mode paragraph`, `0 aecho`)
- **Thời lượng master:** `719.27s` (`11 phút 59 giây`) · **Tốc độ tự nhiên:** `4.26 w/s` (chuẩn Gold Zone `4.00–4.65 w/s`!)
- **Âm lượng chuẩn Broadcast:** `-14.0 LUFS` / `-1.5 dBFS` (`2pass_linear`, `bgm_tech_cipher.mp3` Kevin MacLeod CC BY 4.0 + 4 BGM drop-out + 15 Foley hits)
- **Kiểm định tai thật 100% (`0:00 → 11:59` qua `read_file`):**
  1. **Nghe lần 1 (4 đoạn `part1..4.mp3`):** 13/14 đoạn cực kỳ tự nhiên, giàu năng lượng, nhạc nền cân bằng sạch; phát hiện duy nhất đoạn `para_04` (`02:33–03:28`) lệch sang giọng miền Nam.
  2. **Sửa lỗi ngay tại chỗ:** Thu lại duy nhất `para_04` trên cùng model `gemini-3.1-flash-tts-preview` (`--reuse-lines`), nghe xác nhận lại `check_para04.mp3` qua `read_file` → **100% đồng nhất giọng nam miền Bắc từ 0:00 tới 11:59!**
  3. **Khớp phụ đề Soft CC:** `224` cues gọn sạch (đã gộp cue 1 từ đơn), `exact_match = 90.4%`.
- **Kết luận:** **PASS 100% — Sẵn sàng sang Đợt 4/5.**
