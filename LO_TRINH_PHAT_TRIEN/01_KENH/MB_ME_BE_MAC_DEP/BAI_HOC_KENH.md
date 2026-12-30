# BÀI HỌC CHAO CHUỐT & DẤU ẤN KÊNH — MB · Mẹ Bé Mặc Đẹp

> **Tự học sau mỗi video (Chủ kênh chốt 2026-12-13):** Sau mỗi tập hoàn thành, AI bắt buộc đóng vai **người xem YouTube thật lần đầu bấm vào video** để tự phê bình thẳng thắn, rút bài học cụ thể về cách thể hiện dấu ấn riêng của kênh `MB` (**Sunlit Kinfolk Lookbook × Warm CapCut Creator Edit**), cập nhật gọn mục `## 1.` bên dưới (tối đa 6–10 gạch đầu dòng tinh lọc) và chạy `sync_all.py` để tự nạp vào `GEMINI.md` / `CLAUDE.md` / `SKILL.md` của kênh `MB`.

## 1. Quy tắc chao chuốt đang áp dụng (Tự nạp vào chỉ dẫn AI kênh MB)
- **V12.3 CẤM GIỰT/RUNG MÔ HÌNH CODE & KIỂM MƯỢT KHUNG HÌNH TRƯỚC BÀN GIAO (Chủ kênh chốt trực tiếp 2026-12-20 cho TOÀN BỘ 10 KÊNH):** Mọi mô hình code (bản đồ `GeoMapV12`, biểu đồ, thẻ số liệu) BẮT BUỘC render qua `render_parallel_v12.mjs` V12.3 (chụp `canvas.toDataURL` đồng bộ 0 trùng khung + chunk intra-only `-g 1 -bf 0` 0 nhảy mối nối); bản đồ zoom/pan PHẢI pre-render offscreen `2×` rồi `drawImage` bilinear mượt (CẤM vẽ lại TopoJSON mỗi frame gây rung viền!); CẤM chạy số nhảy bằng font không đều làm rung chữ đơn vị; bắt buộc chạy kiểm định mượt khung hình (`0` khung đơ/nhảy) & lọc sạch biển hiệu nước ngoài trước khi bàn giao!
- **THUMBNAIL 100% ẢNH CHỤP THỰC TẾ — CẤM DÙNG HÌNH VẼ CODE LÀM THUMBNAIL (Chủ kênh chốt trực tiếp 2026-12-16 cho TOÀN BỘ 10 KÊNH):** Ảnh bìa (Thumbnail) BẮT BUỘC dùng **100% ảnh chụp thực tế HD sắc nét, sống động** (cận cảnh người/vật/thí nghiệm thật, tách đôi ảnh thật so sánh) để tối đa tỷ lệ bấm xem — **NGHIÊM CẤM** dùng hình vẽ code, mô hình vector, lưới sơ đồ làm hình nền hay chủ thể chính trên Thumbnail! Chỉ giữ `1–3` chữ tiêu đề lớn sắc nét + tối đa 1 mũi tên/vòng khoanh/tích-X gọn sạch, kiểm rõ ở cỡ điện thoại `390px`. **Khóa tỷ lệ chuẩn định dạng:** Shorts bắt buộc dọc **`1080×1920` (9:16)**, Long bắt buộc ngang **`1280×720` (16:9)**; trong video Shorts, đặt sticker/chữ ở vùng `y: 1000..1640` gọn trong `x ≤ 890` để không chạm cột nút Like/Comment bên phải.
- **V11.0 LUỒNG KHUNG HÌNH MƯỢT LIÊN KẾT × KHO 180+ EMOJI 3D/STICKER/MEME CHỐNG LẶP 3 TẬP × XOAY VÒNG 6 CẤU TRÚC EDIT (Chủ kênh phê duyệt 2026-12-15 cho TOÀN BỘ 10 KÊNH):** Dùng `capcut_fx_engine_v10.js` V11.0 (`txZoomThrough`, `txWhipPanMotionBlur`, `txXRayPeelReveal`, `txTactileSlidePush`, `applyChannelColorGrade`, `drawEmoji3DPop`, `drawTextBehindSubject`) + `photoreal_model_kit_v106.js` để nối mượt cảnh quay thật ↔ mặt cắt X-Ray (cảnh đêm giữ nền ảnh đêm sâu `drawNightPhotoBackdrop`, CẤM cắt sang giấy trắng chói mắt!); ngưng dùng 8 SVG phẳng cũ — dùng **88 Emoji 3D Fluent (`emoji_3d/`) + 60 Sticker riêng từng kênh (`stickers_v11/<CODE>/`) + 32 Reaction Meme đúng ngữ cảnh**, xoay vòng **6 cấu trúc Edit** (không lặp công thức 9-beat!) và bắt buộc chạy `asset_cooldown_v11.py --check/--record` khóa chống lặp trong 3 tập liên tiếp!
- **MÔ HÌNH CODE CHUẨN STUDIO CHÂN THỰC — CẤM TUYỆT ĐỐI CODE SƠ SÀI / XẤU QUẮC KIỂU MS PAINT (V10.6 · Chủ kênh chốt trực tiếp 2026-12-15 cho TOÀN BỘ 10 KÊNH):** Nghiêm cấm vẽ mô hình giải thích qua loa bằng hình khối phẳng sơ sài (đa giác hoạt hình 6 cạnh, hình chữ nhật xám phẳng thay ống thép/bồn chứa, 3 hình bầu dục đồng tâm thay lửa, chấm tròn rải đều thay sương/nước)! PHẢI tận dụng tối đa năng lực lập trình đồ họa (**150–300+ dòng code/mô hình · `V10_3_HYBRID_EXPLAINER_STANDARD.md` §0.5**): ưu tiên **lồng mặt cắt X-Ray / cửa sổ vát cạnh trực tiếp lên ảnh chụp thật độ phân giải cao** (hoặc ảnh studio cutaway) kết hợp **chất liệu PBR giả lập ánh sáng thật** (kim loại xước trụ cầu, mặt bích, bu-lông lục giác, phản xạ sáng bóng, bóng đổ mềm tiếp đất; kính/nước trong suốt có mặt thoáng cong, gợn sóng & bọt khí; lửa/khói/sương thể tích đa tầng chuyển động vật lý, đồng hồ áp suất mặt kính thật) — đồng bộ ánh sáng video thật, 0% theme AI tối neon, trông xịn xò như studio *Animagraffs / Veritasium / Vox* dựng tay!
- **Giữ chặt dấu ấn độc bản `MB`:** Mọi khung hình, nhịp cắt CapCut và chất giọng phải làm nổi bật thế giới **Sunlit Kinfolk Lookbook × Warm CapCut Creator Edit** (không lẫn sang 9 kênh còn lại, 0 thẻ UI AI).
- **Nhịp thị giác sống động:** Với các câu > 3,5 giây (Short) hoặc > 5 giây (Long), luôn có ≥2 góc máy/bố cục cắt rõ rệt hoặc kết hợp video clip thực tế CC0 + Foley thu thật để người xem không thấy "ảnh tĩnh".
- **Khớp 100% giữa tai nghe và mắt thấy:** Con số, thuật ngữ, cảm xúc bối cảnh ảnh/clip phải khớp tuyệt đối với câu thoại đang đọc.
- **Giữ trọn chất *Sunlit Kinfolk* sáng sạch:** Tuyệt đối loại bỏ ảnh có tem ngày, hộp bìa, thương hiệu lạ hay giấy phép `BY-ND`; ưu tiên ánh sáng cửa sổ nắng sớm, kính lúp soi sợi thật & thanh kéo gạt so sánh tức thì *Before/After Slider*.
- **Gọn thời lượng Short chuẩn vàng `55–62s` (`4,2–4,6 từ/giây`) & nhịp Hybrid `~60%` footage thật + `~40%` mô hình giấy sáng ấm (0% AI theme):** Viết gọn quanh `250–265` từ để giữ tốc độ kể tự nhiên `1.00×`, xen kẽ clip quay thật 4K/1080p với 3 mô hình vector sáng ấm `#FAF6F0` (`shadowBlur = 0`, 0 nền tối/neon/thẻ UI AI) và 2 meme reaction Tier-1 + side-note viết tay duyên dáng.
- **Kiểm chặt điểm lấy nét dọc (`focalX/focalY`) khi cắt clip ngang 16:9 sang 9:16 & gắn doodle trúng mục tiêu:** Luôn soi mắt contact sheet từng khung để tránh hậu cảnh lạc đề (ô tô, tia nước che chân) và căn tọa độ mũi tên/vòng tròn vẽ tay chạm đúng chi tiết thực tế (phần đế cao su, bàn chân trần bé).
- **Đồng bộ chiều cao dòng chữ & dấu tick/ký hiệu vẽ tay:** Khi dùng danh sách 3 dấu tick hoặc nhãn kích thước trên nền giấy sáng, đặt nhãn thoáng giữa lề an toàn và dùng phụ đề **1 dòng duy nhất** (`≤ 34` ký tự) tách biệt hoàn toàn khỏi vùng mô hình.
- **Giữ trọn mạch sáng *Sunlit Kinfolk* ngay cả ở Reaction Meme & Mặt nước X-Ray (bài học `MB_S022_V11`):** Khi chèn meme nền tối (như `meme_stop_warning`) vào video sáng nắng, luôn lồng trong khung Polaroid trắng bo góc trên nền ảnh thật mờ sáng thay vì cắt toàn màn hình đen tuyền; khi dùng `drawTextBehindSubject`, kiểm tra đỉnh vật thể cutout (`rembg`) để chữ nền luôn thoáng, không bị phao/vật thể che mất chữ giữa.

