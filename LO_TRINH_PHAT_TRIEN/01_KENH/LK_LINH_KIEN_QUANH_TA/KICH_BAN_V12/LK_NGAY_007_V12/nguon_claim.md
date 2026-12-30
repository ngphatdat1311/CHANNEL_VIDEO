# NGUỒN KIỂM CHỨNG, ĐỐI THỦ & PACKAGING LOCK — LK_NGAY_007 (V12.0 · Đợt 1/5)

- **Kênh:** `LK · Linh Kiện Quanh Ta` (`AFF · BUILD_AUDIENCE · links_enabled = false`)
- **Mã tập:** `LK_NGAY_007` · **Định dạng:** `SHORT 9:16` (`48–55s`, `205–220` từ)
- **Hệ sinh thái hình ảnh:** `SCIENCE_TECH` — Hands-On Hardware Teardown (`~75%` cảnh quay/ảnh phần cứng thật + `~25%` mô hình mặt cắt X-Ray PBR so sánh kích thước biến áp Silicon vs GaN + kính lúp quang học soi chip thật, 0 theme AI tối neon, 0 thẻ HUD pill)
- **Cấu trúc Edit xoay vòng (V12 Cooldown — xoay khác `#2` của `LK_NGAY_006`):** `#3: Zoom-Inside X-Ray Journey (Zoom-Through → Real-Photo Cutaway → Pull-Back)`
- **Kiểu kết Retention (xoay khác `Identity Split Debate`):** `Mic-Drop Punchline` (`OUTRO_NO_LOGO`, không CTA "bình luận & đăng ký kênh")
- **Giọng đọc & Tông nhạc:** Giọng nam `Puck` (`gemini-3.1-flash-tts-preview --gender male --mode paragraph`, fallback `VieNeu Minh Triết 1.00×`) · BGM `--tone neutral`

---

## 1. Packaging Lock (Chốt trước khi viết kịch bản)

- **Độ hiếm / Góc khai thác (Rarity):** Thay vì chỉ đọc thông số "GaN nhỏ hơn, mát hơn" như các bài review quảng cáo, tập này dùng phép ẩn dụ **cái xô múc nước vs cái cốc múc nhanh** để người không học điện tử hiểu ngay trong 10 giây *vì sao tần số đóng ngắt cao (`500 kHz – 1 MHz`) của Gallium Nitride (`3.4 eV` vs Silicon `1.1 eV`) lại thu nhỏ được biến áp đồng đi hơn một nửa*.
- **3 Tiêu đề Curiosity-Gap (`≤ 58` ký tự):**
  1. `GaN là gì mà củ sạc 100W bé bằng nửa cục cũ?` (`44` ký tự — **Chọn chính**)
  2. `Bí mật vật liệu 3,4 eV thu nhỏ cục sạc gạch 100W!` (`49` ký tự)
  3. `Tại sao củ sạc GaN 100W bỏ gọn túi quần không nóng?` (`51` ký tự)
- **Thumbnail 100% ảnh chụp thực tế (`1080×1920` dọc 9:16, `≤ 2.0 MB`):**
  - Ảnh thật tương phản mạnh giữa cục sạc laptop gạch truyền thống / bo mạch biến áp lớn đặt cạnh chip bán dẫn & củ sạc USB-C gọn nhẹ + 1 mũi tên/vòng khoanh cam vẽ tay + 3 chữ lớn sắc nét **`BÍ MẬT GaN`**. Cấm khung viền, cấm hình vẽ code/lưới, cấm hộp UI.

---

## 2. Nghiên cứu Đối thủ YouTube Việt Nam (Real Competitor Benchmarks)

1. **Vinh Xô — *What is GaN charging? Why is the Baseus 65W fast charger... so small?***
   - **URL thật:** https://www.youtube.com/watch?v=a4miGfnnvDs
   - **Chỉ số đo thật:** `96,113` lượt xem · Thời lượng `5 phút 35 giây` (`335s`).
   - **Điểm mạnh học hỏi:** Giải thích dễ tiếp cận cho người dùng phổ thông về lợi ích thu gọn kích thước và sạc chung laptop + điện thoại.
   - **Điểm yếu cần làm vượt trội trên Short:** Gắn với review 1 sản phẩm cụ thể nên dài >5 phút, chưa có mô hình X-Ray đối chiếu trực quan kích thước cuộn biến áp đồng Silicon vs GaN theo tần số đóng ngắt.
