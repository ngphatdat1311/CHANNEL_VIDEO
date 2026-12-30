# STORYBOARD 7 CỘT V12.3 — KH_NGAY_022_V12 (SHORT 9:16)

- **Chủ đề:** *Chạm tay nắm cửa bị giật điện: dòng điện bao nhiêu vôn?*
- **Phong cách khóa V12.2 (`§0.1`):** Clean Real-Footage Editorial (`~75%` footage quay thật HD sắc nét + `~25%` **2 Mô hình PBR X-Ray tối giản trên nền sáng `#F4F6F8/#F6F3EC`**, 0 theme tối AI, 0 HUD Pill, 0 sticker/meme rối mắt).
- **Hook Card 0–3s:** Thẻ vàng bo góc `#FFD60A` chữ đen đậm (`drawYellowHookCard`): **`CHẠM TAY NẮM CỬA / GIẬT 10.000 VÔN?!`** (`0,0–3,1s`), mờ ra mượt mà.
- **Phụ đề Shorts V12.2:** 1 dòng duy nhất (`3–5` từ/cue), chữ trắng đậm + viền đen dày sắc nét, từ đang nói bật sáng vàng `#FFD60A` (`stripAlpha: 0`, đồng bộ bằng `faster-whisper large-v3-turbo`).
- **Archetype xoay vòng:** **`#3 · Zoom-Inside X-Ray Journey`** (`Zoom-Through → Real-Photo Cutaway → Pull-Back`).
- **Kiểu kết:** **`SEAMLESS_LOOP`** (`B09` nối liền mạch sang giây `0:00` của `B01`, `OUTRO_NO_LOGO`).
- **Giọng đọc:** `gemini-3.1-flash-tts-preview` (`Puck` · Nam · `--mode paragraph` · `1,00×`) · Nhạc nền: `bgm_tech_cipher.mp3` (`-16 dB`, `3` cú `BGM_CUT`).

---

## Bảng phân cảnh 7 cột (`~52 giây` · `9` beats)

