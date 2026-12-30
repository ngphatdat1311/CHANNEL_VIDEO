# BÀI HỌC CHỦ ĐỘNG ĐANG KÍCH HOẠT — TN (Tin Rõ Mỗi Ngày)

> **Tự động sinh bởi `self_learning_engine.py`** · Cập nhật: `2026-12-20T19:06` · Đang kích hoạt: `9` (`0` `HARD_BLOCK`) · Đã sửa dứt điểm: `3` · Hiển thị top `7` quy tắc sắc bén nhất cho tập kế tiếp.

## Top 7 Quy Tắc Tự Học Ưu Tiên Cao Nhất (Bắt buộc áp dụng ở tập tới)
- **[⚡ ACTIVE · `tech`] V12.3 Zero-Jitter: Render đồng bộ canvas.toDataURL + intra-only (-g 1 -bf 0):** BẮT BUỘC render mọi cảnh <canvas> bằng render_parallel_v12.mjs V12.3 (đọc đồng bộ canvas.toDataURL, cấm Page.captureScreenshot bất đồng bộ & cấm -c:v copy nối chunk B-frame)
- **[⚡ ACTIVE · `visual`] V12.3 Zero-Jitter: Bản đồ/giấy nền 2x supersampled offscreen & Fixed-Anchor Typography:** Pre-render bản đồ/nền giấy lên offscreen canvas 2x (imageSmoothingQuality='high') để zoom/pan mượt 0 rung nét, và khóa tọa độ cố định cho số liệu (cấm số chạy giật đơn vị sang trái/phải)
- **[⚡ ACTIVE · `tech`] V12.3 Pre-Delivery Smoothness Audit bắt buộc qua qa_check.py --video:** Trước khi đóng gói Đợt 5/5 trên cả 10 kênh, bắt buộc vượt cổng V12.3 Zero-Jitter trong qa_check.py --video xác nhận 0 khung hình đứng lặp (frozen duplicate frames) trong các cảnh chuyển động
- **[⚡ ACTIVE · `pacing`] Cắt sang clip hạt cà phê ở 28.88s sớm khoảng 1.2s khi lời thoại vẫn đang nói 'lắp ráp điện tử' (30.0s):** Khi tách 1 beat thành 2 clip hình, bắt buộc tra mốc giây chính xác của từ khóa trong word_timestamps.json thay vì chia đôi đều thời lượng beat
- **[⚡ ACTIVE · `audio`] Câu liệt kê 3 vế B08 đọc hơi nhanh (5.62 w/s > 5.45):** Tránh viết câu liệt kê dài 3 vế nối phẩy ở cuối đoạn; tách thành 2 câu ngắn gọn có dấu chấm để giữ tốc độ tự nhiên <= 5.0 w/s
- **[⚡ ACTIVE · `visual`] Khung bàn laptop 46.5s hơi sáng gắt ở phần vỏ máy trắng do gamma=1.35:** Khi nâng sáng clip có vùng trắng lớn (laptop/giấy), giới hạn brightness <= 0.08 và gamma <= 1.18 để giữ chi tiết vùng sáng
- **[⚡ ACTIVE · `audio`] Hai câu dài B01 (5.60 w/s) và B04 (5.64 w/s) vượt ngưỡng cảnh báo 5.45 w/s:** Giữ độ dài mỗi câu <= 20 từ và tách thành 2 câu có dấu chấm thay vì nối dài bằng dấu gạch ngang/phẩy để đạt 0 WARN tốc độ

## Tín Hiệu Thật Từ Kênh YouTube
- *(Chưa có dữ liệu cào thật — dán link kênh vào `CONFIG/channel_links.json` rồi chạy `yt_channel_crawler.py --channel TN` + `self_learning_engine.py --channel TN --ingest-crawl`.)*

## Đã Sửa Dứt Điểm (`VERIFIED_FIXED` · 3 mục)
- ✅ ~~Nhịp câu B08 hơi gấp (5.62 w/s > 5.45)~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~Clip cầu sông 44.2s ban đầu tối hơn mặt bằng ban ngày (36% pixel xanh đậm)~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~Một vài cụm phụ đề cuối câu bị lẻ 2-3 từ (như 'làn hạn chế,')~~ *(sạch qua `3` tập liên tiếp)*
