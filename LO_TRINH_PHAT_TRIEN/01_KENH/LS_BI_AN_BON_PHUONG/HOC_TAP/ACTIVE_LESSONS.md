# BÀI HỌC CHỦ ĐỘNG ĐANG KÍCH HOẠT — LS (Bí Ẩn Bốn Phương)

> **Tự động sinh bởi `self_learning_engine.py`** · Cập nhật: `2026-12-20T23:32` · Đang kích hoạt: `9` (`0` `HARD_BLOCK`) · Đã sửa dứt điểm: `19` · Hiển thị top `7` quy tắc sắc bén nhất cho tập kế tiếp.

## Top 7 Quy Tắc Tự Học Ưu Tiên Cao Nhất (Bắt buộc áp dụng ở tập tới)
- **[⚡ ACTIVE · `visual`] Zoompan cham tren anh tinh dai gay lap khung & alimiter thieu level=disabled gay vo dinh AAC:** Scale anh tinh 4800px + dich >=1.30px/khung (0 khung dung) va khoa alimiter=limit=0.76:level=disabled khi xuat AAC
- **[⚡ ACTIVE · `tech`] VIDEO_MOTION: Clip Pixabay 24fps/23.98fps khi ep fps=30 gay 3:2 pulldo:** VIDEO_MOTION: Clip Pixabay 24fps/23.98fps khi ep fps=30 gay 3:2 pulldown lap 2/9 khung -> Fix: setpts=0.8*(PTS-STARTPTS) (0.7992 cho 23.976fps) + -t dai hon 1.25x de quy doi 1:1 thanh 30.00fps muot 0 khung dung
- **[⚡ ACTIVE · `visual`] TYPOGRAPHY: Font DejaVu Sans Mono tren giay luu tru #F5EFE4 bi lech da:** TYPOGRAPHY: Font DejaVu Sans Mono tren giay luu tru #F5EFE4 bi lech dau tieng Viet o chu in hoa -> Fix: khoa cung Be Vietnam Pro / Inter / DejaVu Sans cho toan bo nhan tieng Viet trong Canvas
- **[⚡ ACTIVE · `visual`] MEDIA_QA: Pixabay tra ve clip 3D CGI lac de (C-130 quan su, heo dat va:** MEDIA_QA: Pixabay tra ve clip 3D CGI lac de (C-130 quan su, heo dat vang) va anh FBI 1972 309x392px -> Fix: kiem contact sheet bang mat that loai CGI va tach anh tu lieu nho ra khoi real_media de nhung 1:1 vao Canvas
- **[⚡ ACTIVE · `script`] COLOR_KEY: Bo loc despill=green sau colorkey lam the Hook vang #FFD60A:** COLOR_KEY: Bo loc despill=green sau colorkey lam the Hook vang #FFD60A bi nga cam vi vang = do + xanh luc -> Fix: chi dung colorkey=0x00FF00:0.20:0.06 giu nguyen vang #FFD60A chuan
- **[⚡ ACTIVE · `visual`] COLOR_GRADE: Clip ban xoay gom kim loai toi xanh lanh bi Anti-AI-Theme:** COLOR_GRADE: Clip ban xoay gom kim loai toi xanh lanh bi Anti-AI-Theme gan co 37% dark-navy -> Fix: tang am eq=brightness=0.06:gamma_r=1.15:gamma_b=0.84 dong bo anh sang ban ngay
- **[⚡ ACTIVE · `tech`] MEDIA_QA: Pixabay tra ve clip 3D CGI phe tich duoi bien (318890.mp4) -:** MEDIA_QA: Pixabay tra ve clip 3D CGI phe tich duoi bien (318890.mp4) -> Fix: loai thang qua contact sheet va thay bang anh bao tang gom Chu Dau the ky 15 that CC0 tu Wikimedia Commons

## Tín Hiệu Thật Từ Kênh YouTube
- *(Chưa có dữ liệu cào thật — dán link kênh vào `CONFIG/channel_links.json` rồi chạy `yt_channel_crawler.py --channel LS` + `self_learning_engine.py --channel LS --ingest-crawl`.)*

## Đã Sửa Dứt Điểm (`VERIFIED_FIXED` · 19 mục)
- ✅ ~~Cảnh xuồng nhỏ màu xanh sáng (17.9–20.8s) trông hơi hiện đại so với năm 1872~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~Ma trận 45 thùng cồn trong mô hình Gibraltar có thể thêm bóng trụ 3D nhẹ để tăng chiều sâu vật liệu gỗ~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~V12.3 Zero-Jitter: Render đồng bộ canvas.toDataURL + intra-only (-g 1 -bf 0)~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~V12.3 Zero-Jitter: Bản đồ/giấy nền 2x supersampled offscreen & Fixed-Anchor Typography~~ *(sạch qua `3` tập liên tiếp)*
- ✅ ~~V12.3 Pre-Delivery Smoothness Audit bắt buộc qua qa_check.py --video~~ *(sạch qua `3` tập liên tiếp)*
