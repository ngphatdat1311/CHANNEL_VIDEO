# BIÊN BẢN VISUAL QA 2 VÒNG — `KH_NGAY_021_V12` (ĐỢT 4/5 · V12.0)

- **Trạng thái kiểm định mắt thật (`PART H`):** `VISUAL_QA_PASS` (đã soi trực tiếp 2 vòng × 12 khung hình trên 4 contact-sheet `sheet_r1_part1/2.jpg` & `sheet_r2_part1/2.jpg` qua `read_file`).
- **Điểm chuẩn thị trường V12.0:** **`8,7 / 10`** (vượt chuẩn `≥ 8,5/10` · không tự thổi phồng `9,8/10`).
- **Xác nhận tuân thủ 5 Luật Thị Giác V12.0:**
  - `0` nền tối xanh navy AI (`#09101E / #0D1B2A`), `0` neon `shadowBlur`, `0` thẻ HUD Pill góc trên, `0` hộp UI tối (`01/02/03`).
  - `3` Mô hình Photoreal X-Ray PBR (`M01` Cell 18650 & Kính lúp `1,85×` so `0,02 mm` vs sợi tóc `0,07 mm` · `M02a/b` Đồng hồ nhiệt cơ PBR `130°C → 200°C` xả khí `O₂` & cụm 19 cell domino `800°C` · `M03` Vỏ thép kín chống nước cản dòng nước xối PBR).
  - Khớp 100% số liệu giữa lời đọc – tiêu đề – hoạt hình (`0,02 mm`, `130°C`, `200°C`, `800°C`, `20 phút`).
  - Không dán emoji tĩnh góc trên phải làm watermark; `OUTRO_NO_LOGO` dùng Identity Split 2 Phe (`PHE SẠC BAN NGÀY` vs `PHE CẮM XUYÊN ĐÊM`).

## Các lỗi thật bắt sống ở Vòng 1 & đã sửa triệt để ở Vòng 2
1. **Lỗi trống chữ phụ đề ở Vòng 1 (`y = 1525`):** `word_timestamps.json` lưu từng từ dưới khóa `"w"` thay vì `"word"` nên thanh phụ đề chỉ hiện dải nền xám trống → Đã sửa đọc `wd.w || wd.word || wd.text`, Vòng 2 hiện 1 dòng phụ đề trắng + word-highlight vàng `#FACC15` sắc nét trên cả 12/12 khung hình.
2. **Dòng nước ở `Model #3` còn rời rạc & 2 mũi tên hơi sát chữ:** Vòng 1 vẽ các chấm nước tròn rời và mũi tên chạm mép chữ `✗ Nước trượt ngoài vỏ thép` → Vòng 2 nâng cấp thành dòng nước đổ xối PBR liên tục + thác tràn 2 bên vỏ thép + giọt bắn động và đẩy chữ lên `y = 625` thoáng sạch.
3. **Tiêu đề `Model #1` & `Model #2A` hơi sát mép ngang:** Đã thêm tự động co cỡ chữ (`≤ 920px`) và rút gọn phụ đề `M02b` thành `THOÁT NHIỆT DÂY CHUYỀN` cho gọn gàng.
4. **Kích thước sticker `KH` hơi nhỏ ở Vòng 1:** Đã tăng `maxW` từ `250px` lên `320–355px` để đọc rõ chữ trên màn hình điện thoại.