---

## 2. Nhật ký tự đánh giá đóng vai người xem sau từng tập (Viewer-POV Critique Log)

### Tập `MB_S023_V96` (*Sự thật vải 'Cotton lạnh': sờ mát tay nhưng ít cotton!* · `2026-12-14` · Đánh giá thực chiến đóng vai người xem: **9,5/10**)
- **Trải nghiệm người xem (Điểm ăn tiền đậm chất `MB` V9.6 Sunlit Kinfolk):**
  - Nhìn vào là nhận ra ngay thế giới hoàn toàn độc lập của **`MB`** (sáng nắng sớm, kem ấm, hồng đất, xanh rêu — khác hẳn 100% với tông trinh thám tối của `LS`).
  - **Thumbnail `KHÔNG PHẢI COTTON?`** với ảnh tách đôi giọt nước thấm loang vs giọt nước đọng tròn cực kỳ trực quan, đọc hiểu trong 0,2 giây trên điện thoại, 0 khung viền, 0 kiểu bán hàng rẻ tiền.
  - **Kính lúp soi sợi cotton kính hiển vi (`B05`)**, **thanh kéo gạt so sánh `0,4% · KÉM 20 LẦN` (`B06`)**, và **quy tắc 3 giây** (*1. Soi tem · 2. Vò 3 giây · 3. Giọt nước*) kết hợp giọng nữ 1-shot `Leda` ấm áp + 2 cú ngắt nhạc BGM `B02`/`B06` cực kỳ thuyết phục, công bằng (không dọa dẫm mẹ), xem xong muốn lật tem áo của bé kiểm tra ngay.
