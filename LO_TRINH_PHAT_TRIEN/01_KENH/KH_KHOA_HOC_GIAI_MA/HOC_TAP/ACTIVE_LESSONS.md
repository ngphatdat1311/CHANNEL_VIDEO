# BÀI HỌC CHỦ ĐỘNG ĐANG KÍCH HOẠT — KH (Khoa Học Giải Mã)

> **Tự động sinh bởi `self_learning_engine.py`** · Cập nhật: `2026-12-21T15:32` · Đang kích hoạt: `14` (`1` `HARD_BLOCK`) · Đã sửa dứt điểm: `18` · Hiển thị top `7` quy tắc sắc bén nhất cho tập kế tiếp.

## Top 7 Quy Tắc Tự Học Ưu Tiên Cao Nhất (Bắt buộc áp dụng ở tập tới)
- **[🚫 HARD_BLOCK · `pacing`] Khóa thời lượng Shorts 48–58s (đang có 7/10 tập > 61s):** Dữ liệu kênh thật cho thấy các Short 65–75s tụt view rõ rệt so với tập ≤ 60s. Ép kịch bản gọn 205–235 từ, cắt nhịp gãy gọn đúng 48–58s để bật Seamless Loop!
- **[📊 YT_DATA · `thumbnail`] Đột phá CTR Video Dài & Gắn Cầu Nối Related Video từ Shorts:** Video Long '1 tấn không khí đè lên vai bạn: giải mã áp' có Like 17.39% (nội dung tốt) nhưng chỉ 23 view → tập trung tăng độ sốc thị giác Thumbnail 16:9 (1–3 chữ lớn) và gắn Related Video kéo traffic từ Shorts.
- **[📊 YT_DATA · `script`] Bật Bẫy Bình Luận 2 Phe (Identity Split) ở 1,5s cuối:** Kênh thật đang gần như 0 bình luận; bỏ câu kết đóng/kêu gọi sáo rỗng, thay bằng 1 câu hỏi chia 2 phe trực diện gắn trải nghiệm đời thực (VD: 'Phe A hay Phe B?') để kéo comment tự nhiên.
- **[📊 YT_DATA · `youtube_data`] Nhân bản công thức thắng (955.0 view/ngày):** Video 'Bí mật nồi phở hầm 12 tiếng trong vắt: sai nhiệt là đục!' đang kéo 955.0 view/ngày (955 view) — ưu tiên các chủ đề sát đời sống Việt Nam, có con số/nghịch lý trực diện tương tự để nhân đà đề xuất.
- **[⚡ ACTIVE · `audio`] Gemini TTS Puck vòng 1 bị trôi sang giọng nữ ở Đoạn 1 (0:00-0:11) dù cấu hình male:** Luôn nghe kiểm âm 100% từ giây 0:00 để bắt lỗi trôi giới tính đoạn mở đầu và thu lại ngay bằng --reuse-lines
- **[⚡ ACTIVE · `tech`] Cờ -shortest trong FFmpeg cắt cụt 3.1s cuối khi mux kèm Soft CC mov_text ngắn hơn audio:** Tuyệt đối KHÔNG dùng -shortest khi mux thêm phụ đề mềm .srt cho Long — khóa cứng bằng -t <exact_audio_dur>
- **[⚡ ACTIVE · `visual`] Chênh sáng gắt từ mô hình M01 nền giấy sáng (13.4s luma 227) sang clip than hồng tối (18.0s luma 52, 1 WARN…:** Chèn 0.25s xfade hoặc cảnh chuyển trung gian độ sáng trung bình giữa mô hình nền giấy trắng và clip lửa/than tối

## Tín Hiệu Thật Từ Kênh YouTube (Cập nhật từ `yt_crawl_data.json`)
- **Trung vị kênh:** Shorts `882` view (10 tập) · Long `85` view (3 tập).
- **Tốc độ nóng nhất:** *Bí mật nồi phở hầm 12 tiếng trong vắt: sai nhiệt là đục!* (`955.0` view/ngày · `955` view).
- **Outlier đối thủ (Veritasium · `7.02×`):** *I finally saw quantum physics with my own eyes... (It's spookier than I expected)* (`25,323,727` view).

## Đã Sửa Dứt Điểm (`VERIFIED_FIXED` · 18 mục)
- ✅ ~~V12.3 Zero-Jitter: Bản đồ/giấy nền 2x supersampled offscreen & Fixed-Anchor Typography~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~V12.3 Pre-Delivery Smoothness Audit bắt buộc qua qa_check.py --video~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~Clip Pixabay 25fps mã hóa lại 30fps gây trùng khung mỗi khung thứ 6 (clip_02_electric_arc_sparks.mp4)~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~Beat B02 (5.57-10.55s) hơi nhanh nhẹ (5.82 w/s, 1 WARN trên qa_check.py) và phải chạy…~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~Clip mây sấm sét ban đêm (clip_06_lightning_clouds.mp4) lẫn trong video ban ngày gây cảnh báo nền tối &…~~ *(sạch qua `3` tập liên tiếp)*
