# Nhật ký kênh — LK · Linh Kiện Quanh Ta (Chuẩn V7.0)

## Reset bắt đầu lại từ đầu (02/12/2026)
- **Trạng thái kênh:** **`ACTIVE · CHUẨN V7.0 MAX-CRAFT`** · **Hướng:** Affiliate (`AFF`) — **Giai đoạn hiện tại: `BUILD_AUDIENCE` (`links_enabled: false`)** (làm nội dung giá trị trước, chưa gắn link/giỏ hàng/CTA mua/công bố affiliate cho đến khi chủ kênh bật lại).
- **Tiến độ hiện tại:** **`5/500`** (`5/450 Shorts 9:16` + `0/50 Long 16:9` · đã khởi chạy engine phần cứng V7.0 Max-Craft `lk_living_world_engine_v6.py`).
- **Engine dựng video:** [`SAN_PHAM/00_DUNG_CHUNG/lk_living_world_engine_v6.py`](SAN_PHAM/00_DUNG_CHUNG/lk_living_world_engine_v6.py) (100% Pure-Code 24fps, Foley phần cứng `-23,2 dBFS` → `-22,1..-23,7 dBTP`, 4-gate `qa_check.py --channel LK`).
- **Tập mở màn tiếp theo:** **`LK_NGAY_006`** (*Nồi cơm cơ hay nồi cơm điện tử: tiền chênh mua được gì?*).
- **Quy tắc ghi nhật ký:** Sau mỗi tập/đợt hoàn thiện, ghi rõ bên dưới: mã tập, bảng màu & góc nội dung, kết quả Preview/Polish & điểm soi mắt thật từ MP4, `qa_check.py --channel LK`, `ffprobe`, SFX (`CHUA_NGHE`, `CHUA_KIEM_KHONG_CO_GIONG`), đường dẫn ZIP (`CRC=PASS`), đặt `"status": "DONE_V6"` trong `02_HE_THONG/roadmap/04_LK_500.json` và chạy `python3 02_HE_THONG/tools/sync_all.py`.

---

## Bản ghi sản xuất (từ ngày 1)

