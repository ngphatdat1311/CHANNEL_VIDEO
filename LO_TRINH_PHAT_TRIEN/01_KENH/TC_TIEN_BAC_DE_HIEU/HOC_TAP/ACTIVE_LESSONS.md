# BÀI HỌC CHỦ ĐỘNG ĐANG KÍCH HOẠT — TC (Tiền Bạc Dễ Hiểu)

> **Tự động sinh bởi `self_learning_engine.py`** · Cập nhật: `2026-12-21T00:10` · Đang kích hoạt: `9` (`0` `HARD_BLOCK`) · Đã sửa dứt điểm: `7` · Hiển thị top `7` quy tắc sắc bén nhất cho tập kế tiếp.

## Top 7 Quy Tắc Tự Học Ưu Tiên Cao Nhất (Bắt buộc áp dụng ở tập tới)
- **[⚡ ACTIVE · `tech`] V12.3 Zero-Jitter: Render đồng bộ canvas.toDataURL + intra-only (-g 1 -bf 0):** BẮT BUỘC render mọi cảnh <canvas> bằng render_parallel_v12.mjs V12.3 (đọc đồng bộ canvas.toDataURL, cấm Page.captureScreenshot bất đồng bộ & cấm -c:v copy nối chunk B-frame)
- **[⚡ ACTIVE · `visual`] V12.3 Zero-Jitter: Bản đồ/giấy nền 2x supersampled offscreen & Fixed-Anchor Typography:** Pre-render bản đồ/nền giấy lên offscreen canvas 2x (imageSmoothingQuality='high') để zoom/pan mượt 0 rung nét, và khóa tọa độ cố định cho số liệu (cấm số chạy giật đơn vị sang trái/phải)
- **[⚡ ACTIVE · `tech`] V12.3 Pre-Delivery Smoothness Audit bắt buộc qua qa_check.py --video:** Trước khi đóng gói Đợt 5/5 trên cả 10 kênh, bắt buộc vượt cổng V12.3 Zero-Jitter trong qa_check.py --video xác nhận 0 khung hình đứng lặp (frozen duplicate frames) trong các cảnh chuyển động
- **[⚡ ACTIVE · `audio`] Beat B08 đọc hơi nhanh 5.21 w/s so với nhịp 4.1 w/s chung:** Tách thêm dấu phẩy/ngắt nghỉ nhỏ ở câu giải pháp để người nghe kịp thấm con số
- **[⚡ ACTIVE · `visual`] 1 ảnh dự phòng (-hDVFECK798) có độ nét 13.8 hơi mềm hơn ngưỡng 16:** Ưu tiên lọc ảnh Unsplash sharp >= 18 ngay từ Đợt 2/5 để đạt 0 WARN tuyệt đối
- **[⚡ ACTIVE · `visual`] Cảnh màn hình máy POS đầu video có 1 dòng chữ ngoại ngữ mờ ở góc trên trái:** Crop sát hơn vào thẻ và phím bấm POS để khung hình trung tính tuyệt đối
- **[⚡ ACTIVE · `audio`] API TTS đoạn 2 lượt 1 bị nhảy tông sang giọng nữ trước khi phát hiện và thu lại:** Giữ bắt buộc bước kiểm tai 100% ở Đợt 3/5 để bắt lỗi đổi giọng giữa các đoạn paragraph

## Tín Hiệu Thật Từ Kênh YouTube
- *(Chưa có dữ liệu cào thật — dán link kênh vào `CONFIG/channel_links.json` rồi chạy `yt_channel_crawler.py --channel TC` + `self_learning_engine.py --channel TC --ingest-crawl`.)*

## Đã Sửa Dứt Điểm (`VERIFIED_FIXED` · 7 mục)
- ✅ ~~Khóa 1 Model TTS Duy Nhất & Phiên âm số tiền chuẩn (`V12.0`)~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~Phụ đề 1 dòng siêu gọn (`≤ 31 ký tự`)~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~Nhịp chuyển cảnh B05/B07 còn cắt thẳng chưa có 0.18s crossfade mềm~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~Một số câu phụ đề còn 6-7 từ hơi dài trên màn hình nhỏ~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~Chỉ giữ được 2 ảnh gốc sau khi loại ảnh mờ (cảnh báo sàn 3 ảnh)~~ *(sạch qua `3` tập liên tiếp)*
