# HỒ SƠ KIỂM CHỨNG NGUỒN & ĐỐI CHIẾU ĐỐI THỦ — `TC_S007_V12`

> **Kênh:** `TC` — Tiền Bạc Dễ Hiểu (`YPP · YouTube Only`) · **Định dạng:** `SHORT 9:16` · **Ngày kiểm chứng:** `20/12/2026`  
> **Chuẩn áp dụng:** `V12.2` (Clean Real-Footage Style + 2-Voice Lock: `Puck` Nam 2 · Sub Trắng/Viền đen/Highlight vàng `#FFD60A` · Thẻ Hook vàng `0–3s`).

---

## 1. Nguồn pháp lý & tài liệu gốc (Primary Sources — Bắt buộc cho `qa_check.py --claims`)
1. **Báo Điện tử Chính phủ Việt Nam** — Cải cách thuế TNCN từ kỳ tính thuế 2026: nâng mức giảm trừ gia cảnh bản thân lên `15,5 triệu đồng/tháng` (`186 triệu/năm`), mỗi người phụ thuộc `6,2 triệu đồng/tháng`, rút gọn biểu thuế lũy tiến còn **5 bậc**:
   - URL: https://baochinhphu.vn/cai-cach-thue-thu-nhap-ca-nhan-nguoi-lao-dong-co-the-co-them-hang-chuc-trieu-dong-moi-nam-102261113121825969.htm
2. **Báo Điện tử Chính phủ Việt Nam** — Sửa Luật Thuế TNCN để giảm áp lực tài chính cho người lao động (cơ chế quyết toán năm & giảm trừ gia cảnh mới):
   - URL: https://baochinhphu.vn/sua-luat-thue-de-giam-ap-luc-tai-chinh-cho-nguoi-lao-dong-102251205120148715.htm
3. **Thư Viện Pháp Luật** — Hướng dẫn chi tiết cách tính thuế TNCN 2026 theo mức giảm trừ gia cảnh mới và biểu thuế lũy tiến từng phần 5 bậc:
   - URL: https://thuvienphapluat.vn/ma-so-thue/phap-luat-thue/cach-tinh-thue-tncn-2026-theo-muc-giam-tru-gia-canh-moi-va-bieu-thue-luy-tien-tung-phan-5-bac-607986-221373.html
4. **Tổng cục Thuế Việt Nam (Cổng Thuế điện tử & ứng dụng eTax Mobile)** — Thủ tục quyết toán thuế TNCN kỳ tháng 3–4 (tờ khai gợi ý `02/QTT-TNCN`) và hoàn thuế trực tuyến về tài khoản ngân hàng cá nhân:
   - URL: https://canhan.gdt.gov.vn/

---

## 2. Kiểm toán phép tính bằng Python (Chính xác 100% theo Biểu thuế 5 bậc 2026)

Áp dụng biểu thuế lũy tiến 5 bậc năm 2026 (`≤10tr: 5%`, `10–30tr: 10%`, `30–60tr: 20%`, `60–100tr: 30%`, `>100tr: 35%`), giảm trừ bản thân **`15,5 triệu/tháng`** (`186 triệu/năm`), không người phụ thuộc, bảo hiểm bắt buộc `10,5%`:

- **Ví dụ minh họa trong video (Lương `20 triệu/tháng`, Thưởng Tết `40 triệu` = 2 tháng lương):**
  - Bảo hiểm bắt buộc (`10,5% × 20tr`): **`2,10 triệu/tháng`**
  - **11 tháng bình thường:** Thu nhập tính thuế = `20 - 2,1 - 15,5 = 2,40 triệu` → Bậc 1 (`5%`) → Thuế chỉ **`120.000đ/tháng`** (`1,32 triệu` cho 11 tháng).
  - **Tháng nhận thưởng Tết (`20 + 40 = 60 triệu`):** Thu nhập tính thuế = `60 - 2,1 - 15,5 = 42,40 triệu` → Bậc 1 (`10×5% = 0,50tr`) + Bậc 2 (`20×10% = 2,00tr`) + Bậc 3 (`12,4×20% = 2,48tr`) = **`4,98 triệu`** (gần 5 triệu tạm khấu trừ ngay trên phiếu lương!).
  - **Tổng đã tạm trừ cả năm:** `1,32 + 4,98 = 6,30 triệu`.
  - **Quyết toán cả năm (chia đều 12 tháng):** Tổng thu nhập tính thuế cả năm = `280 - 25,2 - 186 = 68,80 triệu` (bình quân `5,73 triệu/tháng`, nằm trọn trong Bậc 1 `5%`) → Thuế thực tế cả năm = `68,80 × 5% = 3,44 triệu`.
  - **Tiền được hoàn lại về tài khoản vào tháng 3–4:** `6,30 - 3,44 =` **`2,86 triệu đồng`** (hơn `2,8 triệu`!).

*(Tất cả số liệu đã chạy kiểm chứng bằng Python — không sai lệch 1 đồng; tuyệt đối không gắn logo ngân hàng hay app thương mại nào, chỉ nhắc ứng dụng chính thức của cơ quan thuế `eTax Mobile`.)*

---

## 3. Đối chiếu đối thủ Viral Việt Nam (Competitor Benchmark)
1. **Nhóm video Tin tức / Báo chí YouTube Shorts** (*VietNamNet / Lao Động* — *"Thưởng Tết bị trừ thuế TNCN có được hoàn lại không?"*):
   - *Điểm mạnh:* Đánh trúng nỗi đau cuối năm, người xem lưu & gửi đồng nghiệp rất nhiều.
   - *Điểm yếu ta vượt trội:* Đọc văn bản luật khô khan, ít quy đổi ra ví dụ tiền cụ thể theo luật mới 2026 (`15,5 triệu` & 5 bậc), sub nhỏ khó đọc.
2. **Nhóm Creator Tài chính & Podcast sạch** (*style mẫu chuẩn chủ kênh duyệt: https://www.youtube.com/shorts/oZFlz6ebtw0 — 37s Clean Real-Footage + Thẻ Hook vàng `0–3s` + Sub trắng viền đen highlight vàng*):
   - *Điểm mạnh:* Cực sạch mắt, nhịp kể đời thường gần gũi, dễ xem hết video, cảm giác tin cậy cao.
   - *Điểm ta nâng cấp:* Bổ sung đúng **1 bảng đối chiếu con số thật `4,98 triệu tạm trừ` → `hoàn lại 2,86 triệu`** giữa mạch footage đời thật, giữ nhịp sắc gọn `~50–53 giây` và kết bằng câu hỏi chia phe nhẹ nhàng để kéo bình luận tự nhiên.
