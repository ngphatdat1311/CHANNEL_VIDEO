# BÀI HỌC CHỦ ĐỘNG ĐANG KÍCH HOẠT — LK (Linh Kiện Quanh Ta)

> **Tự động sinh bởi `self_learning_engine.py`** · Cập nhật: `2026-12-22T02:11` · Đang kích hoạt: `9` (`0` `HARD_BLOCK`) · Đã sửa dứt điểm: `6` · Hiển thị top `7` quy tắc sắc bén nhất cho tập kế tiếp.

## Top 7 Quy Tắc Tự Học Ưu Tiên Cao Nhất (Bắt buộc áp dụng ở tập tới)
- **[⚡ ACTIVE · `audio`] Tốc độ đọc trung bình VieNeu Minh Triết đạt 3.14 w/s (56.3s) vẫn hơi chậm hơn chuẩn Short 4.10–4.65 w/s:** Khi dùng fallback VieNeu trên Short, rút độ dài kịch bản xuống ~195–205 từ để giữ thời lượng 46–52s dồn dập hơn
- **[⚡ ACTIVE · `tech`] Phải chạy 2 lượt ghép MP4 vì lượt 1 dùng FFmpeg zoompan gây giật bước nguyên ở t=532s và clip Wikimedia có…:** Chuẩn hóa vĩnh viễn PIL Image.Transform.AFFINE 64-bit float cho mọi ảnh tĩnh (cấm FFmpeg zoompan) và luôn cắt -ss 1.5–2.0s đầu các clip Wikimedia ngay từ lần ghép đầu tiên
- **[⚡ ACTIVE · `tech`] 2 clip Wikimedia Commons (real_03_mainboard_asm, real_05_typing_work) chỉ đạt 1280x720 nên khi cắt dọc 9:16…:** Khi Pixabay bị chặn 429, chỉ chọn clip Wikimedia >= 1920x1080 hoặc ưu tiên ảnh chụp thật 3K–6K zoom mượt sub-pixel để giữ độ nét tuyệt đối
- **[⚡ ACTIVE · `visual`] Cảnh kính lúp soi cuộn biến áp đồng (t=17.5s) vẫn còn một góc nhỏ tấm biển bảo tàng ở sát mép dưới bên phải:** Lần sau dùng ảnh bảo tàng kỹ thuật cần crop mạnh hơn (>= 1.28x) hoặc che khéo góc biển chú thích để 100% không còn chữ nước ngoài ở rìa khung
- **[⚡ ACTIVE · `pacing`] Một vài cue phụ đề do Whisper tách từ bị rơi 1 từ đơn lẻ ('cái,', 'được.') làm nhịp đọc mắt hơi vụn ở…:** Gộp các cue ngắn 1 từ vào câu liền trước trong phu_de_vi.srt trước khi render overlay để mỗi cue giữ 3–6 từ tròn nghĩa
- **[⚡ ACTIVE · `audio`] Tốc độ trung bình VieNeu Minh Triết đạt 3.45 w/s vẫn thấp nhẹ dưới ngưỡng WARN 3.65 w/s (dù thời lượng 47.4s…:** Tiếp tục kiểm tra quota Gemini 3.1 Puck ở phiên mới; nếu fallback VieNeu thì rút khoảng nghỉ đoạn thêm một chút để đạt >= 3.7 w/s
- **[⚡ ACTIVE · `visual`] Cảnh real_01_boiling_water.mp4 (t=0.8s và t=39.5s) lặp lại cùng 1 nồi nước sôi dù khác mốc thời gian:** Nên dùng 2 cảnh hoàn toàn khác vật thể (ấm siêu tốc điện mở nắp vs bếp nước sôi) để độ đa dạng thị giác cao hơn ở tập sau

## Tín Hiệu Thật Từ Kênh YouTube
- *(Chưa có dữ liệu cào thật — dán link kênh vào `CONFIG/channel_links.json` rồi chạy `yt_channel_crawler.py --channel LK` + `self_learning_engine.py --channel LK --ingest-crawl`.)*

## Đã Sửa Dứt Điểm (`VERIFIED_FIXED` · 6 mục)
- ✅ ~~V12.3 Zero-Jitter: Bản đồ/giấy nền 2x supersampled offscreen & Fixed-Anchor Typography~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~V12.3 Pre-Delivery Smoothness Audit bắt buộc qua qa_check.py --video~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~Tốc độ VieNeu Minh Triết trung bình 3.57 w/s hơi chậm hơn mục tiêu Short 4.10–4.65 w/s~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~Clip nguồn Pixabay đôi khi có tên sai nội dung (5180 là đĩa than) hoặc baked-in duplicate frames (202987)~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~Mô hình mặt cắt X-Ray PBR có nhãn phụ kiện gọn nhưng chưa có kính lúp phóng đại thực tế lên ảnh mạch thật ở…~~ *(sạch qua `3` tập liên tiếp)*