| Beat | Thời gian dự kiến | Lời thoại (Display) | Tỷ lệ / Loại hình | Mô tả hình ảnh & chuyển động (V12.3 Zero-Jitter) | Chữ nhấn / Overlay (Sạch, 0 rối) | Âm thanh / SFX / BGM |
|---|---|---|---|---|---|---|
| **B01** | `0:00 – 0:05.5` | *Vừa chạm tay nắm cửa mùa đông là giật bắn người — bạn có biết cú giật đó lên tới tận 10.000 vôn không?!* | **Real Clip** (`2` góc cắt `2,5s/cắt`) | **Cut 1 (`0–2,8s`):** Clip quay thật bàn tay chạm tay nắm cửa kim loại rụt lại. **Cut 2 (`2,8–5,5s`):** Macro tia lửa điện nhỏ bật tách sáng. | **0–3,1s:** Yellow Hook Card `#FFD60A` (`CHẠM TAY NẮM CỬA / GIẬT 10.000 VÔN?!`). Phụ đề 1 dòng `#FFD60A`. | BGM `Cipher` mở ngay `0:00` + Foley tiếng tách tia lửa điện (`spark_zap`). |
| **B02** | `0:05.5 – 0:11.8` | *Cao gấp 45 lần điện ổ cắm trong nhà, vậy mà ta chỉ giật mình một cái chứ không hề nguy hiểm! Chuyện gì vừa xảy ra?* | **Real Clip** (`2` góc cắt) | **Cut 1:** Clip quay thật ổ cắm điện tường `220V` trong nhà. **Cut 2:** Cận cảnh người mặc áo len mùa đông ngạc nhiên nhìn đầu ngón tay. | Nhãn số gọn cố định (Fixed-Anchor): `45× ĐIỆN NHÀ (220V)`. | **`BGM_CUT #1`** (`0,35s` tại *"không hề nguy hiểm!"*) + `record_stop` nhẹ. |
| **B03** | `0:11.8 – 0:17.4` | *Mùa hè trời ẩm, hơi nước tạo một lớp màng dẫn siêu mỏng giúp điện tích trên người thoát đi êm ru ngay lập tức.* | **Real Clip** (`2` góc cắt) | **Cut 1:** Clip quay thật không khí ẩm, giọt sương/hơi nước nắng sáng. **Cut 2:** Macro giọt ẩm siêu mảnh trên bề mặt nhẵn bóng (tượng trưng lớp màng dẫn). | Nhãn sạch góc dưới trên phụ đề: `MÙA HÈ · ĐỘ ẨM > 65%`. | BGM trở lại mượt + Foley hơi nước/gió nhẹ + `whoosh` chuyển cảnh. |
| **B04** | `0:17.4 – 0:23.3` | *Nhưng sang mùa đông hanh khô dưới 40% ẩm, áo len cọ xát biến cơ thể bạn thành cục pin tích điện khổng lồ!* | **Real Clip** (`2` góc cắt) | **Cut 1:** Clip thật cởi/vuốt áo len dày mùa đông trong nhà. **Cut 2:** Macro sợi len dệt kim cọ xát + ẩm kế/không khí hanh khô lạnh. | Nhãn cố định: `MÙA ĐÔNG · < 40% ẨM`. | Foley tiếng vải len sột soạt + tiếng tích điện râm ran (`static_crackle`). |
| **B05** | `0:23.3 – 0:29.3` | *Khi ngón tay cách tay nắm kim loại chỉ 3 mi-li-mét, điện áp 10.000 vôn xé toạc không khí thành một tia sét tí hon!* | **Mô hình PBR #1** (`~6,0s` · `M01`) | **Zoom-Through vào khe hở `3 mm` (`M01`):** Nền giấy biên tập sáng `#F4F6F8` (`shadowBlur=0`, 0 theme tối AI). Bề mặt tay nắm thép phay xước PBR (`cutout` thật) đối diện đầu ngón tay + thước đo cố định `3 mm` + tia hồ quang xanh-trắng PBR phóng xuyên khe không khí kèm hạt electron (`e⁻`) di chuyển mượt `30fps` (render `render_parallel_v12.mjs` V12.3). | Tiêu đề editorial gọn: `KHE KHÔNG KHÍ 3 MM · 10.000 V` (Fixed-Anchor, 0 số nhảy rung!). | **`BGM_CUT #2`** (`0,35s` đúng khoảnh khắc tia sét phóng!) + Foley tiếng sét tí hon `crack`. |
| **B06** | `0:29.3 – 0:35.1` | *Nghe 10.000 vôn rất đáng sợ, nhưng cú phóng này chỉ kéo dài vài phần tỷ giây với năng lượng bé hơn một hạt gạo!* | **Mô hình PBR #2** (`~5,8s` · `M02`) | **Bảng So Sánh Vật Lý PBR (`M02`):** Nền sáng `#F6F3EC`, nửa trái vẽ cột tụ điện cơ thể xả hết sạch trong `0,0000001 giây` (`~10 mJ` — cạnh hình ảnh hạt gạo thật làm mốc tỷ lệ), kim đồng hồ cơ tụt ngay về `0` sau 1 chớp. | Nhãn cố định: `TĨNH ĐIỆN: ~10 mJ · 0,0000001 GIÂY`. | SFX tiếng "tách" ngắn + đồng hồ cơ nảy về `0`. |
| **B07** | `0:35.1 – 0:40.4` | *Nó cạn sạch ngay lập tức, hoàn toàn khác điện lưới 220 vôn bơm dòng liên tục không ngừng nghỉ qua tim bạn!* | **Real Clip** (`2` góc cắt) | **Cut 1:** Clip thật đường dây / trạm biến áp hoặc ổ điện nhà đang cấp nguồn liên tục. **Cut 2:** Clip thật màn hình nhịp tim / ánh sáng cảnh báo nhẹ nhàng (sạch, không kinh dị). | Nhãn cố định đối lập: `ĐIỆN LƯỚI 220V · DÒNG LIÊN TỤC`. | **`BGM_CUT #3`** (`0,30s` tại *"qua tim bạn!"*) + tiếng hum điện nhẹ `50Hz`. |
| **B08** | `0:40.4 – 0:46.2` | *Mẹo một giây hết giật: lấy chìa khóa kim loại chạm cửa trước, tia lửa nhảy ở đầu chìa chứ không chích vào ngón tay!* | **Real Clip** (`2` góc cắt) | **Pull-Back ra đời thật:** **Cut 1:** Clip quay thật bàn tay cầm chìa khóa kim loại. **Cut 2:** Đưa đầu chìa khóa chạm nhẹ vào tay nắm cửa kim loại (kèm mũi tên cam sạch chỉ đúng đầu chìa). | Nhãn cố định: `MẸO 1 GIÂY: CHẠM CHÌA KHÓA TRƯỚC`. | Foley tiếng kim loại chạm lách cách (`key_clink`) + `pop` nhẹ. |
| **B09** | `0:46.2 – 0:50.5` | *Nhớ mẹo nhỏ này suốt mùa hanh khô, để không còn cảnh tay trần...* | **Real Clip** (`1` góc cắt sáng ấm) | Clip quay thật người mặc áo len mở cửa bước qua nhẹ nhàng, cười tự tin — khung cuối khớp chuyển động mở tay hướng về tay nắm cửa để **Seamless Loop** quay thẳng về `0:00` (`B01`). **0 logo (`OUTRO_NO_LOGO`)**. | 0 thẻ Outro cũ, chỉ phụ đề 1 dòng mượt nối về `B01`. | BGM khép nhịp êm, không cắt gắt để vòng lặp liền mạch. |