- **Điểm trừ nếu mình là người xem khó tính (Cần nâng cấp ngay từ tập sau):**
  1. Tổng thời lượng **`73,06s`** hơi dài nhẹ so với khung vàng Shorts 60 giây (`3,44 từ/giây` rất dễ nghe nhưng tập sau nên viết gọn quanh `215–225` từ để giữ tốc độ `~3,75 từ/giây` và gói gọn trong `58–62s` tối ưu tỷ lệ xem lại vòng lặp).
  2. Toàn bộ 9 tư liệu thật đều là ảnh tĩnh HD (có chuyển động máy, kính lúp & thanh kéo gạt mượt), chưa có clip quay thật CC0 `24fps` (vd: vải cotton bay nhẹ trong nắng sớm hoặc giọt nước rơi thật) — tập sau nên tìm thêm 1–2 clip thực tế CC0 ngắn cho cảnh mở/kết giống chuẩn đã làm rất tốt ở `LS_NGAY_003_V96`.
  3. Ở `B10a` (*1 · Soi tem*), ảnh dùng cổ áo sơ mi cotton gấp gọn (sạch thương hiệu nhưng chưa có chiếc tem thành phần `% Cotton` cận cảnh) — tập sau nếu cần cảnh soi nhãn mác có thể chuẩn bị ảnh tem thành phần trung tính không tên hãng để người xem thấy rõ từng dòng chữ `% Cotton` ngay khi nghe câu thoại.
  4. Lớp Foley vò vải và giọt nước tổng hợp đã khá sạch, nhưng nếu thu/lấy thêm Foley đời thật CC0 từ Wikimedia/Freesound sẽ tạo độ "chạm tay" chân thực hơn nữa.


### Tập `MB_S024_V105` (*Giày tập đi đế cứng cản chân bé thế nào? Thử bẻ 3 giây!* · `2026-12-15` · Đánh giá thực chiến đóng vai người xem: **9,7/10**)
- **Trải nghiệm người xem (Điểm ăn tiền đậm chất `MB` V10.5 Sunlit Kinfolk × Jenny Huỳnh Sạch):**
  - **Không còn chút "mùi AI" nào:** Toàn bộ 3 mô hình giải phẫu/cơ sinh học (`Đệm mỡ tự nhiên`, `Đế cứng vs Đế dẻo`, `Quy tắc 3 giây bẻ giày`) đều vẽ mực thủ công trên giấy linen nắng sớm `#FAF6F0` đồng bộ 100% ánh sáng với clip/ảnh quay thật, tắt tiếng vẫn hiểu trọn vẹn cơ chế trong 1 lượt xem.
  - **Nhịp giải trí Jenny Huỳnh rất duyên & vừa vặn:** Thời lượng gọn gàng đúng điểm vàng **`57,99s`** (`4,50 từ/giây`, giọng `Leda` cực tươi tắn), 2 cú ngắt nhạc `BGM_CUT` tung `meme_cat_shocked` & `meme_dog_confused` kèm side-note viết tay cà khịa nhẹ nhàng (*"tưởng chân bẹt, ai dè đệm mỡ xịn!"*, *"mua trừ hao = bé đi lạch bạch liền!"*) và tiếng gõ gỗ/lật giấy CC0 khiến video xem vui cuốn mà vẫn chuẩn y khoa AAP/NHS/JAPMA.
  - **Thumbnail `THỬ BẺ 3 GIÂY!`** trên màn hình mobile `390px` cực sáng, sạch, đọc hiểu trong 0,2 giây: vòng đỏ khoanh trúng đế dày + X đỏ đối lập mũi tên xanh gập `1/3` mũi + tích xanh.
