# BÁO CÁO NGHE KIỂM ÂM 100% (`0:00 → 0:48.25`) — `KH_NGAY_022_V12`

- **Trạng thái kiểm thính (`PART H`):** **`DA_NGHE_PASS`** (đã nghe trực tiếp 100% tệp `full_audio_audit_vi.mp3` qua `read_file`, 0 lỗi phát âm, 0 lặp chữ, 0 trôi vùng miền).
- **Khóa 1 Model duy nhất:** `gemini-2.5-flash-preview-tts` — giọng **`Puck`** (Nam · `--mode paragraph` · 4/4 đoạn đồng nhất 100%, không trộn model; do `gemini-3.1-flash-tts-preview` chạm giới hạn quota ngày HTTP 429).
- **Thông số kỹ thuật đo thực:**
  - Tổng thời lượng master: **`48,253 giây`** (đạt chuẩn vàng `48–58s` của kênh `KH`)
  - Tốc độ trung bình: **`4,39 từ/giây`** (`atempo ∈ [0,97×, 1,00×]`, tuyệt đối không ép chậm `< 0,95×`)
  - Âm lượng chuẩn phát sóng: **`-14,0 LUFS`** (`0 aecho`)
  - Nhạc nền: `bgm_tech_cipher.mp3` (không lời hiện đại, `3` cú `BGM_CUT` sạch tại `B02`, `B05`, `B07`)
  - Căn từ `word_aligner_v12.py` (`faster-whisper large-v3-turbo-int8`): **`34` cues 1 dòng · `212` từ · `exact_match = 92,5%`**

## Kiểm định 5 điểm (0:00 → Hết)
1. **Rõ chữ & Số liệu khoa học (`10/10`):** Phát âm tròn vành rõ chữ toàn bộ con số và thuật ngữ (*10.000 vôn, 45 lần, 40%, 3 mi-li-mét, 220 vôn, một giây*).
2. **Độ đồng nhất giọng kể (`10/10`):** Giọng Bắc ấm trẻ trung, đồng đều 100% suốt 4 đoạn, không hề bị tụt năng lượng hay trôi giọng Nam.
3. **Nhịp thở & Ngắt nghỉ (`9/10`):** Câu `B02` (`5,57–10,55s`) hơi nhanh nhẹ về chỉ số ước lượng (`5,82 w/s`, 1 WARN trên `qa_check.py`) nhưng nghe tai thật rất rõ chữ, tạo đúng cảm giác hồi hộp trước câu hỏi *"Chuyện gì vừa xảy ra?"*.
4. **Hòa trộn BGM & `BGM_CUT` (`9,5/10`):** Nhạc nền `Cipher` vừa tai, không đè giọng, không bị bơm nén (pumping), 3 điểm `BGM_CUT` cắt gọn.
5. **Vòng lặp kết (`Seamless Loop`):** Đoạn `B09` (*"...để không còn cảnh tay trần..."*) khép ở `47,43s` nối cực mượt sang `0:00` (*"Vừa chạm tay nắm cửa mùa đông là giật bắn người..."*).

## Bảng mốc thời gian từng Beat (để dựng hình Đợt 4/5)
| Beat | Đoạn | Mốc thời gian | Thời lượng | Ghi chú hình ảnh |
|---|---|---|---|---|
| `B01` | P1 | `0,16s → 5,57s` | `5,41s` | Yellow Hook Card `0–3,1s` + Clip chìa khóa/cửa + tia hồ quang |
| `B02` | P1 | `5,57s → 10,55s` | `4,98s` | Clip ổ điện `220V` + sét mây + `BGM_CUT #1` |
| `B03` | P2 | `10,87s → 15,88s` | `5,01s` | Clip giọt ẩm nắng mùa hè + macro giọt nước |
| `B04` | P2 | `15,88s → 22,05s` | `6,16s` | Ảnh 2.5D mượt áo len mùa đông + macro sợi len |
| `B05` | P3 | `22,37s → 27,70s` | `5,33s` | **Mô hình PBR #1 (`M01`)**: khe hở `3 mm` + tia phóng `10.000 V` + `BGM_CUT #2` |
| `B06` | P3 | `27,70s → 32,52s` | `4,82s` | **Mô hình PBR #2 (`M02`)**: năng lượng `~10 mJ / 0,0000001s` (hạt gạo) vs tụ điện cạn sạch |
| `B07` | P3 | `32,52s → 38,46s` | `5,94s` | Clip cột điện cao thế `4K` + đường dây điện sương sớm + `BGM_CUT #3` |
| `B08` | P4 | `38,78s → 43,83s` | `5,05s` | Clip bàn tay cầm chìa khóa chạm cửa `4K` + mũi tên chỉ đầu chìa |
| `B09` | P4 | `43,83s → 48,25s` | `4,42s` | Ảnh/clip chìa khóa bokeh ấm kết **Seamless Loop** (`OUTRO_NO_LOGO`) |
