# BÁO CÁO VISUAL QA 2 VÒNG (CHUẨN THỊ TRƯỜNG V12.4) — `KH_NGAY_024_V12`

- **Trạng thái kiểm định mắt thật (`PART H`):** **`DA_SOI_2_VONG_PASS`** (đã soi trực tiếp `6` khung hình Vòng 1 và `6` khung hình Vòng 2 qua `read_file`).
- **Điểm đánh giá chuẩn thị trường YouTube V12.0:** **`8,6/10`** (Vòng 1: `8,0/10` → Vòng 2 sau tinh chỉnh: **`8,6/10`**).
- **Tuân thủ V12.2–V12.4:** `0` nền tối xanh navy AI (`#09101E/#0D1B2A`), `0` neon `shadowBlur`, `0` thẻ HUD Pill (`• ...`), `0` số chạy rung đơn vị, `100%` `window.renderFrame(tSec)` đồng bộ.

## 1. Vòng 1 (`qa_r1_sheet.jpg` — Phát hiện & Sửa 2 điểm)
1. **Hạt `H₂O` chạm mép hộp `LÕI NÓNG ~85°C` trong `M01` (`4,6s`):** Đã nâng thứ tự vẽ hộp `LÕI NÓNG ~85°C` lên lớp trên cùng kèm viền trắng `2,5px` và đẩy điểm xuất phát `H₂O` ra `rPos=115` → chữ không bao giờ bị che.
2. **Dòng kết luận đáy thẻ `M02` sát mép trái/phải:** Đã thu gọn cỡ chữ từ `32px → 27px` cho lề thoáng cân đối và bổ sung dòng dẫn `↑ Hơi ẩm bốc sạch tức thì ở 185°C ↑` trên lớp bọt hơi bay lên.

## 2. Vòng 2 (`qa_r2_sheet.jpg` — Duyệt xuất Đợt 5/5)
- **`M01` (`B03 · 5,23s`):** Mặt cắt cuốn nem rán nhân thịt-mộc nhĩ-cà rốt + `8` giọt `H₂O` đẩy ngược ra viền vỏ xanh thấm ẩm + đồng hồ cơ `GIÒN RỤM → ỈU MỀM!` đồng bộ (`8,6/10`).
- **`M02` (`B06 · 7,17s`):** Leo thang 3 bước (`155°C` → `10 PHÚT` → `185°C · 60s`) + mặt cắt vi mô mạng tinh bột khóa khô thành vỏ kính giòn rụm, xem tắt tiếng vẫn hiểu 100% (`8,6/10`).
