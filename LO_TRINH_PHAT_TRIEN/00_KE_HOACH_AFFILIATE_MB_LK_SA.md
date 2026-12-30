# KẾ HOẠCH LÊN LẠI LỘ TRÌNH 3 KÊNH AFFILIATE — MB · LK · SA (ĐÃ DUYỆT 01/12/2026)

> Mục đích: chuyển 1.500 tập (3 kênh × 500) từ hướng **giáo dục thuần** sang **giáo dục có gắn quyết định mua hàng**, theo tâm lý người mua. Video vẫn phải có ích kể cả khi người xem không mua.
> **Tiến độ:** ✅ Đã áp đủ 5 đợt (tập 1–500) vào lộ trình ngày 01/12/2026. MB tập 1–5 đã làm xong trước đó nên giữ nguyên. Bản lộ trình trước mỗi đợt: `04_LUU_TRU/LO_TRINH_AFF_TRUOC_DOT1…5_20261201.zip`.
> **⏸ Giai đoạn hiện tại (chủ kênh chốt 01/12/2026): XÂY KÊNH TRƯỚC.** Khoảng 3–4 tháng đầu MB, LK, SA làm video giá trị như kênh thường — **chưa gắn link, chưa gắn giỏ hàng, chưa cần dòng công bố affiliate**. Các cột giai đoạn/nhóm hàng/link trong lộ trình là kế hoạch để dành. Khi muốn bật, chỉ cần nói với AI "bật gắn link affiliate" (đổi `links_enabled` thành `true` trong `02_HE_THONG/config/design_tokens.json`).

---

## 1. Chẩn đoán lộ trình hiện tại

| Kênh | Hiện trạng | Mức gắn được link | Vấn đề chính |
|---|---|---|---|
| **MB** Mẹ Bé Mặc Đẹp | 500 tập về vải, dáng, giặt giũ, an toàn đồ trẻ em, giày dép, phối màu. Đã làm 5 tập (S001–S005). | **Cao**: gần như tập nào cũng gắn với một nhóm hàng (quần áo, túi ngủ, giày, nước giặt…) | Đa số là "mẹo hay", chưa trả lời câu hỏi "mua cái nào, chọn thế nào, ai không cần mua". |
| **LK** Linh Kiện Quanh Ta | 500 tập "mổ xẻ bên trong": 57% là kiểu tò mò "bên trong có gì" (túi khí, đèn chân không, chip…). Chưa làm tập nào. | **Thấp–trung bình**: khoảng một nửa là đồ người xem tự mua được (sạc, cáp, tai nghe, đồ gia dụng). Phần còn lại là công nghiệp, ô tô, chip — không có gì để bán. | Rất hay nhưng người xem xong không có bước mua tiếp theo. |
| **SA** Đọc Sách Cùng Mình | 500 tập: khoảng 45% gắn với một cuốn sách cụ thể; 55% là hiệu ứng tâm lý, thí nghiệm, triết học không gắn sách. Chưa làm tập nào. | **Trung bình**: tập có tên sách thì gắn link tự nhiên; tập hiệu ứng tâm lý thì không. | Thiếu các góc người mua sách thật sự cần: đọc cuốn nào trước, bản dịch nào, ai không nên đọc. |

*(Tỷ lệ trên là ước tính theo nhóm chủ đề, chưa đếm từng tập.)*

---

## 2. Nguyên tắc chung cho cả 3 kênh

1. **Giữ nguyên khung:** mã tập, số thứ tự, vị trí 450 Shorts + 50 Long, 5 tập MB đã làm. Chỉ đổi tên tập, góc nội dung, hook và bối cảnh hình.
2. **Tận dụng ý tưởng cũ:** mỗi tập cũ được xếp vào 1 trong 3 loại:
   - **Giữ** (đã gắn được với việc mua);
   - **Đổi góc** (giữ chủ đề, thêm câu hỏi mua hàng — ví dụ "bên trong sạc GaN có gì" → "sạc GaN khi nào đáng tiền");
   - **Thay** (không có gì để bán và không đổi góc được).
