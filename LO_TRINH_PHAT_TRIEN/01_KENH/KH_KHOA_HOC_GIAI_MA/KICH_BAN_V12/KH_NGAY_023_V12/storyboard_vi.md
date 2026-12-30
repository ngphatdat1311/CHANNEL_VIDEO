# STORYBOARD 7 CỘT V12.3 — KH_NGAY_023_V12 (SHORT 9:16)

- **Chủ đề:** *Đóng kín cửa bật máy sưởi qua đêm: cái bẫy không mùi!*
- **Phong cách khóa V12.2 (`§0.1`):** Clean Real-Footage Editorial (`~75%` footage quay thật HD đồng nhất độ sáng ấm-sáng + `~25%` **2 Mô hình PBR X-Ray nền sáng `#F4F6F8/#F6F3EC`**, 0 theme tối AI, 0 HUD Pill, 0 sticker/meme rối mắt).
- **Hook Card 0–3s:** Thẻ vàng bo góc `#FFD60A` chữ đen đậm: **`BẬT MÁY SƯỞI PHÒNG KÍN / CÁI BẪY KHÔNG MÙI!`** (`0,0–3,1s`).
- **Phụ đề Shorts V12.2:** 1 dòng (`3–5` từ/cue), chữ trắng đậm viền đen, từ đang nói bật sáng vàng `#FFD60A` (`stripAlpha: 0`, đồng bộ `faster-whisper large-v3-turbo`).
- **Archetype xoay vòng:** **`#2 · Split-Screen Battle`** (Tách đôi trực diện: Máy sưởi điện vs Bếp than phòng kín · Phòng đóng kín vs Hé cửa `2–3 cm`).
- **Kiểu kết:** **`MIC_DROP`** (`OUTRO_NO_LOGO`, cắt gọn 0,25s sau câu đinh `20–22°C`, xoay mới so với `SEAMLESS_LOOP` ở `KH_NGAY_022`).
- **Giọng đọc & Âm thanh:** `Puck` (Nam · `--mode paragraph` · `1,00×`) · Nhạc nền nghiêm túc `bgm_doc_deep_noise.mp3` (`-16 dB`, `3` cú `BGM_CUT`).
- **Bài học áp dụng từ `KH_NGAY_022`:** Lọc độ sáng đồng nhất (luma sáng/ấm) cho mọi clip B-roll ngay từ Đợt 2/5, lọc `mpdecimate + setpts=N/(30*TB)` trên toàn bộ B-roll, giữ mỗi beat `≤ 22` từ (`0 WARN`).

---

## Bảng phân cảnh 7 cột (`~50 giây` · `9` beats)

