# BÁO CÁO VISUAL QA 2 VÒNG (CHUẨN THỊ TRƯỜNG V12.3) — `KH_NGAY_023_V12`

- **Trạng thái kiểm định mắt thật (`PART H`):** **`DA_SOI_2_VONG_PASS`** (đã soi trực tiếp `6` khung hình Vòng 1 và `6` khung hình Vòng 2 qua `read_file`).
- **Điểm đánh giá chuẩn thị trường YouTube V12.0:** **`8,6/10`** (Vòng 1: `7,9/10` → Vòng 2 sau tinh chỉnh: **`8,6/10`**).
- **Tuân thủ V12.2–V12.3:** `0` nền tối xanh navy AI (`#09101E/#0D1B2A`), `0` neon `shadowBlur`, `0` thẻ HUD Pill (`• ...`), `0` số chạy rung đơn vị, `100%` `window.renderFrame(tSec)` đồng bộ.

## 1. Vòng 1 (`qa_r1_sheet.jpg` — Phát hiện & Sửa 3 điểm)
1. **Nhãn `CỬA ĐÓNG KÍN` trong `M01`:** Vòng 1 hộp đỏ hơi hẹp (`146px`) làm chữ sát mép → **Đã sửa ở Vòng 2:** mở rộng lên `186px` thoáng rõ và tăng bán kính 2 đồng hồ cơ lên `R=195`, đẩy vạch số vào trong `R-62`.
2. **Quỹ đạo bay vào của phân tử `CO` trong `M02` (`0,6s`):** Vòng 1 phân tử `CO` bay ngang từ hai bên chạm nhẹ chữ `MẠNH GẤP 200×` và mép trái thẻ → **Đã sửa ở Vòng 2:** đổi quỹ đạo đáp thẳng đứng gọn trong cột hồng cầu (`sy = ty - 64*(1-pLock)`), hoàn toàn không đè chữ hay viền.
3. **Vị trí phân tử `O₂` bị đánh bật ở `M02`:** Dời gọn xuống góc dưới-phải hồng cầu (`rbc2X+126, rbc2Y+132`), tách biệt hoàn toàn với cột chữ bên phải.

## 2. Vòng 2 (`qa_r2_sheet.jpg` — Duyệt xuất Đợt 5/5)
- **`M01` (`B03 · 4,85s`):** Mặt cắt phòng ngủ đóng kín cửa + máy sưởi điện tỏa nhiệt đối lưu + bọt khí `CO₂` tích tụ dưới trần + 2 đồng hồ cơ đồng bộ (`55% → 25% KHÔ!` & `400 ppm → > 2.000`), sạch 0 lỗi đè chữ (`8,6/10`).
- **`M02` (`B06 · 6,55s`):** Split-Screen đối chiếu hồng cầu 3D chở `4 O₂` (`100% OXY LÊN NÃO`) vs `4 CO` khóa ổ khóa cơ khí mạnh gấp `200×` đẩy bật `O₂`, xem tắt tiếng vẫn hiểu tức thì (`8,6/10`).