- **Điểm trừ nhỏ nếu mình là người xem khó tính (Cần nâng tiếp từ tập sau):**
  1. Ở các clip quay thật nước ngoài (`Unsplash`/`Pixabay`), một vài cảnh bé/mẹ có bối cảnh bãi cát nắng sáng đẹp nhưng hơi "tây" một chút; ở các tập kế tiếp (đặc biệt tập Long `MB-L01`/`MB-L02` hoặc Short đồ Việt), nên ưu tiên thêm ảnh/clip bối cảnh phòng khách sàn gạch/gỗ châu Á và ảnh cận bàn tay thật cầm bẻ đôi giày tập đi để tạo cảm giác gần gũi nhà Việt hơn nữa.
  2. Trong `B04` & `B09`, bộ đo tự động có cảnh báo nhẹ tốc độ nội đoạn (`5,66–5,72 w/s` do tỷ lệ chia câu trong paragraph dù nghe tai thật vẫn rõ chữ); tập sau khi viết các câu có con số (`1/3 mũi`, `0,5–1 cm`), thêm 1 dấu phẩy nghỉ nhịp tự nhiên sẽ giúp cả tai nghe lẫn chỉ số tự động đều êm tuyệt đối (`0 WARN`).
  3. Các mô hình vector sáng ấm đã cực dễ hiểu (`9,7/10`); lên chuẩn **V10.6** kế tiếp có thể nâng độ chân thực bề mặt mô hình hơn nữa (thêm khối đổ bóng mềm PBR, vân cao su đế giày, đường chỉ may vải cận cảnh) để đạt đẳng cấp *Animagraffs × Kinfolk*!


### Tập `MB_S022_V11` (*Màu đồ bơi cứu mạng bé trong 3 giây ở hồ bơi Việt Nam: màu xanh dương & trắng gần như TÀNG HÌNH!* · `2026-12-16` · Đánh giá thực chiến đóng vai người xem: **9,7/10**)
- **Trải nghiệm người xem (Điểm ăn tiền đậm chất `MB` V11.0 Sunlit Kinfolk × Split-Screen Battle):**
  - **Cú gạt thanh đối đầu Hồ bơi đáy sáng ↔ Biển/Hồ tự nhiên (`MODEL_02`) cực đã mắt:** Là người xem lần đầu, khoảnh khắc thanh gạt kim loại trượt sang mặt nước biển đục và làm màu **Hồng Neon** nhòe hẳn đi trong khi **Cam Neon & Vàng Chanh** vẫn sáng rực là cú "à ha!" đáng giá nhất cả video — tắt tiếng vẫn hiểu trọn vẹn!
  - **Mạch hình ảnh liền lạc, sáng sạch và gần gũi nhà Việt:** Ảnh mẹ Châu Á ôm sát bé trong hồ bơi (`B11`), bé đeo phao tay cam neon có mũi tên vàng chỉ trúng phóc (`B08`), cùng bản nhạc không lời mùa hè *Digital Lemonade* (`-13,9 LUFS`) và giọng `Leda` ấm áp `59,2s` tạo cảm giác dễ chịu, thuyết phục mà không hề gây hoang mang.
  - **Thumbnail `ĐỪNG CHỌN MÀU XANH!`** trên cỡ điện thoại `390px` đạt độ tương phản tuyệt đối, đọc hiểu trong 0,2 giây.
- **Điểm trừ nhỏ nếu mình là người xem khó tính (Cần nâng tiếp từ tập sau):**
  1. Ở cảnh `B11` (`drawTextBehindSubject`), đỉnh chiếc phao hồng hạc trong ảnh cutout rất cao nên vẫn che nhẹ nửa đầu chữ `"TẦM"` (chỉ hiện rõ chữ `"TAY"` bên phải); tập sau khi áp `drawTextBehindSubject`, nên chọn ảnh chủ thể có khoảng trời/nền thoáng phía trên đỉnh đầu ít nhất `22%` khung hình để cả cụm chữ sau lưng chủ thể lộ rõ 100%.
  2. Ở `B04` (`MODEL_01`), hai chiếc áo bơi trắng & xanh dương lúc chìm sâu xuống đáy hồ hòa tan hơi nhanh (`alpha=0,34`) khiến mắt người xem trên màn hình điện thoại nhỏ phải nheo nhẹ mới thấy bóng mờ; tập sau có thể giữ viền nét đứt mảnh nhẹ quanh vùng "đã hòa màu" để người xem nhận diện độ chênh lệch ngay trong tích tắc.
  3. Clip meme `meme_stop_warning` là hình nộm 3D nền đen — dù đã lồng trong khung Polaroid sáng rất duyên, ở các tập `MB` sau nên ưu tiên thêm các meme phản ứng người thật/thú cưng ánh sáng tự nhiên (như `meme_photo_laughing_joy`, `meme_photo_hot_summer`) để 100% khung hình đồng điệu tuyệt đối với chất *Sunlit Kinfolk*.



