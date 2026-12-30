# BÁO CÁO VISUAL QA 2 VÒNG — `KH_LONG_12_V12` (ĐỢT 4/5)

- **Tập:** `KH_LONG_12_V12` (*7 bẫy vật lý vô hình trên đường phố Việt Nam bạn gặp mỗi ngày*)
- **Độ phân giải / Tỉ lệ:** `1920×1080` (`16:9` Landscape) · Archetype `#4 · Visual Detective Board`
- **Tệp nguồn:** `pbr_engine.js` + `scenes_pbr_v12.html` (`window.renderFrame(tSec)` đồng bộ 100%, không dùng `requestAnimationFrame`, không dùng CDN ngoài)
- **Trạng thái kiểm định mắt thật (PART H):** `DA_SOI_2_VONG_PASS` (`12` khung mẫu Full-HD soi qua 3 contact sheet 2×2 ở cả Vòng 1 và Vòng 2)

---

## 1. Danh mục 14 Cảnh Đồ Họa Biên Tập Sáng (`#F5F3EC`)

- **Bảng màu & vật liệu V12.4:** Nền giấy biên tập ấm `#F5F3EC` + lưới kỹ thuật mờ `48px`; **0%** nền tối AI `#0a1020`, **0%** glow neon `shadowBlur`, **0%** HUD pill, **0%** số nhảy rung; vật liệu PBR kim loại phay xước, cao su lưu hóa, đĩa phanh gang nóng đỏ, đường ống thủy lực và nước xanh cobalt.
- **5 Thẻ Chương (`TC1–TC5`, `2.5s`):** Chuyển chương sạch gọn (`CHƯƠNG 01` → `CHƯƠNG 04` + `TỔNG KẾT`).
- **8 Mô Hình PBR X-Ray (`M01–M08`):**
  1. **`M01` (`B04–B05`, `22.97s`):** Visual Detective Board — Bản đồ 7 thẻ hồ sơ nối dây đỏ, đóng dấu nổi bật 3 thói quen hay hiểu ngược (`#01`, `#05`, `#06`).
  2. **`M02` (`B14–B16`, `35.03s`):** Mặt cắt lốp quay nâng bổng trên nêm nước Hydroplaning + công thức NASA Walter Horne (`V ≈ 15,5 × √P`, ghim đỏ `32 PSI → 85–90 km/h`).
  3. **`M03` (`B20–B22`, `35.81s`):** Sơ đồ mặt bằng xe container `16m` + 4 vùng điểm mù (`4–6m` trước, `30–60m` sau, hông trái, hành lang tử thần hông phải `15m` + cung cúp góc bánh sau) + mặt cắt tầm nhìn ghế lái `2,6m`.
  4. **`M04` (`B26–B28`, `34.89s`):** Mô phỏng đường dòng CFD hầm gió + sóng đẩy mũi xe tải `4m` + vùng tụt áp suất tĩnh khe hở & lực hút Bernoulli kéo xe máy vào gầm + cột so sánh `P CAO` vs `P TỤT!`.
  5. **`M05` (`B32–B34`, `33.52s`):** So sánh mặt cắt lốp đủ hơi (`32 PSI`) vs lốp non (`22 PSI`, uốn gập liên tục `~1.000 lần/phút`) + nhiệt kế lõi leo lên `>120°C` tách lớp keo & bố thép.
  6. **`M06` (`B38–B40`, `38.48s`):** Hệ phanh thủy lực từ bàn đạp hụt sàn → xi-lanh tổng → ống dầu sinh bọt khí nén bẹp → pít-tông kẹp phanh & đĩa phanh nóng đỏ `480°C` + biểu đồ điểm sôi dầu DOT 3/4 tụt `230°C → 140–155°C`.
  7. **`M07` (`B46–B48`, `33.05s`):** Mặt cắt đôi động cơ xi-lanh: nén khí–xăng `10:1` êm ru vs nước ngập không nén được làm cong tay biên thép chữ S.
  8. **`M08` (`B51–B53`, `28.85s`):** Bảng tổng kết 7 Quy Tắc 3 Giây Sinh Tồn mở tuần tự khớp đúng nhịp đếm `1 → 7` của lời đọc.
- **`OUTRO_END_SCREEN` (`B56`, `10.54s`, `OUTRO_NO_LOGO`):** Nền giấy sáng không chèn logo kênh, 2 khung trống chuẩn `16:9` cho YouTube End-Screen + cầu nối sang tập tiếp theo (*Vật lý trong ngôi nhà của bạn — giảm nửa hóa đơn điện*).

---

## 2. Nhật Ký Sửa Lỗi Qua 2 Vòng Soi Khung Hình

### Vòng 1 (Phát hiện 11 lỗi bố cục bằng mắt thật)
1. Tiêu đề chính và phụ đề góc phải bị chồng chữ ở `M03`, `M05`, `M07`, `M08`.
2. `M02`: Công thức hiển thị `6,35 × √P` chưa khớp hệ đơn vị `PSI → km/h` của đồ thị (`15,5 × √P`); hai hộp ghi chú bên trái bị tràn nhẹ 1 dòng/chữ ở mép.
3. `M03`: Nhãn `KHUẤT 4–6m` chạm đường tia nhìn nét đứt; `drawTextWrap` chưa tách đoạn theo `\n` ở hộp Quy Tắc Vàng.
4. `M04`: Nhãn `ΔP HÚT NGANG` chạm mép cột `P CAO`; nhãn `KHE HỞ HẸP` và `LỰC HÚT BERNOULLI` đè lên đường dòng khí.
5. `M05`: Hộp `TÁCH LỚP KEO & BỐ THÉP!` chạm nhẹ đỉnh đỏ của lốp non bên phải.
6. `M06`: Nhãn bọt khí sát mép kẹp phanh; nhãn `ĐĨA PHANH 480°C` bị đĩa phanh che khuất; dòng ghi chú dưới biểu đồ điểm sôi tràn mép phải khung.
7. `M07`: Nhãn `NƯỚC KHÔNG NÉN ĐƯỢC!` hơi tràn bề ngang lòng xi-lanh; 2 hộp ghi chú dưới tràn 1 dòng ở cạnh đáy.
8. `TC1/TC3`: Số chương watermark bên trái hơi sát thanh dọc màu.

### Vòng 2 (Đã sửa triệt để & soi lại 100% — `PASS`)
- Đưa phụ đề góc phải lên cùng dòng kicker phía trên (`y=56`) → **0%** chồng tiêu đề trên toàn bộ `M01–M08`.
- Nâng cấp `drawTextWrap` hỗ trợ ngắt đoạn `\n` + thêm `drawLabelPill` nền giấy mờ bảo vệ chữ trên mọi đường dòng CFD/tầm nhìn.
- Sửa hằng số công thức `M02` thành `V ≈ 15,5 × √P` đồng nhất tuyệt đối với mốc `32 PSI → 85–90 km/h`, mở rộng hộp ghi chú ở `M02`, `M05`, `M06`, `M07`, tách rộng cột `P CAO` / `P TỤT!` ở `M04`, ngắt 2 dòng `NƯỚC KHÔNG / NÉN ĐƯỢC!` gọn trong xi-lanh `M07`, nới khoảng thoáng số chương ở `TC1–TC5`.
- Soi lại toàn bộ 3 contact sheet Vòng 2 (`12/12` khung mẫu): **0 lỗi tràn chữ, 0 chồng hình, chữ tiếng Việt có dấu sắc nét 100%, sẵn sàng render Master ở Đợt 5/5.**
