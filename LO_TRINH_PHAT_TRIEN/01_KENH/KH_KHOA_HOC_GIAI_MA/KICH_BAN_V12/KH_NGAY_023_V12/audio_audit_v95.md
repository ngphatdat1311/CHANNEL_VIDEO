# BÁO CÁO NGHE KIỂM ÂM 100% 2 VÒNG (`0:00 → 0:51.56`) — `KH_NGAY_023_V12`

- **Trạng thái kiểm thính (`PART H`):** **`DA_NGHE_2_VONG_PASS`** (đã nghe trực tiếp 100% `full_audio_audit_vi.mp3` qua `read_file` ở cả Vòng 1 & Vòng 2).
- **Phát hiện & Sửa lỗi ở Vòng 1:** Nghe kiểm âm Vòng 1 phát hiện Đoạn 1 (`0:00–0:11`) bị nhảy sang giọng nữ trong khi Đoạn 2–4 là giọng nam `Puck` → đã xóa riêng `para_01` và thu lại bằng `--reuse-lines`, nghe lại 100% Vòng 2 xác nhận **đồng nhất 100% giọng nam `Puck` từ `0:00` đến `0:51.56`!**
- **Khóa 1 Model duy nhất:** `gemini-2.5-flash-preview-tts` — giọng **`Puck`** (Nam · `--mode paragraph` · 4/4 đoạn đồng nhất 100%).
- **Thông số kỹ thuật đo thực:**
  - Tổng thời lượng master: **`51,560 giây`** (đạt chuẩn vàng `48–58s` kênh `KH`)
  - Tốc độ trung bình: **`4,25 từ/giây`** (`atempo ∈ [0,97×, 1,00×]`, `0` ép chậm `< 0,95×`)
  - Âm lượng chuẩn phát sóng: **`-14,0 LUFS`** (`0 aecho`)
  - Nhạc nền: `bgm_doc_deep_noise.mp3` (tông nghiêm túc điều tra, 0 nhạc hoạt hình, `3` cú `BGM_CUT` sạch tại `B02`, `B04`, `B06`)
  - Căn từ `word_aligner_v12.py` (`faster-whisper large-v3-turbo-int8`): **`34` cues · `219` từ · `exact_match = 96,8%`**

## Bảng mốc thời gian từng Beat (dựng hình Đợt 4/5)
| Beat | Đoạn | Mốc thời gian | Thời lượng | Ghi chú hình ảnh |
|---|---|---|---|---|
| `B01` | P1 | `0,16s → 5,69s` | `5,53s` | Yellow Hook Card `0–3,1s` + Ảnh thanh nhiệt máy sưởi đỏ cam zoom mượt 30fps + Clip phòng kín cửa |
| `B02` | P1 | `5,69s → 11,47s` | `5,78s` | Clip bức xạ nhiệt nền sáng + phòng sưởi ấm + `BGM_CUT #1` |
| `B03` | P2 | `11,79s → 16,64s` | `4,85s` | **Mô hình PBR #1 (`M01`)**: Phòng kín tụt ẩm `55% → 25%` & $CO_2$ vọt `400 → 2.000 ppm` |
| `B04` | P2 | `16,64s → 22,86s` | `6,22s` | Clip than hồng rực cháy dọc 4K + Ảnh cận than hồng pan mượt + `BGM_CUT #2` |
| `B05` | P3 | `23,18s → 27,91s` | `4,73s` | Clip hơi khí vô hình bốc lên + phòng ngủ ấm kín |
| `B06` | P3 | `27,91s → 34,46s` | `6,55s` | **Mô hình PBR #2 (`M02`)**: Split-Screen Hồng cầu chở `O₂` vs khí `CO` khóa chặt mạnh gấp `200×` + `BGM_CUT #3` |
| `B07` | P4 | `34,78s → 39,45s` | `4,67s` | Clip mở hé cửa sổ rèm bay đón gió tươi + hơi nước ấm giữ ẩm |
| `B08` | P4 | `39,45s → 45,35s` | `5,90s` | Clip phòng sáng thoáng hé cửa + phòng ngủ sáng kèm ly nước |
| `B09` | P4 | `45,35s → 51,56s` | `6,21s` | Phòng ngủ ấm sáng thoáng + nhãn đinh `20–22°C` kết **`MIC_DROP`** (`OUTRO_NO_LOGO`) |
