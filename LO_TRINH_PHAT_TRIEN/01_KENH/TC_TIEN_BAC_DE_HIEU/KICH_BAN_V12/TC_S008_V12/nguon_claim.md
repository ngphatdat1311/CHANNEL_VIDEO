# HỒ SƠ KIỂM CHỨNG NGUỒN & ĐỐI CHIẾU ĐỐI THỦ — `TC_S008_V12`

> **Kênh:** `TC` — Tiền Bạc Dễ Hiểu (`YPP · YouTube Only`) · **Định dạng:** `SHORT 9:16` · **Ngày kiểm chứng:** `20/12/2026`  
> **Chuẩn áp dụng:** `V12.2` (Clean Real-Footage Style + 2-Voice Lock: `Puck` Nam 2 · Thẻ Hook vàng `0–3s` · Sub Trắng/Viền đen/Highlight vàng `#FFD60A` trần 4–5 từ/dòng · `xfade 0,18s` mượt).

---

## 1. Nguồn tài liệu gốc (Primary Sources — Bắt buộc cho `qa_check.py --claims`)
1. **VnExpress (Chuyên mục Kinh doanh / Tài chính cá nhân)** — Cảnh báo sập bẫy mua trước trả sau & ảo giác "lãi suất 0%" (phí ẩn, phí chuyển đổi, chi phí thực tế bị đẩy cao):
   - URL: https://vnexpress.net/sap-bay-mua-truoc-tra-sau-vi-ao-giac-lai-suat-0-5013605.html
2. **VnExpress** — Phân tích các rủi ro & chiêu trò đằng sau giao dịch mua hàng trả góp:
   - URL: https://vnexpress.net/sap-bay-chieu-lua-dao-mua-hang-tra-gop-4900837.html
3. **Báo 24h (Kinh doanh / Tài chính tiêu dùng)** — Phân tích sự thật đằng sau cơn sốt "trả góp 0%": phí chuyển đổi trả góp thẻ tín dụng (3–7%), phí thu hộ, bảo hiểm khoản vay & chênh lệch giá trả thẳng:
   - URL: https://www.24h.com.vn/kinh-doanh/su-that-dang-sau-con-sot-tra-gop-0-khien-ban-giat-minh-c161a1699149.html

---

## 2. Kiểm toán phép tính bằng Python (Chính xác 100%)
- **Ví dụ minh họa trong video (Mua món đồ `20.000.000đ` trả góp `"0%"` trong `12 tháng`):**
  - Phí chuyển đổi trả góp `6%` (thu 1 lần kỳ đầu): **`1.200.000đ`**
  - Mất mã giảm giá / chiết khấu trả thẳng (`5%`): **`1.000.000đ`**
  - **Tổng chi phí ẩn:** `1,2tr + 1,0tr =` **`2.200.000đ`**
  - Vì bạn trả dần gốc mỗi tháng trong 12 tháng, **dư nợ gốc bình quân** cả năm chỉ là `20tr × (13/24) =` **`10.833.333đ`**.
  - **Lãi suất thực quy đổi theo năm (Effective APR):**
    - Chỉ tính riêng phí chuyển đổi `6%`: `1,2tr / 10,833tr =` **`11,1% / năm`**.
    - Cộng cả `1 triệu` chiết khấu bị mất: `2,2tr / 10,833tr =` **`20,3% / năm`** (hơn `20%/năm`!).

*(Tuyệt đối không gắn logo ngân hàng/sàn TMĐT/công ty tài chính cụ thể nào — chỉ minh họa hóa đơn trung tính sạch.)*

---

## 3. Đối chiếu đối thủ Viral Việt Nam (Competitor Benchmark)
1. **Nhóm video phân tích tài chính trên YouTube** (*style phân tích "Sự thật trả góp 0% lãi suất"* + *style sạch mẫu chủ kênh duyệt: https://www.youtube.com/shorts/oZFlz6ebtw0*):
   - *Điểm mạnh đối thủ:* Chủ đề cực nóng mùa sale cuối năm, người xem lưu & gửi bạn bè rất nhiều.
   - *Điểm ta vượt trội:* Quy đổi thẳng ra **con số 20 triệu → mất 2,2 triệu phí ẩn → lãi thật hơn 20%/năm** bằng 1 tờ hóa đơn giấy sáng siêu gọn (`xfade 0,18s` mượt mắt), giữ sub cực ngắn 4–5 từ/dòng và kết Mic-Drop sắc lẹm.
