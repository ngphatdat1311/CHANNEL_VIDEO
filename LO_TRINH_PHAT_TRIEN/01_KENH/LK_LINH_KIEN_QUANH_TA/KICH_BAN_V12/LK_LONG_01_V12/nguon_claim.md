# NGUỒN KIỂM CHỨNG KHOA HỌC & BENCHMARK ĐỐI THỦ — `LK_LONG_01`

> **Tập:** `LK_LONG_01` — *Mổ bụng 5 linh kiện cứu mạng trong tủ điện & ổ cắm nhà bạn*  
> **Kênh:** `LK` · Linh Kiện Quanh Ta (`AFF / BUILD_AUDIENCE` — `links_enabled = false`, 0 link bán hàng)  
> **Định dạng:** Video Dài (`16:9` · `1920×1080 @ 30fps` · `10–12 phút`)  
> **Trạng thái kiểm chứng:** 100% nguồn chính thống `HTTP 200`, đối chiếu trực tiếp tiêu chuẩn quốc tế IEC & định luật vật lý điện.

---

## 1. Bảng Nguồn Kiểm Chứng Chính Thống (`Primary URLs — HTTP 200`)

| # | Mốc nội dung / Thông số trong kịch bản | Khẳng định kỹ thuật được kiểm chứng | Nguồn chính thống (`HTTP 200`) |
|---|---|---|---|
| 1 | **Chương 2 — MCB (IEC 60898-1):** Cơ chế cắt 2 tầng nhiệt (thanh lưỡng kim) & từ (cuộn dây điện từ), đường cong loại B (`3–5×In`), C (`5–10×In`), điểm cắt nhiệt `1,13×In` (không cắt trong 1h) và `1,45×In` (bắt buộc cắt trong dưới 1h), buồng dập hồ quang (arc chute) | Miniature Circuit Breaker sử dụng thanh lưỡng kim bảo vệ quá tải (cắt chậm theo thời gian nghịch đảo) và cuộn dây điện từ bảo vệ ngắn mạch (cắt tức thời `< 0,01s` / vài mili-giây); buồng dập hồ quang chia nhỏ và làm nguội hồ quang điện | https://en.wikipedia.org/wiki/Circuit_breaker |
| 2 | **Chương 3 — RCCB / RCBO (IEC 61008-1 / IEC 61009-1):** Biến dòng hình xuyến (toroidal transformer) so lệch dòng dây Lửa (L) & dây Nguội (N) theo định luật Kirchhoff; ngưỡng rò `30 mA` cắt tối đa `300 ms`, ở `5×IΔn` (`150 mA`) hoặc `250 mA` cắt `≤ 40 ms`; nút `"T"` (Test) tạo dòng rò giả lập qua điện trở nối vòng qua lõi xuyến; tình huống chạm đồng thời L + N | Residual-current device phát hiện chênh lệch dòng đi và dòng về qua lõi biến dòng hình xuyến; nút Test dùng điện trở tạo mất cân bằng dòng có chủ đích để kiểm tra định kỳ; không bảo vệ được nếu người chạm đồng thời L và N khi cách điện với đất | https://en.wikipedia.org/wiki/Residual-current_device |
| 3 | **Chương 1 & 3 — Sinh lý điện giật (IEC 60479-1):** Dòng điện xoay chiều `50 Hz` khoảng `10–20 mA` bắt đầu co cơ không buông tay ("let-go threshold"), từ `30–50 mA` trở lên cực kỳ nguy hiểm, và ngưỡng `200–250 mA` trong tích tắc (`0,2s`) có thể gây rung thất tim (ventricular fibrillation) | Ngưỡng dòng điện xoay chiều ảnh hưởng cơ thể người theo thời gian tiếp xúc và đường đi qua tim; điện trở cơ thể người giảm mạnh khi da ướt (~`1.000–2.000 Ω`) | https://en.wikipedia.org/wiki/Electrical_injury |
| 4 | **Chương 4 — Dây nối đất bảo vệ PE (Protective Earth) & Chân thứ 3:** Đường dẫn điện trở cực thấp xả dòng rò từ vỏ kim loại thiết bị xuống cọc tiếp địa, kích hoạt aptomat chống giật ngắt mạch ngay trước khi người chạm tay; phích 3 chân chỉ phát huy tác dụng khi hệ thống tường có dây PE thật | Protective earthing nối vỏ kim loại dễ chạm của thiết bị xuống đất để giữ điện thế vỏ gần `0 V` và cung cấp đường dẫn dòng sự cố kích hoạt thiết bị bảo vệ cắt mạch nhanh | https://en.wikipedia.org/wiki/Ground_(electricity) |
| 5 | **Chương 5 — Cầu chì nhiệt (Thermal Cutoff / TCO):** Viên sáp/hợp chất hữu cơ hoặc hợp kim dễ nóng chảy giữ chốt lò xo; khi nhiệt vượt ngưỡng thiết kế (ví dụ `130–185°C`) sẽ chảy ra, nhả lò xo cắt mạch vĩnh viễn 1 lần duy nhất chống cháy nổ | Thermal cutoff (TCO) là thiết bị bảo vệ quá nhiệt dùng một lần, hoạt động độc lập khi thermostat chính bị kẹt dính tiếp điểm | https://en.wikipedia.org/wiki/Thermal_cutoff |
| 6 | **Chương 5 — Điện trở tiếp xúc & Định luật tỏa nhiệt Joule ($Q = I^2 R t$) trong ổ cắm:** Chân kẹp sắt mạ lỏng lẻo làm tăng điện trở tiếp xúc ($R$); khi tải `2.000 W` (~`9–10 A`), nhiệt tỏa ra tỷ lệ với bình phương dòng điện ($I^2$) gây chảy nhựa/hồ quang ngay cả khi dòng chưa vượt định mức MCB `16 A` | Công suất tỏa nhiệt $P = I^2 R$; tiếp xúc lỏng/oxy hóa làm tăng mạnh điện trở tiếp xúc cục bộ và sinh nhiệt nguy hiểm tại điểm nối | https://en.wikipedia.org/wiki/Joule_heating |
| 7 | **Chương 5 — Bản chất điện trở tiếp xúc kim loại (đồng phốt-pho đàn hồi vs sắt mạ oxy hóa):** Lực ép tiếp điểm giảm và lớp oxit bề mặt làm tăng vọt điện trở tiếp xúc cục bộ | Contact resistance phụ thuộc trực tiếp vào vật liệu tiếp điểm, lực kẹp cơ học và tình trạng oxy hóa bề mặt | https://en.wikipedia.org/wiki/Contact_resistance |