---

## Tỷ lệ Hybrid & Danh sách săn tư liệu cho Đợt 2/5 (Vietnam-First / Neutral Macro)
- **Tỷ lệ hình ảnh:** `~76%` Real HD Footage (`7` beats · `~39s`) + `~24%` 2 Mô hình PBR X-Ray tối giản (`B05`, `B06` · `~11,8s`) → khớp tuyệt đối luật V12.2 (`70–80%` quay thật + `20–30%` mô hình).
- **Kho clip quay thật cần săn (`≥ 8` clip `1080p–4K`, 0 mặt Tây/biển hiệu ngoại, max `≤ 2` lần/tài sản):**
  1. Bàn tay chạm / mở tay nắm cửa kim loại (`clip_01_doorknob_hand.mp4`)
  2. Macro tia lửa điện / hồ quang tĩnh điện (`clip_02_electric_spark.mp4`)
  3. Ổ cắm điện tường trong nhà (`clip_03_power_outlet.mp4`)
  4. Áo len mùa đông / sợi len cận cảnh (`clip_04_wool_sweater.mp4`)
  5. Giọt ẩm / hơi nước mùa hè nắng sáng (`clip_05_humid_water_drops.mp4`)
  6. Trạm điện / dây điện / dòng điện liên tục (`clip_06_power_grid.mp4`)
  7. Bàn tay cầm chìa khóa kim loại (`clip_07_metal_key.mp4`)
  8. Mở cửa gỗ / tay nắm cửa bước vào phòng sáng ấm (`clip_08_open_door_smooth.mp4`)
- **Kho ảnh thật `2K–5K` cần săn (`4–5` ảnh cho Thumbnail `9:16` + `rembg` cutout trong 2 mô hình PBR):**
  1. Ảnh thật cận cảnh tay nắm cửa inox/đồng + bàn tay (làm nền Thumbnail `1080×1920` & cutout `M01`)
  2. Ảnh thật hạt gạo trắng macro (cutout tỷ lệ năng lượng trong `M02`)
  3. Ảnh thật chìa khóa kim loại macro
  4. Ảnh thật áo len mùa đông / không khí lạnh miền Bắc
