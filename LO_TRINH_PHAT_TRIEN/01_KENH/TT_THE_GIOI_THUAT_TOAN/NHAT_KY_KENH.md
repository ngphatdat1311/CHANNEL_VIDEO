# NHẬT KÝ KÊNH — Thế Giới Thuật Toán

> Claude **tự ghi** file này sau mỗi tập (Bible Mục 5, bước 10) và sau mỗi `BÁO CÁO TUẦN` (Bible Mục 16.3). Bạn không cần sửa tay. Dòng mới nhất luôn ở **trên cùng** mỗi bảng. Trước khi làm tập mới, Claude đọc 10 dòng mới nhất ở bảng 1 để tránh lặp hook/dấu ấn và tránh lỗi cũ.

## 1. Nhật ký tập

| Ngày làm | Tập | Làn | Hook đã dùng | Dấu ấn tập (7 trường) | Thời lượng VI / EN | Khớp giọng thấp nhất | Trạng thái | Chi phí (ký tự giọng · ảnh · clip · USD) | Lỗi / ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| — | — | — | *(chưa có tập nào — bộ V3 mới dựng xong Đợt 1–2)* | | | | | | |

## 2. Báo cáo tuần

| Tuần | Số liệu chính bạn dán | Nhận xét của Claude | Đề xuất 1 thay đổi | Quyết định của bạn | Đo lại tuần sau |
|---|---|---|---|---|---|
| — | | | | | |

## 3. Chi phí tháng

| Tháng | Ký tự giọng | Ảnh AI | Clip AI | Tổng USD | % so với trần tháng |
|---|---|---|---|---|---|
| — | | | | | |

## 4. Kiểm tra trôi giọng hằng tháng

| Ngày | Phiên bản khóa giọng | Độ khớp câu mẫu | Nghe so với file gốc | Kết luận |
|---|---|---|---|---|
| — | | | | |

## 5. Thay đổi Bible / khóa giọng / từ điển

| Ngày | File | Phiên bản | Thay đổi | Lý do |
|---|---|---|---|---|
| 24/10/2026 | Bible 4.6/8.8, CLAUDE/Instructions, hướng dẫn video/font/sub | V3.2 | Nới thời lượng theo nội dung; CTA hình; giọng thật trước timeline cuối; font Vietnamese, nút sub và vùng tránh che hình; V01–V15 | Theo yêu cầu chủ kênh; chỉ sửa hướng dẫn, chưa tạo font/UI/video hoặc cập nhật Project |
| 24/10/2026 | Bible 4.5, CLAUDE.md, CLAUDE_CHAT_DU_PHONG.md | V3.1 | Tích hợp cá tính lời dẫn, mở–kết, SEO, CTA, E01–E12; giữ lịch và cấu hình giọng; tạo hướng dẫn xem trước | Theo yêu cầu chủ kênh. Mới sửa cục bộ; chưa cập nhật Project; chưa sản xuất/đăng tập |
| 22/10/2026 | Bible Mục 14 | V3.0 | Chủ kênh duyệt toàn bộ 17 chủ đề thay thế/đổi chỗ (BANG_THAY_DOI Phần 3) — lịch thành bản chính thức | Báo cáo Q7 |
| 22/10/2026 | BIBLE_THUAT_TOAN_V3.md, `GIONG_DOC_KHOA.json`, `TU_DIEN_PHAT_AM.md` | V3.0 / 0.1 / 0.1 | Tạo mới bộ V3: lịch sạch (Đợt 1), Bible + CLAUDE.md (Đợt 2), khung khóa giọng và từ điển (chuẩn bị Đợt 3) | Theo `BAO_CAO_RA_SOAT_3_KENH_V3.md` |

---

## Kích Hoạt Chính Thức Chuẩn V6.1 Chân Thực Điện Ảnh (29/11/2026)
- **Trạng thái kênh:** **`ACTIVE · CHUẨN V6.1 CHÂN THỰC ĐIỆN ẢNH`** (tiến độ hiện tại: **`0/500`** · nguồn sự thật duy nhất: `TT_LO_TRINH_500.md`, `LICH_NOI_DUNG.json`, `TAI_LIEU_WORD/TT_TAI_LIEU_KENH_500_VIDEO.docx`).
- **Luật bắt buộc khi bắt đầu Đợt 1:** Đọc [`OWNER_RULES.md`](OWNER_RULES.md) (**PHẦN A.0 V6.1** — ≥ 3 lớp chiều sâu, vân chất liệu thật, bóng đổ & ánh sáng có hướng, CẤM clipart phẳng / thẻ 2 ô `✕`/`✓` / vòng tròn ghi chữ / bảng dashboard / nền tối AI, 0 ảnh AI trong video, Outro viết riêng 0 logo, soi mắt thật tự phê bình, `qa_check.py --channel TT` đạt 0 FAIL, xuất **ZIP-Only** trong `SAN_PHAM/`).
- **Engine khởi động nhanh:** Nhân bản `ls_living_world_engine_v6.py` hoặc `sh_living_world_engine_v6.py` vào `SAN_PHAM/00_DUNG_CHUNG/tt_living_world_engine_v6.py` (không dùng PIL thô sơ).
- **5 tập mở màn Đợt 1 (`#001 → #005`) sẵn sàng sản xuất ngay:**
  - **`TT_NGAY_001`** (`#001`): *Google Maps biết đường nào sắp kẹt xe TRƯỚC cả bạn bằng cách nào?* / *How Google Maps Predicts Traffic Before It Happens*
  - **`TT_NGAY_002`** (`#002`): *Chỉ nghe 3 giây nhạc giữa quán ồn, sao Shazam tìm ra ngay tên bài?* / *How Shazam Identifies Any Song in 3 Seconds of Noise*
  - **`TT_NGAY_003`** (`#003`): *Lướt 5 video ngắn, sao thuật toán đã đọc vị bạn hơn cả người yêu?* / *How Short-Video Feeds Read Your Mind in Just 5 Swipes*
  - **`TT_NGAY_004`** (`#004`): *Ổ khóa nhỏ cạnh địa chỉ web đang che giấu trò trộn màu thiên tài* / *The Paint-Mixing Trick Hiding Inside Every HTTPS Padlock*
  - **`TT_NGAY_005`** (`#005`): *ChatGPT không hề 'hiểu' câu hỏi — nó đang chơi trò đoán chữ gì?* / *ChatGPT Doesn't Think—Here's the Word Game It Plays*
- **Sau khi hoàn thành mỗi đợt:** Ghi nhật ký chi tiết ngay bên dưới mục này, đánh dấu `"status": "DONE_V6"` trong `02_HE_THONG/roadmap/06_TT_500.json` và chạy `python3 02_HE_THONG/tools/sync_all.py`.