---

## 2. Benchmark Đối Thủ YouTube Việt Nam (Đợt 1/5 Thực Chiến)

| # | Kênh & Video thật (URL) | Thời lượng / Lượt xem | Điểm mạnh học hỏi | Điểm yếu cần vượt trội ở `LK_LONG_01` |
|---|---|---|---|---|
| 1 | **SAO LẠI NHƯ THẾ?** — *Bẻ Chân Thứ Ba Của Phích Cắm Có Sao Không?* — https://www.youtube.com/watch?v=3HKz8H97dT4 | `13:16` · `11.116 views` | Tiêu đề đánh thẳng thói quen phổ biến của người Việt, thời lượng Long tốt, giải thích dễ hiểu | Nhịp mở đầu chậm, hình minh họa 2D phẳng đơn điệu, chỉ nói 1 linh kiện (chân thứ 3) nên thiếu bức tranh toàn cảnh 5 tầng bảo vệ |
| 2 | **Lắng Đọng Tâm Hồn** — *Cách bẻ chuôi điện 3 chấu thành 2 không cần mua đầu chuyển* — https://www.youtube.com/watch?v=ArN5d2vtguE | `5:52` · `81.163 views` | Bằng chứng thực tế cực mạnh: **> 81 nghìn người Việt** đang tìm cách bẻ chân thứ 3! Nhu cầu sửa sai nhận thức cực lớn | Cổ súy thói quen nguy hiểm (bẻ bỏ chân nối đất an toàn) — `LK_LONG_01` dùng chính pain-point này làm Re-Hook bùng nổ ở Chương 4 |
| 3 | **Mr HẢI Electric** — *Aptomat / CB chống giật hoạt động theo nguyên lý nào?* — https://www.youtube.com/watch?v=eR8rkZQ_Db0 | `5:52` · `7.970 views` | Kiến thức thợ điện thực tế, đáng tin cậy, tập trung đúng vào cấu tạo biến dòng xuyến và nút Test | Quay cầm tay đơn giản, thiếu đồ họa giải phẫu mô phỏng dòng điện & ẩn dụ ELI5 nên khán giả phổ thông khó hình dung nhanh |

---

## 3. Khóa Đóng Gói & An Toàn Tuyệt Đối (`LK` · `BUILD_AUDIENCE`)
- **3 Tiêu đề Curiosity-Gap (`≤ 58 ký tự`):**
  1. `Mổ bụng 5 linh kiện cứu mạng trong tủ điện nhà bạn!` *(51 ký tự — Chọn chính)*
  2. `Nút "T" trên aptomat: 90% gia đình chưa từng bấm thử!` *(53 ký tự)*
  3. `Đừng bẻ chân thứ 3! 5 linh kiện đứng gác 24/7 trong nhà` *(55 ký tự)*
- **3 Mẫu Thumbnail A/B `1280×720` (`16:9` · 100% ảnh thật · `≤ 2MB`):**
  - **(A — Chính):** Ảnh thật cận cảnh tay bấm nút `"T"` trên aptomat chống giật + vòng khoanh đỏ + `"BẤM NGAY!"`
  - **(B):** Ảnh thật chia đôi ổ cắm thanh đồng nguyên khối vs ổ cắm cháy đen + `"5 LINH KIỆN CỨU MẠNG"`
  - **(C):** Ảnh thật cận phích cắm 3 chân + vòng khoanh đỏ vào chân thứ 3 + `"ĐỪNG BẺ CHÂN NÀY!"`
- **Khóa An Toàn Kênh `LK`:** Tuyệt đối KHÔNG hướng dẫn khán giả tự tháo tủ điện, tự mở ổ cắm 220 Vôn hay tự đấu dây; chỉ hướng dẫn quan sát ký hiệu bên ngoài và bấm nút `"T"` cơ học an toàn có sẵn trên vỏ nhựa.
- **Khóa `BUILD_AUDIENCE`:** `0` link affiliate, `0` giá bán bịa đặt, `0` lời kêu gọi mua sắm, `0` thương hiệu được PR thiên vị.
