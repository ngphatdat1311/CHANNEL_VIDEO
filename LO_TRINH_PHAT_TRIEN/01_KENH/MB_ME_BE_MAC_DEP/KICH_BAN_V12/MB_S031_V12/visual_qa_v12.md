# BÁO CÁO VISUAL QA 2 VÒNG — MB_S031_V12 (CHUẨN V12.2 / V12.3 / V12.4)

- **Trạng thái kiểm mắt:** **`DA_KIEM_PASS`** (Đã soi trực tiếp 3 khung Vòng 1 + 2 khung Vòng 2 của `MODEL_01_3LAYER_FABRIC` và 15 khung toàn tuyến `visual_qa_15frames.jpg` + `frame01_r2.jpg` qua `read_file`).
- **Điểm chuẩn thị trường YouTube (thang trung thực V12.0):** **`8,7/10`** (mạnh, sạch sẽ, tự nhiên, đồng nhất ánh sáng *Sunlit Kinfolk*, 0 dấu vết AI).

## Các điểm đã tinh chỉnh trong Visual QA Vòng 2
1. **Sửa mũi tên gió lạnh đè chữ trong `MODEL_01_3LAYER_FABRIC`:** Đẩy tiêu đề `GIÓ LẠNH TRƯỢT RA NGOÀI` lên `y=366`, khóa dải mũi tên gọn trong `y=416..448` và chỉ hiện mượt khi Lớp 3 xuất hiện (`p3 > 0.02`).
2. **Làm sạch nhãn `Thấm ẩm khô lưng ✓` ở Lớp 1 Cotton:** Thêm nền kem bán trong `rgba(255,253,249,0.92)` căn giữa ngang hàng với Lớp 2 và Lớp 3 để giọt hơi ẩm bay lên không cắt ngang chữ.
3. **Đẩy Thẻ Hook Vàng `#FFD60A` (`0–3,1s`) lên vùng trời thoáng (`cy = 0.135*H`):** Tránh che đỉnh mũ len của bé ở cảnh mở đầu `0,8s`, đọc cực rõ trong `0,2s` trên điện thoại.

## Kiểm định kỹ thuật Zero-Jitter V12.3 / V12.4
- `MODEL_01_3LAYER_FABRIC` (`9,00s` · `270` frames @ `30fps`): render đồng bộ `canvas.toDataURL` qua `render_parallel_v12.mjs`, nền giấy linen supersampled `2×`, chữ khóa cố định tọa độ (`Fixed-Anchor`), `0` shadowBlur, `0` nền tối AI, `0` HUD pill.
- `8` clip quay thật 4K & `6` ảnh thật `2K–3,5K`: đồng bộ `30fps` 1:1 (`select='not(mod(n,2))',setpts=N/(30*TB)` cho 50fps, `setpts=N/(30*TB)` cho 24/25fps), ảnh chuyển động bằng `PIL.Image.transform(AFFINE, BICUBIC)` 64-bit sub-pixel (0 `zoompan` FFmpeg, 0 `fps=30` lặp khung).