### [2026-12-03] Lô mở màn 5 tập Shorts Song ngữ V7.0 Max-Craft (`LK_NGAY_001` → `LK_NGAY_005` · `BUILD_AUDIENCE` · `links_enabled = false`)
- **Phạm vi:** Xây dựng mới hoàn toàn engine phần cứng [`lk_living_world_engine_v6.py`](SAN_PHAM/00_DUNG_CHUNG/lk_living_world_engine_v6.py) và sản xuất A→Z 5 tập mở màn (`LK_NGAY_001` → `LK_NGAY_005`) = **10 video** (5 VI `75,00s` · 21 cues + 5 EN `70,00s` · 20 cues), 100% Pure-Code Canvas 2D + Offscreen Procedural Textures ở `1080×1920 @ 24fps`, 0 link/0 giỏ hàng/0 disclosure (đủ credit CC BY 4.0 `'Tech Live' Kevin MacLeod` trong SEO). An toàn kỹ thuật: mọi mặt cắt thiết bị điện lưới đều là minh họa giáo dục, không hướng dẫn tự tháo/đấu điện sống.
- **Quy trình Preview → Polish → Render Final:** Đã soi mắt thật toàn bộ 10 contact sheet + 10 thumbnail Preview (đạt `9,6–9,9/10` ngay lượt đầu), tinh chỉnh nhẹ `margin-bottom: 22px` cho nhãn đầu thumbnail (`lk_living_world_engine_v6.py`) để dấu chữ Việt (`THẤU KÍNH`) thoáng hoàn toàn khỏi pill trên, sau đó render final 10 MP4 24fps (`--workers 3`), hậu kiểm `ffprobe` + `ebur128` (**10/10 PASS ngay lần đầu**, `-22,1..-23,7 dBTP`) và soi trực tiếp 10/10 contact sheet trích từ `.mp4` cuối + thumbnail `LK_NGAY_004` VI mới.
- **Chi tiết 5 tập & Gói ZIP-Only (`SAN_PHAM/`):**
  1. **`LK_NGAY_001`** — *Rung tách tách hay ù ù: cách thử khi mua điện thoại* / *Crisp Haptics vs Cheap Buzz: Spot It Before You Buy*
     - **Bảng màu:** Bàn gỗ sồi sáng nắng & thảm ESD xanh xô thơm (`#FAF6EE`), PCB xanh lục bảo, mô-tơ ERM quay lệch tâm vs động cơ tuyến tính trục X (LRA) cuộn đồng + lò xo thép, dao động ký `50–100+ ms` vs `10–25 ms`; Outro trung tính (**0 logo**).
     - **Kiểm định:** `qa_check.py --channel LK` **0 FAIL / 0 WARN**; soi `.mp4` **`9,7/10`**, thumbnail **`9,8/10`**; `ffprobe` PASS (`1080×1920 @ 24fps`, VI `75,00s`, EN `70,00s`, `48000 Hz stereo`); SFX VI `-22,2 dBTP` / EN `-23,3 dBTP`.
     - **Gói ZIP:** [`SAN_PHAM/LK_NGAY_001_V7.zip`](SAN_PHAM/LK_NGAY_001_V7.zip) (`49,08 MB` · `23` file · `CRC=PASS`).
  2. **`LK_NGAY_002`** — *Aptomat chống giật: vì sao nhà ở nên chọn loại 30mA?* / *Shock-Protection Breakers: Why 30mA Is the One You Want*
     - **Bảng màu:** Tường tủ điện trắng sáng nắng & thanh DIN thép mạ kẽm (`#F7FAFC`), so sánh MCB C20 vs RCBO/RCD `IΔn 30mA`, lõi xuyến ferit vi sai ngắt `≤ 40 ms` (IEC 61008 / IEC 60479-1), thói quen bấm nút `T` hàng tháng & nhắc gọi thợ điện chuyên môn; Outro trung tính (**0 logo**).
     - **Kiểm định:** `qa_check.py` **0 FAIL / 0 WARN**; soi `.mp4` **`9,6/10`**, thumbnail **`9,8/10`**; `ffprobe` PASS; SFX VI `-22,6 dBTP` / EN `-22,8 dBTP`.
     - **Gói ZIP:** [`SAN_PHAM/LK_NGAY_002_V7.zip`](SAN_PHAM/LK_NGAY_002_V7.zip) (`34,75 MB` · `23` file · `CRC=PASS`).
  3. **`LK_NGAY_003`** — *Ấm siêu tốc tự ngắt: 3 dấu hiệu chọn ấm an toàn khi mua* / *Electric Kettles: 3 Safety Checks Before You Buy*
     - **Bảng màu:** Mặt đá bếp Carrara trắng sáng ban mai (`#FCFBF8`), ấm thủy tinh sôi sủi bọt, ống dẫn hơi tay cầm, đĩa lưỡng kim đồng thau–thép `100°C`, lớp chống cháy khô + cầu chì nhiệt & đế đồng tâm 360° kiểu Strix; Outro trung tính (**0 logo**).
     - **Kiểm định:** `qa_check.py` **0 FAIL / 0 WARN**; soi `.mp4` **`9,6/10`**, thumbnail **`9,7/10`**; `ffprobe` PASS; SFX VI `-23,5 dBTP` / EN `-22,1 dBTP`.
     - **Gói ZIP:** [`SAN_PHAM/LK_NGAY_003_V7.zip`](SAN_PHAM/LK_NGAY_003_V7.zip) (`38,20 MB` · `23` file · `CRC=PASS`).
  4. **`LK_NGAY_004`** — *Ống kính điện thoại chống rung dù tay lắc như đi xe buýt!* / *How Smartphone OIS Floats a Glass Lens on Magnets!*
     - **Bảng màu:** Phòng lab quang học nhôm CNC phay sáng (`#F6F8FB`), thấu kính sapphire lơ lửng trên 4 cuộn đồng VCM + 4 nam châm neodymium, vòng kín MEMS Gyro → OIS DSP → VCM → Hall & đối chiếu OIS vs EIS; Outro trung tính (**0 logo**).
     - **Kiểm định:** `qa_check.py` **0 FAIL / 0 WARN**; soi `.mp4` **`9,8/10`**, thumbnail **`9,9/10`**; `ffprobe` PASS; SFX VI `-22,5 dBTP` / EN `-23,7 dBTP`.
     - **Gói ZIP:** [`SAN_PHAM/LK_NGAY_004_V7.zip`](SAN_PHAM/LK_NGAY_004_V7.zip) (`41,29 MB` · `23` file · `CRC=PASS`).
  5. **`LK_NGAY_005`** — *Sạc GaN: khi nào đáng tiền, khi nào không cần* / *GaN Chargers: When They're Worth the Extra Money*
     - **Bảng màu:** Bàn gỗ tần bì Bắc Âu sáng nắng (`#FAF8F3`), cắt lớp củ Silicon 65W biến áp lớn vs củ GaN gọn bằng nửa, khe năng lượng `1,12 eV` vs `3,40 eV`, tần số chuyển mạch & đánh giá công tâm ai nên mua / ai không cần tốn tiền; Outro trung tính (**0 logo**).
     - **Kiểm định:** `qa_check.py` **0 FAIL / 0 WARN**; soi `.mp4` **`9,7/10`**, thumbnail **`9,8/10`**; `ffprobe` PASS; SFX VI `-23,0 dBTP` / EN `-23,1 dBTP`.
     - **Gói ZIP:** [`SAN_PHAM/LK_NGAY_005_V7.zip`](SAN_PHAM/LK_NGAY_005_V7.zip) (`39,39 MB` · `23` file · `CRC=PASS`).
