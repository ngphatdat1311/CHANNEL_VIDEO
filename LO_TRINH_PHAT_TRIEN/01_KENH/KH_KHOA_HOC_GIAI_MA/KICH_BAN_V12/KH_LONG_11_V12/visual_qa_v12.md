# VISUAL QA REPORT V12.0 — `KH_LONG_11_V12`

- **Tập:** `KH_LONG_11_V12` — *4 bí mật khoa học trong bếp Việt: sai 1 độ là hỏng món!* (`16:9` · `1920×1080` · Kênh `KH`)
- **File nguồn PBR Canvas:** [scenes_pbr_v12.html](file:///run/media/nguyendat/UBUNTU%2024_0/LO_TRINH_PHAT_TRIEN/01_KENH/KH_KHOA_HOC_GIAI_MA/KICH_BAN_V10/KH_LONG_11_V12/scenes_pbr_v12.html)
- **Trạng thái kiểm định thị giác (`PART H`):** `DA_XEM_100%_2_VONG_THUC_TE` (16 ảnh Full HD `1920×1080` / 4 Contact Sheets mỗi vòng, soi trực tiếp qua `read_file`)

## 1. Danh Sách 13 Cảnh Studio Photoreal PBR & Editorial (`1920×1080`)
1. `S01` (`B02`, `7.58s`): Bản đồ Ẩm thực Khoa học 3 Miền Việt Nam (Hà Nội · Tây Nguyên · Phú Quốc + QĐ. Hoàng Sa & Trường Sa).
2. `M01` (`B08–B09`, `21.23s`): X-Ray Cắt Lớp Nồi Phở (`100°C` đối lưu xoáy đục sữa vs `88°C` lăn tăn trong veo) + Kính lúp `1.85×` soi vi giọt mỡ bọc protein tán xạ ánh sáng.
3. `S02` (`B10`, `13.85s`): Before/After Slider ảnh thật Phở Việt (`85–90°C`) vs Ramen Tonkotsu (`100°C`).
4. `M02` (`B12–B13`, `27.81s`): X-Ray Thủy Phân `Collagen` → `Gelatin` ở `85–90°C` (xương ống cắt lớp + đồng hồ nhiệt PBR + chuỗi xoắn ba 3D tháo xoắn + thìa inox sánh nhẹ).
5. `M04` (`B22–B24`, `40.61s`): X-Ray Vi Mô `25% NaCl` (Áp suất thẩm thấu làm teo vi khuẩn thối + Kéo sinh học `Enzym Protease` cắt `Protein → Axit Glutamic` + Biểu đồ 12 tháng `TCVN 5107`).
6. `M03` (`B26–B27`, `25.95s`): X-Ray Mặt Cắt Thùng Gỗ Bời Lời Phú Quốc 4 tầng + Hoạt ảnh kéo rút tuần hoàn nước bổi hổ phách.
7. `M05` (`B34–B36`, `42.70s`): X-Ray Phân Tử Diệp Lục `Chlorophyll (Mg²⁺)` → `Pheophytin` nâu úa + Cảnh báo đỏ an toàn thực phẩm (`✕ Thả pin cực độc` vs `✓ Cách chuẩn khoa học`).
8. `M06` (`B39–B40`, `28.07s`): X-Ray Tinh Bột `Amylose` (Gạo tẻ 20–25%) vs `Amylopectin` (Gạo nếp ~98–100%) + Hoạt ảnh Hồ hóa `65–72°C`.
9. `M07` (`B46–B47`, `31.84s`): X-Ray Mặt Cắt Dọc Phin Nhôm Việt Nam (3 tầng chiết xuất + Thang nhiệt SCA `90–96°C` / chuẩn VN `92–94°C` vs `100°C`).
10. `M07B` (`B49`, `15.64s`): X-Ray Zoom Vi Mô Xả Khí `CO₂` (Blooming 45 giây — Đổ ào channeling vs Ủ `20 ml` 45s thấm đều).
11. `S04` (`B50`, `8.95s`): Material Battle Phin Nhôm (ảnh tách nền thật) vs Phin Inox 304 PBR.
12. `M08` (`B51–B52`, `27.74s`): Bảng Độ Dẫn Nhiệt (`Nhôm ~205` vs `Inox ~16 W/m·K`, gấp `~13×`) + Đồ thị tụt nhiệt (`Phin nguội < 82°C` vs `Phin đã tráng 92–94°C`).
13. `S05` (`B56`, `18.67s`): Split-Debate 2 phe bữa sáng (`Phe Phin 92°C` vs `Phe Phở 88°C`) → End-Card Binge-Session `OUTRO_NO_LOGO` dẫn sang `KH_LONG_10`.

## 2. Nhật Ký Sửa Lỗi Thực Tế Qua 2 Vòng Soi `read_file`
- **Vòng 1 (`r1_sheet1..4.jpg`):** Bắt được **8 lỗi dàn trang/đọc chữ thực tế**:
  1. `S01`: Thẻ Tây Nguyên hơi đè chữ `QĐ. Hoàng Sa (VN)` → dịch thẻ lên `y=255` & tinh chỉnh vị trí quần đảo thoáng 100%.
  2. `M01`: Kính lúp `1.85×` che một phần hộp `100°C` & nhãn hơi sát mép kính → căn kính lúp vào chính giữa nồi trái (`lx=405, lr=192`), thu gọn badge vừa khít.
  3. `M02`: Nhãn đỏ `NHIỆT 88°C THÁO XOẮN` hơi tràn khung `230px` → nới khung lên `310px`.
  4. `M03`: Dòng mô tả Tầng 1 rớt từ `hư` cuối dòng → tinh gọn câu ngắt dòng đẹp.
  5. `M05` (Pha 3): Chữ vàng `PIN (Zn/Pb/Cd/Hg)` bị vòng cấm đỏ đè lên khó đọc → nâng cấp pin AA PBR 3 tầng kim loại + đặt badge `PIN ĐỘC (Zn · Pb · Cd · Hg)` sạch ở ngay dưới vòng cấm.
  6. `M06`: Dòng bullet 2 hộp `Gạo nếp` sát mép phải → hạ font `20px` + rút gọn câu, tạo lề phải thoáng.
  7. `M07`: Nhãn thang nhiệt (`100°C · ĐẮNG KHÉT`, `92–94°C · CHUẨN PHIN`) bị 3 thẻ bên phải cắt mép → dịch phin (`cx=365`) & thanh nhiệt (`tx=655`) sang trái, thoáng 100%.
  8. `S05`: Pill `PHE TÔ PHỞ NƯỚC TRONG` hơi khít chữ & mép trên trái cutout phở thô → mở rộng pill `440px` + lồng ảnh thật `u_pho_01.jpg` trong khung tròn viền xanh sạch sẽ.
- **Vòng 2 (`r2_sheet1..4.jpg`):** Soi lại đủ 16/16 khung hình qua `read_file` → **8/8 lỗi đã xử lý triệt để (`0` đè chữ, `0` nền dark-navy AI, `0` HUD Pill, `0` lỗi JS)**.