3. **Phễu người mua cho 450 Shorts:**

   | Giai đoạn | Người xem đang… | MB | LK | SA |
   |---|---|---:|---:|---:|
   | Nhận biết | thấy một vấn đề, chưa định mua | 35% | 30% | 45–50% |
   | Cân nhắc | so sánh loại, tìm cách chọn | 35% | 35% | ~25% |
   | Định mua | xem kỹ 1 sản phẩm/1 cuốn | 20% | 25% | ~15% |
   | Quyết định | sắp mua, cần chốt | 10% | 10% | ~10% |

   *Điều chỉnh 01/12/2026 (chủ kênh duyệt): SA giữ 45–50% tập Nhận biết thay vì 40%, để giữ các tập ý tưởng sách và hiệu ứng tâm lý kéo người xem mới.*

4. **50 Video Dài = cẩm nang mua hàng bền lâu** (danh sách đồ cần mua, so sánh cả nhóm hàng, lộ trình đọc), dễ được tìm kiếm trên YouTube nhiều năm.
5. **Xoay vòng 20 góc nội dung**, không 2 tập liền nhau cùng góc: vấn đề sản phẩm giải quyết, sai lầm khi mua, tính năng bị hiểu sai, so sánh, cẩm nang chọn mua, hướng dẫn dùng, ưu – nhược, cho người mới, tiết kiệm, tiết kiệm thời gian, tiết kiệm chỗ, độ bền, bảo quản, hỏi đáp, đập tan lời đồn, lựa chọn thay thế, tình huống dùng thật, khung ra quyết định, **ai KHÔNG nên mua**, mùa mua sắm.
6. **Tập nhắc sản phẩm cụ thể** sẽ được đánh dấu "cần brief": AI chỉ làm khi bạn đã đưa `SAN_PHAM_BRIEF.json` (tên, link, ảnh tự chụp). Tập không cần brief thì nói về **nhóm hàng**, không nêu tên sản phẩm.
7. **Ngân hàng tập theo mùa mua sắm** (đánh dấu để AI xếp gần đúng ngày):
   - VI: 9.9 · 10.10 · 11.11 · 12.12 · Tết · 8/3 · 1/6 · 20/10 · tựu trường (tháng 8).
   - EN: Prime Day (tháng 7) · Black Friday / Cyber Monday · Back to School · Christmas.
8. **Giữ khoảng 15% tập "thuần giá trị"** (không gắn link) để kênh không giống kênh bán hàng và vẫn kéo người theo dõi mới.

### Trường dữ liệu mới thêm vào mỗi tập
`funnel_stage` (giai đoạn phễu) · `angle` (góc nội dung) · `product_category` (nhóm hàng) · `needs_brief` (có, nếu nhắc sản phẩm cụ thể) · `season` (nếu là tập theo mùa) · `link_plan` (link đặt ở đâu trên từng nền tảng).

---

## 3. Kế hoạch từng kênh

### MB · Mẹ Bé Mặc Đẹp — "người chị chọn đồ giỏi, nói thật"
- **Trụ cột mới ↔ nhóm hàng:**
  1. Đồ sơ sinh & 0–2 tuổi (body, khăn quấn, túi ngủ, mũ, bao tay)
  2. Đồ trẻ 2–10 tuổi (đồ đi học, đồ bơi, đồ thể thao)
  3. Đồ mẹ bầu & sau sinh (áo cho con bú, quần bầu, đồ mặc nhà)
  4. Giày dép & phụ kiện (giày tập đi, dép, mũ chống nắng)
  5. Chất liệu & kiểm hàng (cotton, muslin, sợi tre, linen — đọc nhãn)
  6. Giặt giũ & bảo quản (nước giặt, túi giặt, móc phơi)
  7. Phối đồ & tủ đồ tối giản cho mẹ
