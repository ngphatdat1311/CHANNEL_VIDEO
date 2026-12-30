# LỘ TRÌNH & KỊCH BẢN CUỐN CHIẾU 2 TUẦN — LK · LINH KIỆN QUANH TA (Components Around Us)

> **Kỳ hạn:** `20/12/2026 – 02/01/2027` · **Chuẩn:** `12.1-2TUAN` · **Định mức:** `6 Short (9:16) + 2 Long (16:9)` · **Hệ sinh thái:** `SCIENCE_TECH (Hands-On Hardware Teardown · drawCutawayCalloutLeader · drawThermalFlowTube · BUILD_AUDIENCE 0 links)`

## 1. Bảng điều phối 8 video trong 2 tuần

| Tuần | Mã tập | Định dạng | Tiêu đề VI (Viral VN) | Kiểu kết V12 | Tông nhạc | Trạng thái |
|---:|---|---|---|---|---|---|
| Tuần 1 | `LK_NGAY_006` | SHORT 9:16 | Mổ bụng củ sạc 50 nghìn vs 500 nghìn: khác nhau kinh khủng! | Identity Split Debate | `serious` | `DONE_V12` |
| Tuần 1 | `LK_NGAY_007` | SHORT 9:16 | GaN là cái gì mà củ sạc 100W bé bằng nửa cục cũ? | Mic-Drop Punchline | `neutral` | `DONE_V12` |
| Tuần 1 | `LK_NGAY_008` | SHORT 9:16 | Bên trong bình siêu tốc: công tắc 2 nghìn tự ngắt khi nước sôi! | Seamless Loop | `playful` | `DONE_V12` |
| Tuần 1 | `LK_LONG_01` | **LONG 16:9** | Mổ bụng 5 linh kiện cứu mạng trong tủ điện & ổ cắm nhà bạn | Long Binge Bridge | `serious` | `DONE_V12` |
| Tuần 2 | `LK_NGAY_009` | SHORT 9:16 | Trong đầu cáp USB-C 100W có hẳn một con chip nhỏ xíu! | Mic-Drop Punchline | `neutral` | `PLANNED` |
| Tuần 2 | `LK_NGAY_010` | SHORT 9:16 | Tại sao bóng đèn LED rẻ tiền lại làm mắt bạn mỏi nhức? | Seamless Loop | `neutral` | `PLANNED` |
| Tuần 2 | `LK_NGAY_011` | SHORT 9:16 | Vì sao SSD rút điện để tủ 5 năm có thể mất sạch ảnh kỷ niệm? | Identity Split Debate | `serious` | `PLANNED` |
| Tuần 2 | `LK_LONG_02` | **LONG 16:9** | Mổ bụng chiếc Smartphone 2026: 6 linh kiện nhỏ bằng móng tay làm nên phép màu | Long Binge Bridge | `neutral` | `PLANNED` |

## 2.1. Kịch bản chi tiết — TUẦN 1 (20/12 – 26/12/2026)

### `LK_NGAY_006` — Mổ bụng củ sạc 50 nghìn vs 500 nghìn: khác nhau kinh khủng! (SHORT)
- **Xu hướng / Thời sự:** Cuối năm mua điện thoại/củ sạc nhanh nhiều — cực nhiều người mua nhầm củ sạc rẻ tiền dễ cháy nổ · **Trụ cột:** An toàn sạc & đồ công nghệ
- **Hook 0–2,5s:** "Cùng ghi sạc nhanh 65W, nhìn vỏ ngoài y chang nhau — nhưng mổ bụng củ sạc 50 nghìn đặt cạnh củ sạc chuẩn, bạn sẽ không bao giờ dám cắm hàng trôi nổi qua đêm nữa!"
- **Dàn ý kịch bản:**
  - 0–3s [HOOK]: Ảnh thật 2 bo mạch củ sạc đặt cạnh nhau: 1 bên trống huơ trống hoác, 1 bên dày đặc linh kiện bảo vệ.
  - 3–18s [SO SÁNH MỔ BỤNG]: Củ sạc chuẩn có đủ cầu chì nhiệt, tụ lọc nhiễu, biến áp cách ly đúng khoảng cách an toàn (creepage >= 6mm) giữa điện lưới 220V và đầu USB 5V–20V.
  - 18–38s [NGUY HIỂM CỦ SẠC RẺ]: Củ sạc nhái cắt sạch mạch lọc nhiễu, rút khoảng cách cách ly còn chưa tới 1mm và bỏ chip kiểm soát nhiệt — chỉ cần ẩm hoặc quá áp là điện 220V có thể đánh xuyên thẳng ra cáp sạc!
  - 38–50s [MẸO NHẬN BIẾT]: Kiểm tra trọng lượng, độ nóng khi sạc 30 phút và ký hiệu tiêu chuẩn an toàn thật (CE/UL/QC) — hoàn toàn không nhắc mua hàng hay link.
  - 50–55s [KẾT]: Bạn đang dùng củ sạc theo máy hay củ sạc GaN rời?
