# BÀI HỌC CHỦ ĐỘNG ĐANG KÍCH HOẠT — TT (Thế Giới Thuật Toán)

> **Tự động sinh bởi `self_learning_engine.py`** · Cập nhật: `2026-12-20T19:06` · Đang kích hoạt: `3` (`0` `HARD_BLOCK`) · Đã sửa dứt điểm: `0` · Hiển thị top `3` quy tắc sắc bén nhất cho tập kế tiếp.

## Top 3 Quy Tắc Tự Học Ưu Tiên Cao Nhất (Bắt buộc áp dụng ở tập tới)
- **[⚡ ACTIVE · `tech`] V12.3 Zero-Jitter: Render đồng bộ canvas.toDataURL + intra-only (-g 1 -bf 0):** BẮT BUỘC render mọi cảnh <canvas> bằng render_parallel_v12.mjs V12.3 (đọc đồng bộ canvas.toDataURL, cấm Page.captureScreenshot bất đồng bộ & cấm -c:v copy nối chunk B-frame)
- **[⚡ ACTIVE · `visual`] V12.3 Zero-Jitter: Bản đồ/giấy nền 2x supersampled offscreen & Fixed-Anchor Typography:** Pre-render bản đồ/nền giấy lên offscreen canvas 2x (imageSmoothingQuality='high') để zoom/pan mượt 0 rung nét, và khóa tọa độ cố định cho số liệu (cấm số chạy giật đơn vị sang trái/phải)
- **[⚡ ACTIVE · `tech`] V12.3 Pre-Delivery Smoothness Audit bắt buộc qua qa_check.py --video:** Trước khi đóng gói Đợt 5/5 trên cả 10 kênh, bắt buộc vượt cổng V12.3 Zero-Jitter trong qa_check.py --video xác nhận 0 khung hình đứng lặp (frozen duplicate frames) trong các cảnh chuyển động

## Tín Hiệu Thật Từ Kênh YouTube
- *(Chưa có dữ liệu cào thật — dán link kênh vào `CONFIG/channel_links.json` rồi chạy `yt_channel_crawler.py --channel TT` + `self_learning_engine.py --channel TT --ingest-crawl`.)*