### Tập `MB_S025_V11` (*3 giây vò và soi ánh sáng khi chọn đồ cho bé ở Việt Nam để tránh vải bí mồ hôi gây nóng rôm!* · `2026-12-16` · Đánh giá thực chiến đóng vai người xem: **9,8/10**)
- **Trải nghiệm người xem (Điểm ăn tiền đậm chất `MB` V11.0 Sunlit Kinfolk × Zoom-Inside X-Ray):**
  - **Nâng cấp thấy rõ ngay từ bài học tập trước:** Meme `meme_photo_hot_summer` (quạt vàng nắng ấm trong khung Polaroid sáng) và `meme_photo_laughing_joy` đều 100% ánh sáng tự nhiên nên toàn bộ video từ đầu đến cuối liền mạch một thế giới *Sunlit Kinfolk* cực kỳ dễ chịu, không bị giật tối bất ngờ.
  - **3 mô hình X-Ray & thí nghiệm vải trực quan xuất sắc:** Mặt cắt ống tuyến mồ hôi bé (`MODEL_01`), khung soi ngược nắng lộ khe dệt li ti đối lập vải poly tối đặc (`MODEL_02` B05–B06), và màn vò 3 giây đối chiếu vải linen nhăn mềm vs nhựa phẳng bóng (`MODEL_02` B07) giúp mẹ Việt hiểu ngay bản chất vật lý trong 1 lượt xem mà không cần học thuộc lý thuyết.
  - **Âm thanh xoay vòng tươi mới:** Nhạc nền *Local Forecast* vui tai khác hẳn tập trước, giọng `Leda` ấm áp `61,8s`, lời nhắc khám nhi khoa ở `B11` công bằng và an tâm.
- **Điểm trừ nhỏ nếu mình là người xem khó tính (Cần nâng tiếp từ tập sau):**
  1. Ở `B11` (`drawTextBehindSubject`), dù đã đẩy chữ `"DA BÉ THỞ"` lên trên chỏm tóc bé nhưng kiểu tóc buộc vểnh của bé vẫn chạm nhẹ giữa chữ `"BÉ"`; tập sau nếu muốn chữ 3 từ sau lưng chủ thể đọc sạch 100% ở cỡ `136px`, có thể chọn cụm từ 2 từ rộng ngang (`"THOÁNG MÁT"` / `"MÁT LƯNG"`) hoặc tăng nhẹ chiều cao nền trên đầu chủ thể thêm 5%.
  2. Ở `B08` khi nhắc *"nhỏ thêm một giọt nước"*, ảnh dùng `PHOTO_03` quần áo cotton gấp gọn với bông gòn rất đẹp nhưng chưa có cận cảnh giọt nước rơi thật trên mặt vải — tập sau nếu đụng phép thử giọt nước nên bổ sung thêm 1 mô hình PBR giọt nước thấm loang 24fps hoặc ảnh macro giọt nước thật để khớp 100% tai nghe ↔ mắt thấy.



### Tập `MB_S026_V11` (*Áo chống nắng 150k vs áo đạt chuẩn UPF 50+ giữa trưa nắng 40°C Việt Nam khác nhau ở điểm nào?* · `2026-12-16` · Đánh giá thực chiến đóng vai người xem: **9,7/10**)
- **Trải nghiệm người xem (Điểm ăn tiền đậm chất `MB` V11.0 Sunlit Kinfolk × Fast-Flash Myth-Bust):**
  - **Áp dụng ngay bài học tập trước thành công mỹ mãn:** Cụm chữ 2 từ rộng ngang **`"CHỐNG UV"`** ở `B11` (`drawTextBehindSubject`) nằm gọn hoàn toàn trong khoảng trời >40% phía trên vành mũ rộng vành, đọc rõ 100% không bị bất kỳ chi tiết nào che khuất!
  - **Mô hình thí nghiệm kéo căng & ướt mồ hôi (`MODEL_02` B06) tạo cú "à ha!" cực mạnh:** Nhìn thấy tận mắt tấm vải thật bị 2 kẹp nhôm phay kéo giãn khe dệt kèm vết thấm mồ hôi làm kim đồng hồ cơ PBR tụt thẳng từ `UPF 7` xuống `UPF 3` giúp mẹ Việt nhớ ngay lý do phải chọn áo phom rộng & khô nhanh.
  - **Thumbnail 100% ảnh chụp thực tế (`DÀY VẪN SẠM?`)** cực thu hút trên điện thoại (`390px` & `168×94px`): ảnh thật nắng xuyên qua vải mỏng + vòng đỏ + `✕` đối lập ảnh thật đội mũ che nắng rạng rỡ + `✓`, không còn 1 nét vẽ code nào.
  - **Âm thanh xoay vòng `Chill Wave` + giọng `Leda` `60,08s` (`4,13 w/s`, `-14,5 LUFS`)** rất mượt và dễ nghe, 6 cổng `qa_check.py` đạt `0 FAIL / 0 WARN`.