| Beat | Thời gian dự kiến | Lời thoại (Display) | Tỷ lệ / Loại hình | Mô tả hình ảnh & chuyển động (V12.3 Zero-Jitter) | Chữ nhấn / Overlay (Sạch, 0 rối) | Âm thanh / SFX / BGM |
|---|---|---|---|---|---|---|
| **B01** | `0:00 – 0:05.5` | *Trời rét căm căm, đóng kín cửa bật máy sưởi cả đêm — sáng dậy đầu nặng trĩu, có phải phòng bạn hết sạch oxy?* | **Real Photo Pan + Real Clip** | **Cut 1 (`0–2,9s`):** Zoom sub-pixel 30fps trên ảnh thật thanh nhiệt máy sưởi đỏ cam ấm (khớp 100% Thumbnail). **Cut 2 (`2,9–5,5s`):** Clip thật cửa sổ mùa đông đóng kín hơi lạnh. | **0–3,1s:** Yellow Hook Card `#FFD60A` (`BẬT MÁY SƯỞI PHÒNG KÍN / CÁI BẪY KHÔNG MÙI!`). | BGM `Deep Noise` mở nghiêm túc + tiếng gió lạnh mùa đông nhẹ. |
| **B02** | `0:05.5 – 0:11.0` | *Thực ra máy sưởi điện gốm hay dầu KHÔNG hề đốt oxy — vì chúng chỉ làm nóng dây điện trở, không có phản ứng cháy!* | **Real Clip** (`2` góc cắt) | **Cut 1:** Clip thật máy sưởi điện / cuộn dây nhiệt phát sáng ấm. **Cut 2:** Clip thật bộ tản nhiệt dầu / quạt sưởi trong phòng sáng. | Nhãn cố định: `MÁY SƯỞI ĐIỆN · KHÔNG ĐỐT OXY`. | **`BGM_CUT #1`** (`0,35s` tại *"KHÔNG hề đốt oxy"*) + `record_stop` nhẹ. |
| **B03** | `0:11.0 – 0:17.0` | *Thứ làm bạn mệt rũ là không khí bị hút khô độ ẩm, cộng với khí CO2 từ hơi thở tích tụ vượt 2.000 ppm!* | **Mô hình PBR #1** (`~6,0s` · `M01`) | **Mặt Cắt Phòng Kín PBR (`M01` — nền sáng `#F4F6F8`):** Chia đôi thanh đo ẩm kế tụt `55% → 25%` và đồng hồ đo $CO_2$ cơ vọt `400 → 2.000 ppm` khi luồng hơi thở tích tụ trong phòng đóng kín cửa (0 số chạy rung, Fixed-Anchor). | Tiêu đề editorial: `PHÒNG ĐÓNG KÍN · CO2 > 2.000 PPM`. | Foley tiếng thở đều + đồng hồ đo cơ nảy kim. |
| **B04** | `0:17.0 – 0:22.2` | *Nhưng cái bẫy chết người thật sự là đốt than tổ ong hay than củi trong phòng kín để sưởi ấm qua đêm!* | **Real Clip** (`2` góc cắt) | **Cut 1:** Clip quay thật than hồng rực cháy trong lò/chậu than. **Cut 2:** Cận cảnh lửa than đỏ rực bốc nhiệt âm ỉ. | Nhãn cảnh báo đỏ cố định: `ĐỐT THAN PHÒNG KÍN · NGUY CƠ TỬ VONG!`. | **`BGM_CUT #2`** (`0,35s` tại *"cái bẫy chết người"*) + tiếng than nổ lách tách. |
| **B05** | `0:22.2 – 0:27.5` | *Than cháy thiếu gió sẽ sinh khí CO — hoàn toàn không màu, không mùi, người đang ngủ không thể nào nhận ra!* | **Real Clip** | Clip quay thật phòng ngủ ấm áp yên tĩnh / khói mỏng tan biến trong ánh sáng — nhấn mạnh sự vô hình của khí $CO$. | Nhãn cố định: `KHÍ CO · KHÔNG MÀU · KHÔNG MÙI`. | BGM trầm sâu, nhịp tim nhẹ. |
| **B06** | `0:27.5 – 0:33.5` | *Khi hít vào, khí CO bám chặt vào hồng cầu mạnh gấp 200 lần oxy, cắt đứt nguồn dưỡng khí lên não tức thì!* | **Mô hình PBR #2** (`~6,0s` · `M02`) | **Split-Screen Battle Vi Mô (`M02` — nền sáng `#F6F3EC`):** Nửa trên tế bào hồng cầu chở `O₂` thông suốt; nửa dưới phân tử `CO` khóa chặt thụ thể Hemoglobin mạnh gấp **`200× O₂`** chặn hoàn toàn oxy lên não. | Tiêu đề editorial: `KHÍ CO KHÓA HỒNG CẦU MẠNH GẤP 200× OXY`. | **`BGM_CUT #3`** (`0,30s` đúng lúc `CO` khóa hồng cầu!) + `lock_click` trầm. |
| **B07** | `0:33.5 – 0:39.2` | *Để ngủ ngon và an toàn: luôn hé cửa sổ 2 đến 3 phân cho khí tươi lưu thông và đặt thêm chậu nước giữ ẩm!* | **Real Clip** (`2` góc cắt) | **Cut 1:** Clip quay thật bàn tay mở hé cửa sổ sáng thoáng gió vào. **Cut 2:** Clip thật máy tạo ẩm phun sương mịn / bát nước sạch sáng. | Nhãn xanh an toàn: `HÉ CỬA 2–3 CM · ĐẶT NƯỚC GIỮ ẨM`. | Foley tiếng gió nhẹ + tiếng mở chốt cửa sổ. |
| **B08** | `0:39.2 – 0:44.8` | *Giữ độ ẩm quanh 45 đến 55 phần trăm, và tuyệt đối không bao giờ mang bếp than vào phòng đóng kín cửa!* | **Real Clip** | Clip thật phòng ngủ gọn gàng sáng thoáng có ánh sáng tự nhiên & không khí trong lành. | Nhãn xanh cố định: `ĐỘ ẨM AN TOÀN: 45–55% · CẤM ĐỐT THAN`. | BGM êm trở lại. |
| **B09** | `0:44.8 – 0:50.5` | *Nhiệt độ ngủ sâu tốt nhất chỉ 20 đến 22 độ C — phòng càng nóng kín càng dễ đánh đổi bằng sức khỏe!* | **Real Clip** (Sáng ấm) | Clip quay thật phòng ngủ yên bình thoáng mát + nhãn lớn gọn **`20–22°C`** — kết **`MIC_DROP`** sắc gọn `0,25s`, **0 logo (`OUTRO_NO_LOGO`)**. | Nhãn đinh cố định: `NHIỆT ĐỘ NGỦ SÂU: 20–22°C`. | Kết `MIC_DROP` sạch gọn 0,25s. |

---

## Danh sách săn tư liệu cho Đợt 2/5 (Đồng nhất ánh sáng sáng/ấm — 0 clip tối đen!)
- **Kho clip quay thật (`≥ 8` clip `1080p–4K`, lọc `mpdecimate + setpts=N/(30*TB)`):**
  1. Cửa sổ mùa đông sương lạnh (`clip_01_winter_window.mp4`)
  2. Máy sưởi điện / thanh nhiệt phát sáng ấm (`clip_02_electric_heater.mp4`)
  3. Quạt sưởi / bộ tản nhiệt phòng sáng (`clip_03_radiator_room.mp4`)
  4. Than hồng rực cháy cận cảnh (`clip_04_glowing_charcoal.mp4`)
  5. Phòng ngủ ấm áp yên tĩnh (`clip_05_cozy_bedroom.mp4`)
  6. Bàn tay mở hé cửa sổ đón gió tươi (`clip_06_open_window_fresh.mp4`)
  7. Máy phun sương tạo ẩm / hơi nước mịn (`clip_07_humidifier_mist.mp4`)
  8. Phòng ngủ sáng thoáng sạch đẹp (`clip_08_bright_bedroom.mp4`)
- **Kho ảnh thật `2K–5K` (`4` ảnh cho Thumbnail `9:16` + `B01` mở màn):**
  1. Ảnh thật cận cảnh máy sưởi điện đỏ rực (Thumbnail `1080×1920` & `B01` pan mượt)
  2. Ảnh thật bếp than hồng rực
  3. Ảnh thật cửa sổ mùa đông hé mở
  4. Ảnh thật phòng ngủ ấm áp mùa đông