- **Hình ảnh (~60% thật / ~40% code):** 60% ảnh thật bo mạch teardown củ sạc/camera nhiệt + 40% drawCutawayCalloutLeader chỉ rõ khoảng cách cách ly 220V vs 5V.
- **Thumbnail thật 100%:** Ảnh thật 2 bo mạch sạc đặt song song + '50K vs 500K!'
- **Kiểu kết & Nhạc nền:** `Identity Split Debate` · `--tone serious`
- **Nguồn cần kiểm chứng:** IEC 62368-1 primary-secondary creepage/clearance safety standards & Ken Shirriff charger teardown studies

### `LK_NGAY_007` — GaN là cái gì mà củ sạc 100W bé bằng nửa cục cũ? (SHORT)
- **Xu hướng / Thời sự:** Công nghệ sạc nhanh GaN đang phổ biến rộng rãi 2026–2027 · **Trụ cột:** Linh kiện điện thoại
- **Hook 0–2,5s:** "Ngày xưa cục sạc laptop 100W nặng như cục gạch, giờ củ sạc GaN 100W bé xíu bỏ gọn túi quần — bên trong nó giấu vật liệu gì?"
- **Dàn ý kịch bản:**
  - 0–3s [HOOK]: Đặt cục sạc laptop gạch truyền thống cạnh củ sạc GaN bé xíu cùng công suất 100W.
  - 3–18s [VẬT LIỆU BÁN DẪN]: Củ sạc cũ dùng chip Silicon (Si) — đóng ngắt tần số thấp nên cần biến áp đồng và tụ điện cực to để trữ năng lượng.
  - 18–38s [CƠ CHẾ GaN]: Gallium Nitride (GaN) có độ rộng vùng cấm lớn hơn gấp 3 lần Silicon → chịu áp cao hơn, ít tỏa nhiệt hơn và đóng ngắt nhanh gấp nhiều lần, giúp thu nhỏ biến áp đồng đi hơn một nửa!
  - 38–50s [TWIST]: Ít nhiệt thừa hơn đồng nghĩa hiệu suất chuyển đổi cao hơn (~92–95%) và sạc chung được cả laptop lẫn điện thoại qua 1 cổng USB-C PD.
  - 50–55s [KẾT]: Một bước nhảy từ vật liệu bán dẫn đã giải phóng cái balo của bạn khỏi cục sạc nửa ký!
- **Hình ảnh (~60% thật / ~40% code):** 60% macro thật chip bán dẫn & củ sạc GaN + 40% mô hình so sánh kích thước biến áp Silicon vs GaN (drawCutawayCalloutLeader).
- **Thumbnail thật 100%:** Ảnh thật cục sạc gạch cạnh củ sạc bé xíu + 'BÍ MẬT GaN'
- **Kiểu kết & Nhạc nền:** `Mic-Drop Punchline` · `--tone neutral`
- **Nguồn cần kiểm chứng:** IEEE Power Electronics GaN vs Silicon bandgap (3.4 eV vs 1.1 eV) & switching frequency