- **Long (50):** danh sách đồ sơ sinh theo ngân sách, tủ đồ theo từng độ tuổi, so sánh khăn quấn/túi ngủ, đồ đi học đầu năm, đồ mẹ sau sinh.
- **Mùa mạnh nhất:** 1/6, tựu trường, Tết, 8/3, 20/10.
- **An toàn (bắt buộc):** không khẳng định "chống dị ứng / an toàn tuyệt đối / kháng khuẩn" nếu không có nguồn; không gợi ý tư thế ngủ, quấn chặt hay đồ có dây; không dùng nỗi sợ của mẹ để bán hàng.

### LK · Linh Kiện Quanh Ta — "mổ xẻ để mua đúng"
- **Định vị mới:** giữ chất "nhìn xuyên vỏ máy", nhưng mỗi tập kết bằng **cách chọn mua / đọc thông số / tránh hàng kém**.
- **Trụ cột mới ↔ nhóm hàng:**
  1. Sạc, cáp, sạc dự phòng
  2. Tai nghe & loa
  3. Điện thoại & phụ kiện
  4. Đồ gia dụng nhà bếp (nồi chiên không dầu, nồi cơm, ấm, máy xay)
  5. Nhà thông minh & an ninh (camera, ổ cắm thông minh, đèn)
  6. Máy tính & lưu trữ (ổ cứng di động, thẻ nhớ, chuột, bàn phím)
  7. Phụ kiện xe (camera hành trình, sạc ô tô, bơm lốp mini)
- **Phần bị thay:** khoảng 150–200 tập công nghiệp, ô tô hạng nặng, chip thuần lý thuyết, được chuyển sang các nhóm hàng trên. Các tập chip/RAM/SSD được đổi góc thành "chọn mua".
- **Long (50):** cách đọc hộp sạc dự phòng, so sánh cả nhóm tai nghe chống ồn, chọn camera an ninh, bộ đồ bếp điện cho căn hộ nhỏ.
- **Mùa mạnh nhất:** 11.11, 12.12, Black Friday, tựu trường (laptop, phụ kiện).
- **An toàn:** không hướng dẫn mở thiết bị cắm điện, pin lithium hay lò vi sóng; thông số phải đúng mã model.

### SA · Đọc Sách Cùng Mình — "đọc đúng cuốn, đúng lúc"
- **Định vị mới:** mỗi tập gắn với **1 cuốn sách thật** (hoặc 1 bộ sách). Các hiệu ứng tâm lý được giữ, nhưng dẫn về cuốn sách gốc đã nói về nó (ví dụ Thí nghiệm Kẹo Dẻo → sách *The Marshmallow Test* của Walter Mischel).
- **Trụ cột mới:**
  1. 1 ý tưởng đắt giá từ 1 cuốn
  2. Nên đọc cuốn nào trước (A hay B)
  3. Ai nên / không nên đọc
  4. Lộ trình đọc theo chủ đề
  5. Văn học kinh điển đọc lại
  6. Tiểu sử đáng đọc
  7. Cách đọc (sách giấy / sách nói / máy đọc sách, ghi chú, nhớ lâu)
- **Long (50):** "đọc gì sau cuốn X", tủ sách khởi đầu theo ngân sách, lộ trình 12 cuốn theo chủ đề, phân tích sâu 1 cuốn kinh điển.
- **Mùa mạnh nhất:** Ngày Sách Việt Nam (21/4), tựu trường, Tết (sách làm quà), Black Friday.
- **Bản quyền:** chỉ bình luận và trích ngắn có ghi nguồn; tên bản dịch và nhà xuất bản phải kiểm chứng; không nói "mình đã đọc" nếu bạn chưa xác nhận.

---

## 4. Tập mẫu để bạn duyệt văn phong (10 tập/kênh)