2. **SH TECH — *Check VAR Cuktech 6 Ultra | Củ Sạc GaN 100W Full Công Lực Siêu Nhỏ***
   - **URL thật:** https://www.youtube.com/watch?v=2hARpJ6E7Xw
   - **Chỉ số đo thật:** `24,898` lượt xem · Thời lượng `9 phút 51 giây` (`591s`).
   - **Điểm mạnh học hỏi:** Đánh vào sự tò mò công suất lớn `100W` trong thân hình tí hon.
   - **Điểm yếu cần làm vượt trội trên Short:** Tập trung đo test cổng sạc, không giải thích vật lý vùng cấm (`3.4 eV` vs `1.1 eV`) hay nguyên lý thu nhỏ biến áp.
3. **Chọn Mua Chuẩn — *TOP 5 Củ Sạc GaN 65W–100W Đáng Mua 2026***
   - **URL thật:** https://www.youtube.com/watch?v=bEWM9vOShOs
   - **Chỉ số đo thật:** `1,494` lượt xem · Thời lượng `9 phút 48 giây` (`588s`).
   - **Điểm mạnh học hỏi:** Khai thác đúng nhu cầu gom 1 củ sạc cho cả laptop và điện thoại năm 2026.
   - **Điểm yếu cần làm vượt trội trên Short:** Thiên về liệt kê sản phẩm mua sắm; kênh `LK` giai đoạn `BUILD_AUDIENCE` tập trung 100% kiến thức phần cứng thuần túy, giải mã trong `~50 giây`, không bán hàng, tạo độ tin cậy kỹ sư tuyệt đối.

---

## 3. Nguồn Kiểm Chứng Sơ Cấp (Primary Source URLs — HTTP 200 Verified)

1. **Gallium Nitride (GaN) Semiconductor Material Physics (Wikipedia / IEEE reference):**
   - **URL:** https://en.wikipedia.org/wiki/Gallium_nitride
   - **Số liệu kiểm chứng:** Gallium Nitride (`GaN`) là chất bán dẫn vùng cấm rộng (*wide-bandgap semiconductor*) có độ rộng vùng cấm **`3.4 eV`** ở nhiệt độ phòng — lớn hơn gấp ~3 lần so với Silicon (`1.12 eV`). Nhờ đó GaN chịu điện trường đánh thủng cao hơn, điện trở dẫn nhỏ hơn và đóng ngắt ở tần số cao hơn nhiều lần so với MOSFET Silicon truyền thống.
2. **Navitas Semiconductor — *GaNFast Power IC Technical Overview*:**
   - **URL:** https://www.navitassemi.com/ganfast/
   - **Số liệu kiểm chứng:** IC công suất GaN đóng ngắt nhanh hơn nhiều lần so với Silicon (từ mức `50–100 kHz` lên `500 kHz – 1 MHz+`), cho phép thu nhỏ kích thước biến áp từ tính và tụ điện đi **`50–60%`**, đồng thời đạt hiệu suất chuyển đổi năng lượng khoảng **`92–95%`**, giảm mạnh nhiệt thừa nên không cần khối tản nhiệt cồng kềnh.
3. **USB Implementers Forum (USB-IF) — *USB Power Delivery (USB-C PD) Official Specification*:**
   - **URL:** https://www.usb.org/usb-charger-pd
   - **Số liệu kiểm chứng:** Chuẩn **USB Power Delivery (USB-C PD)** cho phép truyền công suất lên tới `100W` (và `240W` trên PD 3.1 EPR) qua duy nhất một cổng USB-C, tự động thương lượng điện áp để sạc chung cho cả laptop, máy tính bảng và điện thoại.

---

## 4. Cam Kết An Toàn & Tuân Thủ Kênh `LK` (`BUILD_AUDIENCE`)
- **An toàn điện:** Chỉ minh họa nguyên lý bán dẫn & mặt cắt giáo dục; không hướng dẫn tự tháo củ sạc 220V.
- **Tuân thủ `AFF BUILD_AUDIENCE` (`links_enabled = false`):** 0 link affiliate, 0 giỏ hàng, 0 CTA mua sắm, 0 dòng công bố affiliate, 0 nêu tên/PR thương hiệu củ sạc cụ thể.