### `LK_NGAY_008` — Bên trong bình siêu tốc: công tắc 2 nghìn tự ngắt khi nước sôi! (SHORT)
- **Xu hướng / Thời sự:** Mùa đông miền Bắc — nồi lẩu điện, bếp từ, bình siêu tốc hoạt động hết công suất cuối năm · **Trụ cột:** Gia dụng mùa đông
- **Hook 0–2,5s:** "Không có chip thông minh, không có cảm biến đắt tiền — làm sao ấm siêu tốc biết chính xác giây nào nước sôi 100°C để tự bật tách công tắc tắt điện?"
- **Dàn ý kịch bản:**
  - 0–3s [HOOK]: Macro thật công tắc ấm siêu tốc tự nảy 'tách!' ngay lúc nước sôi sùng sục.
  - 3–18s [CẤU TẠO BÊN TRONG]: Bên trong tay cầm có một ống rỗng dẫn hơi nước sôi đi thẳng xuống đáy, thổi vào một đĩa kim loại bé bằng đồng xu.
  - 18–38s [CƠ CHẾ ELI5]: Đó là đĩa lưỡng kim (2 lớp kim loại giãn nở khác nhau ép dính). Gặp hơi nước 100°C, 1 lớp giãn dài hơn khiến đĩa bật cong ngược 'tách!' một cái, gạt thẳng công tắc điện!
  - 38–50s [TWIST]: Nếu bạn ĐỔ QUÁ ĐẦY hoặc MỞ NẮP khi đun, hơi nước không đi xuống ống được nên ấm sẽ sôi hoài không chịu ngắt — cực kỳ tốn điện và dễ cháy cạn!
  - 50–55s [KẾT]: Đậy kín nắp khi đun nước siêu tốc nhé — 1 miếng kim loại 2 nghìn nhưng hoạt động bền cả chục năm!
- **Hình ảnh (~60% thật / ~40% code):** 60% clip thật ấm siêu tốc đun nước & mổ đế công tắc + 40% drawThermalFlowTube hơi nước đi xuống ống làm bật đĩa lưỡng kim.
- **Thumbnail thật 100%:** Ảnh thật mở bụng đáy ấm siêu tốc + 'CÔNG TẮC 2 NGHÌN'
- **Kiểu kết & Nhạc nền:** `Seamless Loop` · `--tone playful`
- **Nguồn cần kiểm chứng:** Bimetallic strip thermostat physics in electric kettles (Strix/Otter control mechanism)

### `LK_LONG_01` — Mổ bụng 5 linh kiện cứu mạng trong tủ điện & ổ cắm nhà bạn (LONG)
- **Xu hướng / Thời sự:** An toàn điện cuối năm & chuẩn bị dọn nhà đón Tết 2027 (BUILD_AUDIENCE — 100% kiến thức kỹ thuật, 0 link) · **Trụ cột:** Teardown thiết bị điện gia đình
- **Hook 0–2,5s:** "Một cú chập điện hay rò điện máy nước nóng chỉ mất 0,2 giây để gây nguy hiểm tính mạng — đây là 5 linh kiện âm thầm đứng gác 24/7 trong ngôi nhà bạn và cách test chúng chỉ bằng 1 nút bấm."
- **Dàn ý kịch bản:**
  - Chương 1 [0:00–1:30]: Hook 1 nút bấm 'T' nhỏ xíu trên aptomat nhà bạn mà 90% gia đình chưa từng bấm thử.
  - Chương 2 [1:30–3:45]: MCB (Aptomat chống quá tải/ngắn mạch) — 2 cơ chế cắt: thanh lưỡng kim cắt chậm khi quá tải & cuộn dây điện từ cắt trong 0,01s khi chập mạch.
  - Chương 3 [3:45–6:00]: RCCB / RCBO (Aptomat chống giật 30mA) — cuộn cảm biến so dòng đi và dòng về; rò chỉ 30mA qua cơ thể là ngắt điện trong 30 mili-giây!
  - Chương 4 [6:00–8:00]: Dây nối đất (PE) & Chân thứ 3 trên phích cắm — vì sao bẻ bỏ chân thứ 3 của máy giặt/bình nóng lạnh lại cực kỳ dại dột?
  - Chương 5 [8:00–10:00]: Cầu chì nhiệt & Ổ cắm thanh đồng nguyên khối vs thanh sắt mạ mỏng (dễ lỏng chân sinh tia lửa cháy ổ cắm mùa lạnh dùng bếp lẩu/máy sưởi).
  - Kết [10:00–11:00]: Checklist 2 phút tự kiểm tra tủ điện gia đình cuối năm (nút Test hàng tháng).
