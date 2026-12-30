# BÁO CÁO VISUAL QA 2 VÒNG (CHUẨN THỊ TRƯỜNG V12.3) — `KH_NGAY_022_V12`

- **Trạng thái kiểm định mắt thật (`PART H`):** **`DA_SOI_2_VONG_PASS`** (đã soi trực tiếp `9` khung hình Vòng 1 và `9` khung hình Vòng 2 qua `read_file`).
- **Điểm đánh giá chuẩn thị trường YouTube V12.0 (thang thực tế `8.0` đạt xuất · `8.5` tốt · `9.0+` xuất sắc):** **`8,5/10`** (Vòng 1: `7,8/10` → Vòng 2 sau tinh chỉnh: **`8,5/10`**).
- **Tuân thủ V12.2–V12.3:** `0` nền tối xanh navy AI (`#09101E/#0D1B2A`), `0` neon `shadowBlur`, `0` thẻ HUD Pill (`• ...`), `0` số chạy rung đơn vị, `100%` preload ảnh + font vào RAM trước khi gán `window.renderFrame(tSec)` đồng bộ.

## 1. Vòng 1 (`qa_r1_sheet.jpg` — Phát hiện & Sửa 3 điểm)
1. **Góc xoay tay nắm cửa thật (`M01`):** Vòng 1 xoay `-0,42 rad` làm đầu tay nắm lệch xuống dưới so với đầu ngón tay và các điện tích `+` bị nổi lệch khỏi bề mặt đồng → **Đã sửa ở Vòng 2:** xoay `+0,46 rad` căn ngang thẳng hàng **tip-to-tip** với đầu ngón tay, đặt điện tích `+` bám đúng thân đồng thật, tăng tương phản tia hồ quang xanh lam-trắng trên nền giấy sáng `#F4F6F8` và phóng đồng hồ đo điện áp cơ lên `R=215`.
2. **Vùng crop ảnh hạt gạo (`M02`):** Vòng 1 để ảnh gốc có nửa trái là nền đá đen làm khung tròn mất cân đối → **Đã sửa ở Vòng 2:** crop đúng nửa phải ảnh `photo_04_rice_grains_macro.jpg` để hình tròn hiển thị **100% hạt gạo trắng sắc nét**, nới 2 khối so sánh (`p1H=515`, `p2H=490`) cân đối khung dọc `9:16`.
3. **Khoảng cách chữ phụ đề (`OVR`):** Vòng 1 `spaceW=14` làm viền đen `14px` giữa các chữ hơi sát nhau → **Đã sửa ở Vòng 2:** nới `spaceW=24`, cỡ chữ `56px` tách bạch từng chữ, từ đang nói bật sáng vàng `#FFD60A` (`stripAlpha=0`, 0 khung hộp).

## 2. Vòng 2 (`qa_r2_sheet.jpg` — Duyệt xuất Đợt 5/5)
- **`M01` (`B05 · 5,33s`):** Đầu ngón tay tiến vào tay nắm đồng thật `rembg` tới khe `3 mm`, tia hồ quang bật sáng đồng bộ kim đồng hồ cơ `3.000 V → 10.000 V`, chữ rõ nét trên màn hình điện thoại (`8,6/10`).
- **`M02` (`B06 · 4,82s`):** So sánh trực diện 1 xung tĩnh điện `~10 mJ / 0,0000001 giây` (hạt gạo) vs sóng sin điện lưới `220 V 50 Hz` liên tục (`8,5/10`).
- **`OVR` (`0:00 → 48,25s`):** Thẻ Hook vàng `#FFD60A` `0–3,1s`, nhãn ngữ cảnh cố định sạch, phụ đề 1 dòng `3–5` từ/cue căn chuẩn vùng an toàn `y=1495` (`8,5/10`).
