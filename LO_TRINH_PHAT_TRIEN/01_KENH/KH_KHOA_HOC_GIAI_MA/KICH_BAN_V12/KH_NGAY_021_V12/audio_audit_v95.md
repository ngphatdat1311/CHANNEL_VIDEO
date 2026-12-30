# BIÊN BẢN KIỂM ÂM 100% (0:00 → 0:56,58) — `KH_NGAY_021_V12`

- **Trạng thái kiểm âm (`PART H`):** `DA_NGHE_PASS` (đã nghe trực tiếp 100% cả 2 vòng: vòng 1 bản phối gốc `full_audio_audit_vi.mp3` & vòng 2 bản phối đầy đủ SFX + Foley `full_audio_audit_v2.mp3` qua `read_file`).
- **Model khóa cứng (V12 Single-Model Lock):** `gemini-3.1-flash-tts-preview` (`Orus`, `--mode paragraph`, 4 đoạn liền mạch, **0 trộn model**).
- **Thông số đo thật:**
  - Tổng thời lượng: **`56,58s`** (nằm gọn trong vùng vàng `HARD_BLOCK` `48–58s` của kênh `KH`).
  - Tốc độ nói trung bình: **`4,17 từ/giây`** (`236` từ · `atempo ∈ [0,97, 1,04]` · **0 ép chậm `< 0,95`**).
  - Loudness (`ffmpeg ebur128`): **`I = -13,8 LUFS` · `LRA = 1,7 LU` · `True Peak = -1,5 dBFS`** (`0 aecho`, `0` boost chói `3,2 kHz`).
  - Nhạc nền: `bgm_tech_newer_wave.mp3` (*Newer Wave* — Kevin MacLeod, CC BY 4.0 · không lời, tông khoa học–kịch tính, mix `-16,0 dB` + sidechain nhẹ `1,65:1 / 360ms`, không pumping).
  - Lớp SFX & Foley: `18` cues `capcut_sfx_studio.py` + `5` điểm Foley CC0 thật (`foley_water_sizzle`, `foley_v12_circuit_spark_short`, `foley_clock_ticking`, `foley_v12_switch_click_hard`) + `3` cú `BGM_CUT` sạch (`5,77s`, `24,72s`, `38,25s`).
  - Word Alignment (`word_aligner_v12.py`): `faster-whisper small-int8` · `36` cues 1 dòng · `236` từ · `exact_match = 86,4%`.

## Kiểm tra 5 tiêu chí bằng tai thật
1. **Đồng nhất giọng Bắc `Orus` cả 4 đoạn:** `PASS` — không trôi giọng Nam, không nhảy cao độ giữa các đoạn.
2. **Phát âm thuật ngữ & con số:** `PASS` — *"pin lithium"*, *"pack pin"*, *"0,02 mi-li-mét"*, *"130 độ"*, *"200 độ"*, *"800 độ C"*, *"đô-mi-nô"*, *"thoát nhiệt dây chuyền"*, *"20 phút"* rõ từng âm tiết, không nuốt chữ, không lặp cụm.
3. **Nhịp dẫn dắt & cảm xúc:** `PASS` — đoạn Hook sắc gọn, chuyển nhịp mượt sang ELI5 que diêm, cao trào rõ tại mốc `200°C / 800°C`, kết câu Identity Split 2 phe tự nhiên.
4. **Cân bằng thoại – BGM – SFX – Foley:** `PASS` — nhạc không lời nghe rõ nét trên loa điện thoại, tiếng nước xèo, tia lửa đoản mạch, đồng hồ tích tắc và `BGM_CUT` ăn khớp lời thoại, không đè giọng.
5. **Kiểm định tự động `qa_check.py --audio-timing --srt --tts-srt`:** **`PASS (0 FAIL · 0 WARN)`** (đã chuẩn hóa sạch chữ số sang chữ tiếng Việt trong `tts_vi.srt`).