- **Âm thanh & Trạng thái trung thực:** Chưa nghe trực tiếp (`CHUA_NGHE`, `CHUA_KIEM_KHONG_CO_GIONG`), sẵn sàng đưa vào TTS Studio `/tts` ghép giọng Gemini (`gemini-vi-Orus` / `gemini-en-Sadaltager` 130%) + BGM `'Tech Live' Kevin MacLeod` 18% Auto-Ducking.
- **Dọn dẹp & Đồng bộ:** Đã dọn sạch `/tmp/`, cập nhật `04_LK_500.json` (`DONE_V6 = 5/500`), chạy `sync_all.py`.


### [2026-12-21] `LK_NGAY_006` — *Mổ bụng củ sạc 50K vs 500K: rùng mình bên trong!* (V12.3 · Short `9:16` · `BUILD_AUDIENCE` · `0 links`)
- **Định dạng & Thông số kỹ thuật:** `1080×1920 @ 30fps` · `57.90s` (`1,737` frames) · `29.8 MB` (`~3.90 Mbps` VBV `-g 60 -bf 2`, Rec.709, `+faststart`) · Âm thanh AAC `48kHz stereo` **`-14.0 LUFS` / `-1.5 dBFS`** (`2pass_linear`, `0 aecho`).
- **Cấu trúc & Dấu ấn V12.3:** Edit Archetype `#2: Split-Screen Battle` · `78.7%` cảnh quay/ảnh phần cứng thật (`9` clip 1080p–4K + `6` ảnh macro thật + `1` cutout USB) + `21.3%` mô hình mặt cắt X-Ray PBR nền sáng (`#F4F5F7`, rãnh cách ly `≥ 5–6 mm` → `< 1 mm!`, `400V`/`25V`, render đồng bộ `canvas.toDataURL` + `setpts=N/(30*TB)` + `mpdecimate`, **0 lỗi giật/trùng khung**). Thẻ Hook vàng `#FFD60A` (`0–3.1s`) + phụ đề 1 dòng sáng vàng theo từ (`faster-whisper large-v3-turbo`), kết **Identity Split Debate** (`OUTRO_NO_LOGO`).
- **Giọng đọc & Âm thanh (đã nghe kiểm 100% MP4 qua `read_file`):** 1 model duy nhất **`VieNeu-TTS v3 Turbo` (`Minh Triết`, `T=0.52`, `1.00×`, `--mode paragraph`)** + BGM `--tone serious` *Laserpack* (Kevin MacLeod `CC BY 4.0`, 2 điểm cắt BGM drop-out) + 4 lớp Foley CC0 thật.
- **Kiểm định V12 (`qa_check.py` full 10 cổng):** **`[PASS WITH WARNINGS] 0 lỗi chặn xuất`** (`copyright_audit_v10.py`: `20` tài sản, `0 FAIL`; `thumbnail_vi.jpg` `1080×1920` `660 KB` 100% ảnh chụp thật `PASS`; `claims` 5 URL HTTP 200 `PASS`; `video` V12.3/V12.4 Zero-Jitter/Zero-Stutter `PASS`). Điểm tự phê bình thị trường trung thực: **`8.3/10`** (đã lưu 3 lỗi thật vào `BAI_HOC_KENH.md` & `self_learning_engine.py`).
- **Bàn giao sạch 3 file:** [`SAN_PHAM_DANG/LK_NGAY_006/`](SAN_PHAM_DANG/LK_NGAY_006/) (`video.mp4`, `thumbnail.jpg`, `noi_dung_dang.txt`) · **Kho kỹ thuật:** [`../../04_LUU_TRU/HO_SO_KY_THUAT/LK/LK_NGAY_006_hoso.zip`](../../04_LUU_TRU/HO_SO_KY_THUAT/LK/LK_NGAY_006_hoso.zip) (`CRC=PASS`).