### MB
| Mã | Giai đoạn · Góc | Nhóm hàng | Tiêu đề VI | Tiêu đề EN |
|---|---|---|---|---|
| S006 *(đổi góc)* | Nhận biết · sai lầm khi dùng | nước giặt đồ bé | Vết sữa ố vàng trên áo bé: hỏng từ bước nước nóng | Milk Stains on Baby Clothes? Skip the Hot Water |
| S010 *(đổi góc)* | Cân nhắc · cẩm nang chọn | giày tập đi | 3 phép thử đế giày tập đi ngay tại cửa hàng | 3 Quick Tests to Pick Your Baby's First Shoes |
| S011 *(giữ)* | Cân nhắc · tính năng bị hiểu sai | túi ngủ | Túi ngủ cho bé: đọc chỉ số TOG trước khi bấm mua | Baby Sleep Sack TOG: Read This Before You Buy |
| mới | Nhận biết · tính năng bị hiểu sai | body suit | Vai áo body chồng mí có công dụng mẹ ít biết | The Envelope Shoulders on Onesies Have a Secret Job |
| mới | Quyết định · sai lầm khi mua | đồ sơ sinh | Mua đồ size sơ sinh: tưởng cần mà dễ phí nhất | Skip Newborn Size? What to Buy Before Baby Arrives |
| mới | Cân nhắc · so sánh | khăn quấn | Khăn muslin hay cotton thường: cái nào thoáng hơn mùa nồm? | Muslin vs Cotton Swaddles: Which Breathes Better? |
| mới | Cân nhắc · tính năng | áo chống nắng mẹ | Áo chống nắng UPF 50+: con số đó thật ra chặn cái gì? | UPF 50+ Explained: What Sun-Protective Shirts Block |
| mới | Định mua · so sánh | áo cho con bú | 4 kiểu áo cho con bú: kiểu nào kín đáo nhất khi ra ngoài? | Nursing Tops Compared: Which Opening Is Most Discreet? |
| mới | Nhận biết · ai không nên mua | bộ liền chân | Bộ ngủ liền tất: khi nào không đáng mua cho bé | Footed Sleepers: When They're Not Worth It |
| Long | Quyết định · cẩm nang theo ngân sách | đồ sơ sinh | Sắm đồ sơ sinh trọn bộ tiết kiệm: danh sách thật sự cần | Newborn Clothes on a Budget: The Only List You Need |

### LK
| Mã | Giai đoạn · Góc | Nhóm hàng | Tiêu đề VI | Tiêu đề EN |
|---|---|---|---|---|
| 005 *(đổi góc)* | Định mua · đáng tiền không | sạc GaN | Sạc GaN: khi nào đáng tiền, khi nào không cần | GaN Chargers: When They're Worth the Extra Money |
| mới | Nhận biết · đập tan lời đồn | sạc dự phòng | Sạc dự phòng 20.000mAh mà sạc được ít lần hơn bạn nghĩ | Why a 20,000mAh Power Bank Gives You Fewer Charges |
| mới | Quyết định · hướng dẫn | sạc dự phòng | Sạc dự phòng lên máy bay: tính quy tắc 100Wh trong 10 giây | Power Banks on Planes: The 100Wh Rule in 10 Seconds |
| 011 *(đổi góc)* | Cân nhắc · tính năng bị hiểu sai | cáp USB-C | Cáp USB-C giống hệt, sạc nhanh chậm khác nhau vì 1 con chip | Same USB-C Cable, Different Speeds: The 5A Chip |
| mới | Nhận biết · đập tan lời đồn | củ sạc | Củ sạc 65W có làm hỏng điện thoại chỉ nhận 20W? | Will a 65W Charger Hurt Your 20W Phone? |
| 009 *(đổi góc)* | Định mua · giới hạn | tai nghe chống ồn | Tai nghe chống ồn bó tay với loại tiếng ồn nào? | What Noise-Canceling Earbuds Can't Block |
| mới | Cân nhắc · sai lầm khi mua | nồi chiên không dầu | Nồi chiên không dầu: số lít trên hộp và số lít dùng được | Air Fryer Capacity: The Liters That Actually Count |
| mới | Nhận biết · an toàn | ổ cắm thông minh | Những thứ không bao giờ nên cắm vào ổ cắm thông minh | Never Plug These Into a Smart Plug |
| mới | Cân nhắc · so sánh | camera an ninh | Camera trong nhà 2K và 1080p: khác thật sự lúc ban đêm | 2K vs 1080p Home Cameras: The Night-Vision Truth |
| Long | Quyết định · cẩm nang | sạc dự phòng | Đọc hộp sạc dự phòng: 7 thông số quyết định mua đúng | How to Read a Power Bank Box: 7 Specs That Matter |