- **Điểm trừ nhỏ nếu mình là người xem khó tính (Cần nâng tiếp từ tập sau):**
  1. Ở cảnh mở đầu `B01` (`CLIP_03_sunny_street_walk.mp4`), khung phố châu Âu nắng sáng rất đẹp nhưng nếu săn được thêm clip người châu Á mặc áo khoác/che nắng giữa đường phố trưa hè sẽ tăng cảm giác "đúng trưa 40°C Việt Nam" ngay từ giây thứ 1.
  2. Khi vẽ sticker ngang như `mb_fit_pro.png`, cần luôn giữ đúng tỷ lệ gốc `naturalWidth / naturalHeight` ngay từ bản nháp đầu tiên (đã sửa kịp ở Preview Round 2) để không mất công chỉnh lại.



### Tập `MB_S027_V11` (*Quần áo mới thơm mùi vải: đừng vội mặc cho bé!* · `2026-12-17` · Đánh giá thực chiến đóng vai người xem: **9,8/10**)
- **Trải nghiệm người xem (Điểm ăn tiền đậm chất `MB` V11.0 Sunlit Kinfolk × 3-Layer Escalation):**
  - **Nhịp leo thang 3 tầng bằng chứng rất cuốn & dễ hiểu ngay khi tắt tiếng:** Đi từ mùi vải mới (`B01–B02`) → mặt cắt X-Ray đồng thau PBR soi màng hồ **Formaldehyde** (`Tầng 1/3`) → giọt mồ hôi hòa tan **thuốc nhuộm phân tán** thấm xuống biểu bì da bé (`Tầng 2/3`) → cảnh thật xưởng may + giá treo cửa hàng (`Tầng 3/3`) rồi bùng nổ ở cửa lồng máy giặt PBR lồng clip bọt nước thật rửa trôi **`~90%`** — cấu trúc khoa học chặt chẽ nhưng nhẹ nhàng, không dọa dẫm.
  - **Áp dụng triệt để bài học từ các tập trước:** Nền `B11` sau chữ **`"GIẶT SẠCH"`** dùng ảnh chồng vải linen sáng mờ thay vì nhân bản mặt chủ thể nên cực sang & thoáng 100%; toàn bộ thẻ/emoji/side-note khóa gọn trong **`x ≤ 890`** an toàn tuyệt đối với cột nút Shorts bên phải; Thumbnail `1080×1920` 100% ảnh chụp thực tế **`ĐỪNG MẶC LIỀN!`** đạt độ tương phản xuất sắc trên màn hình `390px`.
  - **Âm thanh xoay vòng `Lobby Time` (`-13,9 LUFS`) + giọng `Leda` `58,47s` (`4,09 w/s`)** rất dễ chịu, ấm áp và đúng khung vàng Shorts.
- **Điểm trừ nhỏ nếu mình là người xem khó tính (Cần nâng tiếp từ tập sau):**
  1. Trong `B04` & `B05` (SRT hiển thị), cụm `"thứ nhất là"` / `"thứ hai là"` tạo 2 `WARN` văn phong liệt kê nhỏ từ `qa_check.py` (dù nghe tai thật rất hợp cấu trúc 3 tầng); tập sau có thể viết mềm hơn thành `"Lớp đầu tiên là..."` / `"Lớp tiếp theo là..."` để đạt `0 WARN` tuyệt đối ở tầng SRT.
  2. Cảnh `B01` mở đầu dùng clip gấp vải trên bàn gỗ (`1280×720`) chuyển sang ảnh bodysuit em bé trên móc gỗ — rất đẹp nhưng nếu ở tập sau ưu tiên 100% clip `1080p/4K` ngay từ giây đầu tiên sẽ càng sắc nét hơn khi crop dọc `9:16`.



### Tập `MB_S028_V11` (*Trời nồm phơi đồ bé mãi không khô: 3 mẹo siêu nhanh!* · `2026-12-17` · Đánh giá thực chiến đóng vai người xem: **9,9/10**)
- **Trải nghiệm người xem (Điểm ăn tiền đậm chất `MB` V11.0 Sunlit Kinfolk × Tactile Side-by-Side Story):**
  - **Áp dụng 100% bài học từ `MB_S027_V11` cho kết quả sạch bóng cảnh báo:** 6/6 clip thật đều chuẩn `1080p` (`0` clip 720p), văn phong kể tự nhiên đạt **`0 FAIL / 0 WARN`** ở cả SRT lẫn Audio Timing, thời lượng `56,63s` (`4,06 w/s`) và `-14,2 LUFS` nghe cực kỳ êm tai.
  - **Tính thực chiến & độ gần gũi nhà Việt cực cao:** Cảnh mưa nồm đọng kính cửa sổ (`B01`), chiếc quạt trần xoay êm chuẩn nhà Việt (`B09`), mô hình mặt cắt cuộn khăn bông hút `~70%` nước thừa (`MODEL_02`) và hình vòm chữ V có luồng gió đối lưu mượt 24fps (`MODEL_03`) khiến mẹ miền Bắc xem xong muốn thử ngay lập tức.
  - **Cú kết `B11` (`KHÔ THOÁNG`) & Thumbnail `KHÔ NHANH / MÙA NỒM!` đạt đỉnh thẩm mỹ `MB`:** Bé cười rạng rỡ cutout sắc nét dưới chữ xanh rêu thoáng 100%, còn Thumbnail `1080×1920` 100% ảnh thật tương phản kính mưa ẩm ↔ dây phơi nắng đất nung bắt mắt ngay trong 0,2 giây trên điện thoại.