### [2026-12-21] `LK_NGAY_007` — *GaN là gì mà củ sạc 100W bé bằng nửa cục cũ?* (V12.3 · Short `9:16` · `BUILD_AUDIENCE` · `0 links`)
- **Định dạng & Thông số kỹ thuật:** `1080×1920 @ 30fps` · `56.33s` (`1,690` frames) · `19.7 MB` (`~2.59 Mbps` VBV `-g 60 -bf 2`, Rec.709, `+faststart`) · Âm thanh AAC `48kHz stereo` **`-14.0 LUFS` / `-1.5 dBFS`** (`2pass_linear`, `0 aecho`).
- **Cấu trúc & Dấu ấn V12.3:** Edit Archetype `#3: Zoom-Inside X-Ray Journey` (xoay khác `#2`) · `69.5%` cảnh quay/ảnh phần cứng thật (`6` clip HD Wikimedia + `9` ảnh macro 2K–3.5K, 0 lặp từ `LK_NGAY_006`) + kính lúp quang học soi cuộn đồng & die chip thật + `30.5%` mô hình PBR Silicon `1,1 eV` vs GaN `3,4 eV` thu nhỏ biến áp `−50%` (render đồng bộ `canvas.toDataURL` + `setpts=N/(30*TB)`, **0 lỗi giật/trùng khung**). Thẻ Hook vàng `#FFD60A` (`0–3.1s`) + phụ đề 1 dòng sáng vàng theo từ (`faster-whisper large-v3-turbo`), kết **Mic-Drop Punchline** (`OUTRO_NO_LOGO`).
- **Giọng đọc & Âm thanh (đã nghe kiểm 100% MP4 qua `read_file`):** 1 model duy nhất **`VieNeu-TTS v3 Turbo` (`Minh Triết`, `T=0.52`, `1.00×`, `--mode paragraph`)** + BGM xoay vòng `--tone neutral` *Protofunk* (Kevin MacLeod `CC BY 4.0`, 2 điểm cắt BGM drop-out) + 4 lớp Foley CC0 thật.
- **Kiểm định V12 (`qa_check.py` full 10 cổng):** **`[PASS WITH WARNINGS] 0 lỗi chặn xuất`** (`copyright_audit_v10.py`: `19` tài sản, `0 FAIL`; `thumbnail_vi.jpg` `1080×1920` `603 KB` 100% ảnh chụp thật `PASS`; `claims` 3 URL HTTP 200 `PASS`; `video` V12.3/V12.4 Zero-Jitter/Zero-Stutter `PASS`). Điểm tự phê bình thị trường trung thực: **`8.4/10`** (đã lưu 3 lỗi thật vào `BAI_HOC_KENH.md` & `self_learning_engine.py`).
- **Bàn giao sạch 3 file:** [`SAN_PHAM_DANG/LK_NGAY_007/`](SAN_PHAM_DANG/LK_NGAY_007/) (`video.mp4`, `thumbnail.jpg`, `noi_dung_dang.txt`) · **Kho kỹ thuật:** [`../../04_LUU_TRU/HO_SO_KY_THUAT/LK/LK_NGAY_007_hoso.zip`](../../04_LUU_TRU/HO_SO_KY_THUAT/LK/LK_NGAY_007_hoso.zip) (`CRC=PASS`).