- **Hình ảnh (~60% thật / ~40% code):** 60% ảnh thật tủ điện, MCB, RCBO, mổ ổ cắm thanh đồng + 40% 7 mô hình PBR mạch điện & cảm biến dòng rò.
- **Thumbnail thật 100%:** 3 mẫu A/B 16:9: (A) Tay chỉ nút Test trên aptomat + 'BẤM NGAY KẺO MUỘN', (B) Mổ bụng ổ cắm cháy đen + '5 LINH KIỆN CỨU MẠNG', (C) Phích cắm 3 chân + 'ĐỪNG BẺ CHÂN NÀY!'
- **Kiểu kết & Nhạc nền:** `Long Binge Bridge` · `--tone serious`
- **Nguồn cần kiểm chứng:** IEC 60898 (MCB) & IEC 61008/61009 (RCCB/RCBO 30mA tripping curve < 40ms)

## 2.2. Kịch bản chi tiết — TUẦN 2 (27/12/2026 – 02/01/2027)

### `LK_NGAY_009` — Trong đầu cáp USB-C 100W có hẳn một con chip nhỏ xíu! (SHORT)
- **Xu hướng / Thời sự:** Cáp sạc USB-C dùng chung mọi thiết bị 2026–2027 · **Trụ cột:** Linh kiện điện thoại
- **Hook 0–2,5s:** "Hai sợi cáp USB-C nhìn bên ngoài giống hệt nhau, nhưng 1 sợi sạc được laptop 100W còn sợi kia cắm vào chỉ nhảy tối đa 60W — bí mật nằm ở con chip bé bằng hạt mè trong đầu cắm!"
- **Dàn ý kịch bản:**
  - 0–3s [HOOK]: Macro thật 2 đầu cắm USB-C + kính lúp soi mạch chip E-Marker nhỏ xíu bên trong.
  - 3–18s [CƠ CHẾ]: Theo chuẩn USB Power Delivery, dòng điện trên 3A (trên 60W) bắt buộc cáp phải gắn chip E-Marker để 'báo danh' với củ sạc rằng dây đồng bên trong đủ dày chịu tải 5A.
  - 18–38s [BẢO VỆ AN TOÀN]: Nếu cáp không có chip E-Marker, củ sạc 100W sẽ tự khóa trần ở 60W để sợi dây mỏng không bị nóng chảy gây cháy!
  - 38–50s [TWIST]: Đó cũng là lý do cùng 1 củ sạc xịn mà đổi sang sợi cáp rẻ tiền thì tốc độ sạc tụt thê thảm.
  - 50–55s [KẾT]: Nhỏ như hạt mè nhưng quyết định cả tốc độ lẫn độ an toàn của chiếc laptop!
- **Hình ảnh (~60% thật / ~40% code):** 60% macro thật đầu cắm USB-C/mạch teardown + 40% drawCutawayCalloutLeader sơ đồ bắt tay USB-PD giữa củ sạc – chip E-Marker – laptop.
- **Thumbnail thật 100%:** Ảnh macro đầu cắm USB-C mở vỏ thấy chip nhỏ + 'CHIP HẠT MÈ!'
- **Kiểu kết & Nhạc nền:** `Mic-Drop Punchline` · `--tone neutral`
- **Nguồn cần kiểm chứng:** USB-IF USB Power Delivery specification (E-Marker required for >3A / 100W–240W EPR cables)