- **Điểm trừ nhỏ nếu mình là người xem khó tính (Cần nâng tiếp từ tập sau):**
  1. Ở cảnh kết `B12` (`CLIP_06` mẹ bầu mặc áo trắng trong phòng nắng), hình ảnh rất sáng đẹp nhưng nếu tập sau chọn được clip mẹ đang gấp đồ/ôm bé thực tế trong phòng khách Việt sẽ khớp 100% tuyệt đối với câu hỏi *"Nhà mẹ chống nồm phơi đồ bé bằng cách nào?"*.



### Tập `MB_S029_V11` (*Mẹ sau sinh mặc áo dài gọn dáng: đổi đúng 1 đường cổ!* · `2026-12-17` · Đánh giá thực chiến đóng vai người xem: **9,8/10**)
- **Trải nghiệm người xem (Điểm ăn tiền đậm chất `MB` V11.0 Sunlit Kinfolk × Split-Screen Battle):**
  - **Cảm giác "đúng áo dài Việt Nam" ngay từ giây đầu đến giây cuối:** Toàn bộ 5 ảnh nhân vật đều là ảnh chụp thật phụ nữ Việt mặc áo dài dưới nắng tự nhiên (từ áo dài trắng cổ trụ, hoa nhí cổ mở, tay raglan nón lá, áo dài hồng đất cổng cổ đến áo dài đèn lồng Hội An dịp Tết) — chạm đúng tâm lý mẹ Việt chuẩn bị lễ Tết mà không hề body-shaming hay khuyên ép bụng khó thở.
  - **3 Mô hình V10.6 Photorealistic cực đã mắt & tắt tiếng vẫn hiểu 100%:** Cú đối chiếu đường dẫn ánh mắt (`MODEL_01`), **thanh kéo gạt đồng thau PBR** kéo tỷ lệ chân từ `50%` lên `64%` (`MODEL_02`) và đèn studio soi phản xạ vải phi bóng hồng vs lụa cát kem lì rủ (`MODEL_03`) đều đồng bộ tuyệt đối chất giấy nắng *Sunlit Kinfolk*, không chút mùi AI.
  - **Hero `B11` (`GỌN DÁNG`) & Thumbnail `1080×1920` (`MẶC ÁO DÀI / SIÊU GỌN!`) đạt đỉnh thẩm mỹ:** Chữ xanh rêu lớn sau đầu nhân vật cutout thoáng 100%, vòng đỏ trên Thumbnail ôm trúng phóc cổ trụ cao, đọc hiểu trong 0,2 giây trên điện thoại.
- **Điểm trừ nhỏ nếu mình là người xem khó tính (Cần nâng tiếp từ tập sau):**
  1. Trong `B01` mở đầu (`CLIP_01` + `CLIP_02`), tủ quần áo là đồ thường ngày phương Tây chứ chưa có clip quay cận bàn tay mở tủ rút trực tiếp chiếc áo dài Việt Nam — ở các tập thời trang Việt sau nếu săn được clip bàn tay vuốt tà áo dài thật hoặc ghép PiP ảnh áo dài lồng ngay `B01` sẽ kéo độ liên tưởng lên 10/10 ngay tích tắc đầu tiên.
  2. Ở phần âm thanh `P5` (`0:40 → 0:58`), do quota key chuyển mượt từ `gemini-3.1-flash-tts-preview` sang `gemini-2.5-flash-preview-tts` (cùng giọng `Leda`) nên âm sắc đoạn kết hơi dịu hơn `P1–P4` một chút rất nhỏ (nghe vẫn tự nhiên và hợp đoạn kết tâm sự, nhưng lý tưởng nhất vẫn là giữ trọn 100% một phiên bản model duy nhất từ đầu tới cuối).