## `LK_NGAY_008` — Bên trong bình siêu tốc: công tắc 2 nghìn tự ngắt nước sôi! (`2026-12-21` · `DONE_V12`)
- **Format / Archetype / Track:** YouTube Short (`47.433s`, `1080×1920 @ 30fps`) · Archetype `#1: Fast-Flash Myth-Bust` · `AFF / BUILD_AUDIENCE` (`links_enabled = false`, 0 affiliate links) · `Seamless Loop` ending.
- **Tư liệu & Bản quyền:** 17 assets (`10` Tier 1 CC0/Unsplash + `7` Tier 2 CC-BY Wikimedia/Kevin MacLeod `bgm_tech_werq.mp3`) — `100% 1080p+` video, 0 clip `720p`, đã audit `media_curator_v10.py`, `asset_cooldown_v11.py`, `copyright_audit_v10.py` (`0 FAIL`).
- **Âm thanh & Hình ảnh:** Single-model `VieNeu-TTS v3 Turbo` (`Minh Triết`, `T=0.52`, `1.00×`) + 3-layer mix (`-14.0 LUFS` / `-1.5 dBFS`, 2 BGM drop-outs + 4 CC0 Foley hits); PBR 2.5D cutaway ống dẫn hơi + đĩa lưỡng kim đồng thau/thép bật ngược lúc `t=32.1s` gạt công tắc mở mạch + 100% real-photo split thumbnail (`1080×1920`, `547 KB`).
- **Kiểm định V12.4:** `qa_check.py` toàn phần `0 FAIL` (Zero-Jitter & Zero Pulldown-Stutter via `setpts=N/(30*TB)`), đã nghe full MP4 & soi 8/8 khung hình giải mã thực tế; điểm tự chấm Viewer-POV **`8.5/10`**.
- **Bàn giao sạch 3 file:** [`SAN_PHAM_DANG/LK_NGAY_008/`](SAN_PHAM_DANG/LK_NGAY_008/) (`video.mp4`, `thumbnail.jpg`, `noi_dung_dang.txt`) · **Kho kỹ thuật:** [`../../04_LUU_TRU/HO_SO_KY_THUAT/LK/LK_NGAY_008_hoso.zip`](../../04_LUU_TRU/HO_SO_KY_THUAT/LK/LK_NGAY_008_hoso.zip) (`10 files · CRC=PASS`).


## `LK_LONG_01` — Mổ bụng 5 linh kiện cứu mạng trong tủ điện & ổ cắm nhà bạn! (`2026-12-22` · `DONE_V12`)
- **Format / Archetype / Track:** YouTube Long (`11 phút 59 giây` · `719.27s`, `1920×1080 @ 30fps`, `202.6 MB`) · Archetype `#4: Visual Detective Board` · `AFF / BUILD_AUDIENCE` (`links_enabled = false`, 0 affiliate links) · `Long Binge Bridge` (`OUTRO_NO_LOGO`, dẫn sang `LK_NGAY_006`).
- **Tư liệu & Bản quyền:** 56 assets audited (`36` Tier 1 Unsplash/CC0/Original + `20` Tier 2 CC-BY Wikimedia/Kevin MacLeod `bgm_tech_cipher.mp3`) — `10` clip `1080p` + `14` ảnh giải phẫu Wikimedia + `27` ảnh `4K–6K` Unsplash + `2` cutout `rembg`, 100% duyệt mắt `read_file`, `0` lỗi bản quyền (`copyright_audit_v10.py` PASS).
- **Âm thanh & Hình ảnh:** `100%` Single-Model `gemini-3.1-flash-tts-preview` (`Puck`, `4.26 w/s`, `1.00×`, `--mode paragraph`, đã sửa lệch giọng `para_04` qua `--reuse-lines` và nghe 100% toàn tập) + 3-layer mix (`-13.9 LUFS` / `-1.5 dBFS`, 4 BGM drop-out + 15 CC0 Foley); `10` mô hình PBR 2.5D daylight + `2` cảnh kính lúp quang học soi ảnh thật + `5` thẻ chương sáng + `64-bit PIL AFFINE` (0 zoompan jitter); Soft CC `phu_de_vi.srt` (`336` cues, không burn-in); `3` mẫu Thumbnail A/B `1280×720` (`A`: nút vàng `TEST` khoanh đỏ `BẤM NGAY!`).
- **Kiểm định V12.4:** Full `qa_check.py --format long` đạt **`0 FAIL`** (0 Zero-Jitter, 0 Black-Drop, 0 Anti-AI-Theme, 0 Copyright FAIL); điểm tự chấm Viewer-POV **`8.6/10`**.
- **Bàn giao sạch:** [`SAN_PHAM_DANG/LK_LONG_01/`](SAN_PHAM_DANG/LK_LONG_01/) (`video.mp4`, `thumbnail.jpg`, `noi_dung_dang.txt`, `phu_de_vi.srt`) · **Kho kỹ thuật:** [`../../04_LUU_TRU/HO_SO_KY_THUAT/LK/LK_LONG_01_hoso.zip`](../../04_LUU_TRU/HO_SO_KY_THUAT/LK/LK_LONG_01_hoso.zip) (`9 files · CRC=PASS`).