### `LK_NGAY_010` — Tại sao bóng đèn LED rẻ tiền lại làm mắt bạn mỏi nhức? (SHORT)
- **Xu hướng / Thời sự:** Đèn LED trang trí & bóng đèn chiếu sáng mùa cuối năm · **Trụ cột:** Linh kiện quanh ta
- **Hook 0–2,5s:** "Hai bóng đèn LED nhìn bằng mắt thường sáng trắng như nhau — nhưng chỉ cần bật camera điện thoại quay chậm lại, bạn sẽ thấy sự thật khiến mắt mình nhức mỏi mỗi tối!"
- **Dàn ý kịch bản:**
  - 0–3s [HOOK]: Quay thật màn hình điện thoại chĩa vào 2 bóng đèn LED: 1 bóng sọc đen chạy rần rần, 1 bóng đứng im mượt mà.
  - 3–18s [BÊN TRONG MẠCH]: Điện lưới xoay chiều đổi chiều 100 lần mỗi giây. Bóng LED xịn có bộ nguồn Driver (tụ lọc + IC ổn dòng) biến thành dòng một chiều phẳng lỳ.
  - 18–38s [CẮT GIẢM CỦA BÓNG RẺ]: Bóng giá rẻ bỏ qua tụ lọc chuẩn, khiến đèn chớp tắt 100 lần/giây (nhấp nháy tần số cao — Flicker). Mắt không thấy bằng ý thức nhưng cơ mống mắt và não vẫn phải gồng theo liên tục gây mỏi mắt, đau đầu!
  - 38–50s [MẸO TEST 3 GIÂY]: Chỉ cần mở camera điện thoại ở chế độ quay chậm (Slow-mo) chiếu gần bóng đèn — không thấy sọc chạy là mạch nguồn ổn định.
  - 50–55s [KẾT]: Tối nay thử mở camera test ngay đèn bàn học nhà bạn xem có bị sọc không nhé!
- **Hình ảnh (~60% thật / ~40% code):** 60% clip thật test camera slow-mo trên bóng LED + 40% đồ họa sóng dòng điện gợn sóng 100Hz vs dòng phẳng DC.
- **Thumbnail thật 100%:** Ảnh màn hình điện thoại chụp bóng đèn có sọc đen + 'TEST NGAY 3 GIÂY!'
- **Kiểu kết & Nhạc nền:** `Seamless Loop` · `--tone neutral`
- **Nguồn cần kiểm chứng:** IEEE Std 1789-2015 LED flicker biological effects & constant-current LED driver topology

### `LK_NGAY_011` — Vì sao SSD rút điện để tủ 5 năm có thể mất sạch ảnh kỷ niệm? (SHORT)
- **Xu hướng / Thời sự:** Cuối năm sao lưu ảnh/video 2026 — chọn SSD vs ổ cứng HDD hay USB · **Trụ cột:** Linh kiện máy tính & lưu trữ
- **Hook 0–2,5s:** "Cuối năm copy hết ảnh gia đình 2026 vào ổ SSD rồi cất kỹ trong tủ khóa lại cho an toàn — nghe rất hợp lý, nhưng hiểu cấu tạo bên trong chip nhớ bạn sẽ giật mình!"
- **Dàn ý kịch bản:**
  - 0–3s [HOOK]: Cảnh thật ổ SSD tháo rời đặt vào hộp cất tủ.
  - 3–18s [CƠ CHẾ CHIP NAND]: Khác với đĩa từ HDD lưu dữ liệu bằng từ tính, ổ SSD và USB lưu dữ liệu bằng cách 'nhốt electron' bên trong các ô nhớ siêu nhỏ (Floating Gate / Charge Trap).
  - 18–38s [HIỆN TƯỢNG RÒ ĐIỆN]: Nếu rút điện để không trong nhiều năm (đặc biệt ở nơi nóng ẩm 35–40°C như Việt Nam), các electron bị nhốt sẽ rò dần qua lớp cách điện — dữ liệu bắt đầu hỏng mà không hề rơi vỡ!
  - 38–50s [QUY TẮC AN TOÀN]: Chuẩn công nghiệp JEDEC cho biết ổ SSD tiêu dùng lưu trữ nguội ở nhiệt độ cao chỉ đảm bảo dữ liệu từ 1–2 năm — hãy cắm nguồn vài tháng/lần và luôn sao lưu quy tắc 3-2-1 (SSD + HDD/Cloud).
  - 50–55s [KẾT]: Ảnh kỷ niệm cả năm 2026 bạn đang cất ở đâu — ổ cứng rời, USB hay Cloud?