### SA
| Mã | Giai đoạn · Góc | Sách | Tiêu đề VI | Tiêu đề EN |
|---|---|---|---|---|
| S001 *(đổi góc)* | Nhận biết · giá trị cốt lõi | Atomic Habits | Bận quá? Đọc đúng 1 chương này của Atomic Habits | Atomic Habits: The One Chapter to Read If You're Busy |
| mới | Định mua · ai nên/không nên đọc | Nhà Giả Kim | Nhà Giả Kim: ai đọc thấy đổi đời, ai thấy nhạt | The Alchemist: Who Loves It and Who Finds It Empty |
| mới | Cân nhắc · chọn phiên bản | Đắc Nhân Tâm | Đắc Nhân Tâm đọc lần đầu: chọn bản dịch nào? | How to Win Friends: Which Edition Should You Read? |
| mới | Định mua · hướng dẫn đọc | Tư Duy Nhanh và Chậm | Tư Duy Nhanh và Chậm khó nhằn? Lộ trình đọc 3 tuần | Thinking, Fast and Slow: A 3-Week Reading Plan |
| mới | Cân nhắc · so sánh | Sapiens / Homo Deus | Sapiens hay Homo Deus: nên đọc cuốn nào trước? | Sapiens or Homo Deus: Which Should You Read First? |
| S004 *(đổi góc)* | Nhận biết · đập tan lời đồn | The Marshmallow Test | Thí nghiệm Kẹo Dẻo: chính cuốn sách gốc nói khác lời đồn | The Marshmallow Test Book Says Something Different |
| mới | Cân nhắc · chọn định dạng | sách giấy / sách nói / máy đọc sách | Sách giấy, sách nói hay máy đọc sách: chọn theo cách bạn đọc | Audiobook, Paper or E-reader? Pick by How You Read |
| mới | Quyết định · đúng thời điểm | Đi Tìm Lẽ Sống | Có nên đọc Đi Tìm Lẽ Sống khi đang buồn? | Read Man's Search for Meaning on a Bad Day? |
| mới | Quyết định · tiết kiệm | tủ sách khởi đầu | Tủ sách 5 cuốn cho người mới bắt đầu đọc | A 5-Book Starter Shelf for New Readers |
| Long | Cân nhắc · lộ trình | sau Đắc Nhân Tâm | Đọc gì sau Đắc Nhân Tâm: lộ trình 12 cuốn kỹ năng sống | What to Read After How to Win Friends: 12 Books |

*(Tên bản dịch, tiêu chuẩn TOG, quy tắc 100Wh và mọi số liệu sẽ được kiểm chứng nguồn khi làm từng tập — trong bảng mẫu chỉ là tiêu đề.)*

---

## 5. Cách triển khai sau khi bạn duyệt
1. Đợt 1: viết lại tập 1–100 của cả 3 kênh (giữ / đổi góc / thay), thêm các trường mới, chạy kiểm tra 0 trùng lặp. Bạn xem lướt bản Word.
2. Đợt 2–5: lần lượt tập 101–500, mỗi đợt dùng góp ý của đợt trước.
3. Sau mỗi đợt: chạy `sync_all.py` để cập nhật JSON, Markdown, Word và nhật ký kênh.

## 6. Bạn cần quyết
1. Tỷ lệ phễu và mức giữ ~15% tập "thuần giá trị" như trên có ổn không?
2. Bản EN gắn link affiliate của chương trình nào (ví dụ Amazon Associates, TikTok Shop US/UK), hay tạm thời EN chưa gắn link?
3. Với LK: đồng ý thay khoảng 150–200 tập công nghiệp / ô tô hạng nặng không bán được hàng?