### Tập `MB_S030_V11` (*Mẹ dưới 1m55 chân dài hơn 5 cm nhờ quy tắc tỷ lệ 1/3!* · `2026-12-17` · Đánh giá thực chiến đóng vai người xem: **9,9/10**)
- **Trải nghiệm người xem (Điểm ăn tiền đậm chất `MB` V11.0 Sunlit Kinfolk × Visual Detective Board):**
  - **Cú đối chiếu "cùng 1 người mẫu Châu Á, cùng 1 bộ đồ" thuyết phục tuyệt đối:** Từ Thumbnail `CAO THÊM / 5 CM!` cho tới `MODEL_02` (`1:1` vs `1/3 – 2/3`), người xem thấy tận mắt đúng một cơ thể và một bộ áo nâu – quần đen thay đổi chiều cao thị giác ngoạn mục chỉ nhờ động tác sơ vin — không ai có thể cãi được!
  - **Áp dụng hoàn hảo bài học tập trước:** Toàn bộ 5/5 đoạn âm thanh thu liền mạch trên đúng 1 model `gemini-3.1-flash-tts-preview` (`Leda`, `60,71s`, `-13,8 LUFS`), âm sắc trong trẻo đồng nhất 100% từ giây đầu tới giây cuối; mẹo *French Tuck* che bụng dưới và **lưới camera `3×3` thật ở `B10`** cực thực tế, xem xong mẹ nào cũng muốn mở điện thoại soi gương thử ngay.
- **Điểm trừ nhỏ nếu mình là người xem khó tính (Cần nâng tiếp từ tập sau):**
  1. Ở `B12` kết thúc (`PHOTO_07` bộ đồ kem đồng màu bước đi dưới nắng), người mẫu có kiểu tóc tết dài hơi mang phong cách Âu–Mỹ nhẹ; ở các tập thời trang mẹ Việt kế tiếp, nếu ưu tiên giữ 100% nhân vật châu Á từ `B01` đến `B12` (kể cả cảnh kết 4 giây cuối) sẽ tạo cảm giác gần gũi tuyệt đối hơn nữa.


### Tập `MB_S031_V12` (*Mùa lạnh mặc 4 lớp cho bé vẫn ốm: lỗi ở quy tắc 3 lớp!* · `2026-12-21` · Đánh giá chuẩn thị trường V12.0 đóng vai người xem: **8,5/10**)
- **Điểm mạnh thực chiến (đậm chất `MB` V12.2 Clean Real-Footage Editorial):**
  - Toàn bộ mạch video cực kỳ sạch mắt, tự nhiên như video biên tập thủ công của creator thật (`84%` footage 4K/ảnh thật + `16%` 1 mô hình cắt lớp 3 tầng vải nền linen `#FAF6F0`, không còn cảm giác "AI làm" hay bị rối sticker/meme).
  - Giọng nữ **`Aoede`** (`gemini-3.1-flash-tts-preview`, `1.00×`, `56,31s`, `-14,0 LUFS`) ấm áp, đồng nhất 100% 1 model từ giây 0:00 đến cuối; phụ đề Kinetic highlight `#FFD60A` từng từ rất dễ bắt mắt khi xem tắt tiếng trên điện thoại.
  - Thumbnail `1080×1920` 100% ảnh thật mẹ & bé mặc áo nỉ mùa đông + 3 chữ **`SỜ SAU GÁY!`** cực rõ trong `0,2s` trên mobile.
- **3 điểm trừ thực tế cần cải thiện ở tập sau (`MB-S032`):**
  1. **`0:00–0:06.8` (`CLIP_01` & `CLIP_02`) & `0:36–0:40` (`CLIP_05`):** Các clip mùa đông mặc áo phao ngoài trời vẫn mang bối cảnh gia đình phương Tây (cảnh lá vàng/đồng cỏ châu Âu) hơn là không khí rét ẩm đặc trưng miền Bắc Việt Nam; ở các tập sau nên tiếp tục ưu tiên tìm thêm clip gia đình Châu Á trong nhà hoặc cận cảnh đồ len/cotton trung tính ngay từ giây đầu.
  2. **`0:14.1–0:17.8` (`PHOTO_02`):** Cảnh nhắc *"kiểm tra trong ba giây là sau gáy hoặc giữa ngực bé"* dùng ảnh mẹ bế bé lộ rõ vùng cổ/gáy nhưng chưa có cảnh **bàn tay thật của mẹ chạm trực tiếp lên sau gáy bé**; tập sau khi nhắc động tác kiểm tra bằng tay nên săn đúng clip/ảnh có hành động bàn tay thật chạm vào chi tiết đó.
  3. **Nhịp chuyển cảnh giữa các phân đoạn (`0:00–0:56`):** Bản dựng V12.2 này dùng hard-cut gọn sạch 100% giữa 15 phân đoạn (rất mượt, 0 giật khung), nhưng ở điểm chuyển từ ảnh thật (`PHOTO_04` `0:24.4`) vào mô hình cắt lớp `MODEL_01` và lúc thoát ra (`0:33.4`), nếu thêm 1 nhịp `0,18s` cross-dissolve hoặc slide nhẹ đồng bộ tiếng `whoosh` vải sẽ càng mềm mại hơn nữa.