- **Hình ảnh (~60% thật / ~40% code):** 60% clip thật ổ SSD/HDD/USB trên bàn làm việc + 40% mô hình ô nhớ NAND nhốt electron và tốc độ rò theo nhiệt độ.
- **Thumbnail thật 100%:** Ảnh thật ổ SSD mở nắp lộ chip nhớ + 'ĐỂ TỦ = MẤT ẢNH?'
- **Kiểu kết & Nhạc nền:** `Identity Split Debate` · `--tone serious`
- **Nguồn cần kiểm chứng:** JEDEC JESD218B/JESD219 solid-state drive unpowered data retention vs temperature

### `LK_LONG_02` — Mổ bụng chiếc Smartphone 2026: 6 linh kiện nhỏ bằng móng tay làm nên phép màu (LONG)
- **Xu hướng / Thời sự:** Hiểu toàn diện bên trong chiếc Smartphone hiện đại (kiến thức kỹ thuật thuần túy, 0 link) · **Trụ cột:** Mổ xẻ công nghệ 2027
- **Hook 0–2,5s:** "Dày chưa tới 8 mi-li-mét nhưng nhét gọn cả một phòng thí nghiệm: từ ống tản nhiệt buồng hơi chứa nước thật, mô-tơ rung tuyến tính đến ống kính tiềm vọng gập ánh sáng 90 độ."
- **Dàn ý kịch bản:**
  - Chương 1 [0:00–1:30]: Hook mở nắp lưng smartphone hiện đại — mật độ linh kiện dày đặc không dư 1 milimet.
  - Chương 2 [1:30–3:30]: Buồng hơi tản nhiệt (Vapor Chamber) — có chất lỏng bốc hơi và ngưng tụ thật bên trong điện thoại để hạ nhiệt chip!
  - Chương 3 [3:30–5:30]: Camera tiềm vọng (Periscope) & chống rung quang học OIS dùng nam châm siêu nhỏ đẩy thấu kính hàng trăm lần/giây.
  - Chương 4 [5:30–7:30]: Pin Silicon-Carbon thế hệ mới 2026 — vì sao dung lượng nhảy lên 6.000–7.000 mAh mà máy vẫn mỏng?
  - Chương 5 [7:30–9:30]: Con quay hồi chuyển MEMS khắc trên silicon nhỏ hơn sợi tóc & cảm biến vân tay siêu âm dưới màn hình.
  - Kết [9:30–10:45]: Tổng hợp 6 kỳ quan cơ khí siêu nhỏ ngay trong túi quần bạn.
- **Hình ảnh (~60% thật / ~40% code):** 60% ảnh/clip macro teardown smartphone, chip, ống kính + 40% 8 mô hình cắt lớp PBR (Vapor Chamber, OIS, MEMS, pin Silicon-Carbon).
- **Thumbnail thật 100%:** 3 mẫu A/B 16:9: (A) Điện thoại mở nắp lộ bo mạch nét căng + 'MỔ BỤNG 2026', (B) Cụm camera tiềm vọng phóng đại + 'GẬP ÁNH SÁNG 90°', (C) Viên pin mỏng 7000mAh + 'PIN MỚI CÓ GÌ?'
- **Kiểu kết & Nhạc nền:** `Long Binge Bridge` · `--tone neutral`
- **Nguồn cần kiểm chứng:** Vapor chamber phase-change cooling, MEMS gyroscope structure, Silicon-Carbon anode energy density
