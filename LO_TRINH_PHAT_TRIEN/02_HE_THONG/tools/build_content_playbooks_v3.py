#!/usr/bin/env python3
"""
build_content_playbooks_v3.py — Generates 10 completely bespoke V3 Content & Retention Playbooks
into `01_KENH/<CODE>_<NAME>/CONFIG/content_playbook_v3.md` (1 per Standalone Channel Pod).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SYS_DIR = ROOT / "02_HE_THONG"
TOKENS = json.loads((SYS_DIR / "config" / "design_tokens.json").read_text(encoding="utf-8"))
V9_ID = json.loads((SYS_DIR / "config" / "v9_channel_identities.json").read_text(encoding="utf-8"))["channels"]

PLAYBOOKS = {
    "KH": {
        "voice_persona": "Kỹ sư hiện trường vui tính, nói nhanh gọn sắc nét, hay lấy vật dụng nhà Việt ra thí nghiệm tư duy.",
        "hook_patterns": [
            "**Nghịch lý vật lý đời sống VN:** *\"Nồi phở hầm 12 tiếng đục ngầu không phải do xương — mà vì bạn sai đúng 3 độ C!\"*",
            "**Phá niềm tin sai quen thuộc:** *\"Bật quạt cả ngày trong phòng kín tưởng mát — ai dè biến nhà thành lò sấy!\"*",
            "**Con số cực đoan + câu hỏi sống còn:** *\"461 mét giữa tâm bão — Landmark 81 đang lắc ngang bao nhiêu phân mà người trong nhà không biết?\"*",
        ],
        "signature_beat": "**Mô hình Cắt Lớp PBR X-Ray + Phép đo thực tế** ở giây `20–34s` (có 1 cú `BGM_CUT` 0,35s đúng lúc kim đo hoặc con số vật lý nhảy vọt).",
        "taboo_phrases": [
            "\"Theo định luật nhiệt động lực học thì...\" (đổi thành ví dụ đời thường trước, gọi tên định luật sau 1 nhịp!)",
            "Chuyển cảnh dài giải thích công thức toán học trừu tượng không có vật thể tương ứng.",
            "Nhạc hoạt hình rượt đuổi dưới cảnh thiên tai/kỹ thuật nghiêm túc.",
        ],
        "endings": {
            "Seamless Loop": "*\"...và đó là lý do chỉ cần chỉnh đúng một nấc lửa...\"* → nối thẳng giây 0:00 *\"...nồi phở hầm 12 tiếng lại trong vắt như nước suối!\"*",
            "Identity Split (1,5s)": "*\"Phe phở nước trong thanh hay phe béo đậm tủy xương? Chốt kèo dưới comment!\"*",
            "Cliffhanger → Long": "*\"Đó mới là 1 kiểu thời tiết hành xác ở Việt Nam — còn 4 kiểu vật lý cực đoan hơn nữa, bấm ngay video liên quan bên dưới!\"*",
            "Mic-Drop": "*\"Gió không làm nguội căn phòng — nó chỉ lừa làn da bạn nghĩ vậy thôi!\"* (cắt gắt 0,25s).",
        },
        "long_blueprint": "Hồ sơ điều tra 4–5 hiện tượng/công trình Việt Nam; mở đầu bằng 1 thử nghiệm/cảnh thực địa 20s; mỗi chương bắt buộc có 1 Mô hình PBR X-Ray + 1 phép so sánh tỷ lệ đời thường (sân bóng, xe buýt, tòa nhà).",
    },
    "LS": {
        "voice_persona": "Nhà điều tra tư liệu điềm tĩnh, trầm ấm, giàu kịch tính điện ảnh — kể như đang mở từng trang hồ sơ mật cũ.",
        "hook_patterns": [
            "**Mở hồ sơ + Mốc thời gian cụ thể:** *\"Đêm 14 tháng 3 năm 1945, cả ngôi làng biến mất — chỉ còn nồi súp vẫn đang sôi trên bếp!\"*",
            "**Bức ảnh/bản đồ chứng cứ mâu thuẫn:** *\"Trên bản đồ cổ 500 năm trước đã vẽ chính xác châu Nam Cực — khi loài người còn chưa biết nó tồn tại!\"*",
            "**Chi tiết nhỏ gây rợn gáy:** *\"Người ta đào thấy 3 chiếc chìa khóa đồng nằm trong bức tường xây kín suốt 400 năm...\"*",
        ],
        "signature_beat": "**Bắt buộc gắn nhãn sự thật ngay sau Hook** (`Truyền thuyết` / `Chưa có lời giải` / `Đã được giải thích`) + **Bản đồ địa lý thật `geo_map_v12.js`** vẽ tuyến di chuyển có mốc năm ở giây `15–28s`.",
        "taboo_phrases": [
            "Giọng đùa cợt/meme lố trên bi kịch, chiến tranh hoặc thảm họa lịch sử.",
            "Khẳng định mê tín hay thuyết âm mưu như sự thật đã chứng minh.",
            "Dùng chữ hiện đại kiểu Gen-Z phá vỡ không khí tư liệu cổ điển.",
        ],
        "endings": {
            "Seamless Loop": "*\"...nhưng điều khiến giới khảo cổ mất ngủ tới tận hôm nay chính là...\"* → nối giây 0:00 *\"...dấu vân tay nằm bên trong tảng đá kín suốt 2.000 năm!\"*",
            "Identity Split (1,5s)": "*\"Bạn tin đây là trùng hợp lịch sử hay dấu vết một nền văn minh bị xóa sổ?\"*",
            "Cliffhanger → Long": "*\"Vụ án này chỉ là mảnh ghép đầu tiên của chuỗi 5 bí ẩn Đông Nam Á — bấm video liên quan bên dưới xem trọn hồ sơ!\"*",
            "Mic-Drop": "*\"Hồ sơ đóng lại năm 1978 — nhưng chiếc tàu đó vẫn chưa bao giờ cập bến.\"* (tiếng gió + cắt đen).",
        },
        "long_blueprint": "Phim tài liệu 4 hồi (*Hiện trường → Giả thuyết phổ biến → Lật tẩy bằng bằng chứng mới → Sự thật cuối cùng / Câu hỏi bỏ ngỏ*); dùng bản đồ D3-Geo thật + tư liệu lưu trữ có ghi năm rõ ràng.",
    },
    "SH": {
        "voice_persona": "Bạn thân mê sinh học, tò mò hóm hỉnh, hay kéo thẳng người xem vào một bài test 2 giây ngay trên cơ thể họ.",
        "hook_patterns": [
            "**Test cơ thể 2 giây ngay lập tức:** *\"Thử tự cù vào lòng bàn chân ngay lúc này đi — thấy buồn cười không? Không hề! Nhưng người khác chạm nhẹ là nhảy dựng!\"*",
            "**Đập thẳng hiểu lầm sức khỏe phổ biến ở VN:** *\"Uống một ngụm bia đã đỏ bừng mặt? Quên chuyện nhóm máu tốt đi — gan bạn đang hú còi báo động đấy!\"*",
            "**Phản xạ kỳ lạ ai cũng từng gặp:** *\"Vừa uống xong ly cà phê sữa đá mà 20 phút sau mắt lại díp chặt — vì sao não bạn bị lừa?\"*",
        ],
        "signature_beat": "**Bài Test 2 giây (`2 → 1` + nhịp tim Foley)** ở `0–6s` + **Thị kính hiển vi quang học tròn (`400× · NIH SEM`)** ở `22–34s` soi thẳng vào tế bào/mạch máu thật.",
        "taboo_phrases": [
            "Khuyên dùng thuốc, chẩn đoán bệnh hoặc kê đơn thay bác sĩ (YMYL tuyệt đối chỉ giáo dục sinh học!).",
            "Hình ảnh máu me ghê rợn gây tắt kiếm tiền.",
            "Kéo dài kịch bản quá 235 từ khiến Short vượt 61s (đang bị HARD_BLOCK từ dữ liệu thật `SH`!).",
        ],
        "endings": {
            "Seamless Loop": "*\"...và đó là lý do chỉ cần thiếu đúng 1 loại enzyme nhỏ xíu...\"* → nối giây 0:00 *\"...uống một ngụm bia thôi mặt bạn đã đỏ như tôm luộc!\"*",
            "Identity Split (1,5s)": "*\"Phe uống 1 lon vẫn tỉnh bơ hay phe nhấp 1 ngụm đã đỏ tới mang tai? Điểm danh ngay!\"*",
            "Cliffhanger → Long": "*\"Đỏ mặt chỉ là 1 trong 5 tín hiệu cầu cứu thầm lặng của cơ thể — bấm video liên quan xem đủ 5 dấu hiệu!\"*",
            "Mic-Drop": "*\"Cơ thể bạn không yếu — nó đang khóa van để cứu bạn trước khi quá muộn!\"*",
        },
        "long_blueprint": "Hành trình vi mô đi sâu vào cơ thể theo từng phút (*Phút thứ 1 → Phút thứ 15 → Giờ thứ 3 → 24 giờ sau*); đan xen 3 bài mini-test tương tác cho người xem làm theo ngay trên ghế.",
    },
    "LK": {
        "voice_persona": "Thợ kỹ thuật phần cứng am hiểu sâu, nói thẳng vào bản chất linh kiện, cầm máy đo/kính lúp soi từng con chip thật.",
        "hook_patterns": [
            "**Soi chênh lệch giá gây sốc:** *\"Cọng cáp sạc 30 ngàn ngoài chợ và cáp hãng 500 ngàn — bổ đôi đầu cắm ra mới thấy khác nhau một trời một vực!\"*",
            "**Bắt bệnh đồ gia dụng nhà nào cũng có:** *\"Cục sạc điện thoại nóng ran không phải vì pin đầy — mà vì 1 con linh kiện nhỏ bằng hạt gạo bên trong đang gồng quá tải!\"*",
            "**Giải mã thông số bị hãng giấu:** *\"Cùng ghi 65W, nhưng cục sạc GaN nhỏ bằng nửa cục cũ nhờ đánh tráo đúng một vật liệu bán dẫn này!\"*",
        ],
        "signature_beat": "**Teardown / Bổ lớp X-Ray bo mạch có mã linh kiện thật + đường đi dòng điện (`Source → Ground → Load`)** ở `18–34s`.",
        "taboo_phrases": [
            "Hướng dẫn người xem tự tháo thiết bị điện 220V, pin Lithium hay lò vi sóng (cấm tuyệt đối vì an toàn!).",
            "Bịa thông số kỹ thuật, giá bán hay kết quả test không có datasheet.",
            "Gắn link/giỏ hàng/kêu gọi mua sắm trong giai đoạn `BUILD_AUDIENCE` (`links_enabled=false`).",
        ],
        "endings": {
            "Seamless Loop": "*\"...vậy nên lần sau cầm cọng cáp giá rẻ lên, hãy nhớ bên trong đầu cắm...\"* → nối giây 0:00 *\"...thiếu mất đúng con chip bảo vệ trị giá chưa tới 1 đô!\"*",
            "Identity Split (1,5s)": "*\"Bạn thuộc phe dùng sạc zin tới lúc hỏng hay phe gom 1 cục GaN đa cổng cho gọn?\"*",
            "Cliffhanger → Long": "*\"Cáp sạc mới chỉ là bề nổi — bên trong cục sạc nhanh 100W còn giấu 4 lớp bảo vệ khủng hơn nữa, bấm video liên quan xem mổ xẻ chi tiết!\"*",
            "Mic-Drop": "*\"Tiết kiệm 100 ngàn tiền dây sạc — đôi khi trả giá bằng cả chiếc điện thoại 20 triệu!\"*",
        },
        "long_blueprint": "Mổ xẻ phần cứng theo 4 tầng (*Vỏ ngoài & Thông số → Nguồn & Tản nhiệt → Vi mạch xử lý → Bài kiểm tra tuổi thọ/an toàn*); mọi con số đối chiếu datasheet chính hãng.",
    },
    "TC": {
        "voice_persona": "Người kể chuyện tài chính sắc sảo, hài hước châm biếm nhẹ kiểu *Vox × Johnny Harris*, bóc trần bẫy tâm lý ví tiền bằng phép tính ai cũng nhẩm được.",
        "hook_patterns": [
            "**Bóc bẫy giá ai cũng từng dính:** *\"Ly trà sữa cỡ M 45 ngàn, cỡ L 49 ngàn — bạn tưởng mình hời, thật ra quán vừa bán đúng thứ họ muốn!\"*",
            "**Phép tính giật mình bằng tiền Việt:** *\"Trả góp 0% lãi suất nghe thơm lắm — nhưng cộng đủ 2 khoản phí ẩn này vào, bạn đang trả lãi thật gần 18% một năm!\"*",
            "**Nghịch lý kinh tế đời thường:** *\"Tại sao siêu thị luôn đặt sữa tươi và trứng ở tít góc trong cùng xa cửa ra vào nhất?\"*",
        ],
        "signature_beat": "**Cắt giấy Editorial Collage + Máy tính tiền / Hóa đơn thật xé đôi (`drawPaperHighlighterClip`)** + 1 cú **Deadpan Freeze** chế giễu bẫy marketing ở giây `18–32s`.",
        "taboo_phrases": [
            "Khuyên mua/bán cổ phiếu, coin, bất động sản hoặc dự đoán giá thị trường (YMYL tuyệt đối!).",
            "Gắn logo ngân hàng/ứng dụng tài chính thật khi phê bình (dùng nhãn minh họa chung!).",
            "Giảng lý thuyết kinh tế vĩ mô khô khan không quy đổi ra tiền trăm ngàn/triệu đồng Việt Nam.",
        ],
        "endings": {
            "Seamless Loop": "*\"...nên lần tới thấy chữ '0% lãi suất' to đùng trước cửa hàng, nhớ lật trang sau hợp đồng kẻo...\"* → nối giây 0:00 *\"...trả góp 0% lại đắt hơn mua thẳng cả mấy triệu bạc!\"*",
            "Identity Split (1,5s)": "*\"Phe gom đủ tiền mặt mới mua hay phe quẹt trả góp giữ dòng tiền? Tranh luận dưới comment!\"*",
            "Cliffhanger → Long": "*\"Hiệu ứng mồi nhử chỉ là 1 trong 7 chiêu định giá khiến bạn tự rút ví mỗi tháng — xem trọn danh sách ở video liên quan bên dưới!\"*",
            "Mic-Drop": "*\"Họ không giảm giá cho bạn — họ chỉ nâng giá gốc lên từ tuần trước thôi!\"*",
        },
        "long_blueprint": "Phân tích mô hình kinh doanh / tâm lý tài chính theo 4 bước (*Cái bẫy quen mắt → Cơ chế dòng tiền ẩn sau hậu trường → Phép tính thực chiến bằng VNĐ → Cách người tiêu dùng tỉnh táo tự bảo vệ ví tiền*).",
    },
    "TT": {
        "voice_persona": "Kỹ sư hệ thống biến thuật toán phức tạp thành trò chơi bàn cờ/đồ vật đời thực — người không biết 1 dòng code nào nghe xong cũng gật gù *\"À, hóa ra đơn giản thế!\"*.",
        "hook_patterns": [
            "**Bí mật app dùng mỗi ngày:** *\"Bạn vừa nói chuyện mua giày với bạn thân, 5 phút sau thấy quảng cáo — điện thoại có thật sự nghe lén không? Sự thật còn đáng sợ hơn!\"*",
            "**Nghịch lý thuật toán đời thực:** *\"Bản đồ chỉ đường đôi khi cố tình dẫn bạn đi đường vòng xa hơn 1 cây số — và đây là lý do cực kỳ ích kỷ của thuật toán!\"*",
            "**Thảm họa 1 dòng code:** *\"Chỉ thiếu đúng một dấu trừ trong 1 dòng code — tên lửa 370 triệu đô nổ tung sau 37 giây rời bệ phóng!\"*",
        ],
        "signature_beat": "**Đồ thị thuật toán tương tác chạy thật (`drawAlgorithmStepGraph`)** so sánh trực tiếp `Cách thủ công chậm` vs `Thuật toán thông minh` trong `20–36s`.",
        "taboo_phrases": [
            "Đọc nguyên ký hiệu Big-O (`O(n log n)`) mà không dịch sang phép đếm đời thực (vd: *lật 1000 trang vs lật 10 lần*).",
            "Hướng dẫn hack, bẻ khóa, bypass bảo mật.",
            "Dùng nền đen chữ xanh ma trận kiểu phim hacker rẻ tiền (CẤM theo V12!).",
        ],
        "endings": {
            "Seamless Loop": "*\"...không cần nghe lén lấy một chữ, chỉ cần 3 dữ liệu vị trí và tốc độ lướt tay là đủ để...\"* → nối giây 0:00 *\"...quảng cáo hiện ra đúng món bạn vừa nghĩ trong đầu!\"*",
            "Identity Split (1,5s)": "*\"Bạn thấy thuật toán đoán trúng ý mình là tiện lợi hay rợn người?\"*",
            "Cliffhanger → Long": "*\"Gợi ý quảng cáo mới là tầng 1 — cách thuật toán giữ bạn lướt tới 2 giờ sáng còn tinh vi hơn nhiều, bấm video liên quan xem trọn cơ chế!\"*",
            "Mic-Drop": "*\"Nó không nghe bạn nói — nó chỉ dự đoán bạn chính xác hơn chính bạn thôi!\"*",
        },
        "long_blueprint": "Giải mã hộp đen thuật toán theo 4 chặng (*Trải nghiệm gây choáng → Ẩn dụ đời thực bằng bàn cờ/hộp thư → Mô phỏng từng bước chạy thật → Hệ quả xã hội & cách làm chủ công nghệ*).",
    },
    "SA": {
        "voice_persona": "Người bạn đọc sách sâu sắc bên cửa sổ nắng chiều — giọng ấm, có khoảng lặng tinh tế, trích đúng ý đắt giá từ sách thật và nối thẳng vào nỗi trăn trở đời thường.",
        "hook_patterns": [
            "**Nghịch lý tâm lý chạm tim:** *\"Càng cố ép bản thân phải vui vẻ mỗi ngày — bạn lại càng dễ kiệt sức vào lúc 11 giờ đêm. Một cuốn sách năm 1946 đã chỉ rõ vì sao.\"*",
            "**Câu hỏi đảo chiều góc nhìn:** *\"Tại sao người giỏi giang thường sợ bị phát hiện là 'kẻ ăn may', còn kẻ nửa vời lại cực kỳ tự tin?\"*",
            "**Một trích đoạn sắc lạnh mở màn:** *\"'Chúng ta mua những thứ không cần, bằng tiền chưa kiếm ra, để gây ấn tượng với người mình không thích' — câu viết 30 năm trước đang mô tả đúng chiếc giỏ hàng tối qua của bạn.\"*",
        ],
        "signature_beat": "**Trang sách in thật + Cú gạch bút dạ quang (`drawPaperHighlighterClip`)** chiếu đúng 1 câu trích dẫn có tên tác giả/sách thật, đi kèm **khoảng lặng thở 0,45s** để câu chữ thấm vào tai người xem.",
        "taboo_phrases": [
            "Đồ họa công nghiệp, đồng hồ áp suất, meme ồn ào phá mood điện ảnh ấm áp của `SA`!",
            "Kể tóm tắt sách kiểu đọc mục lục (*Chương 1 nói về... Chương 2 nói về...*).",
            "Dẫn link sách lậu/PDF lậu hoặc gắn link affiliate trong giai đoạn `BUILD_AUDIENCE`.",
        ],
        "endings": {
            "Seamless Loop": "*\"...bởi sự bình yên không đến khi bạn thêm vào nhiều hơn, mà bắt đầu đúng lúc bạn...\"* → nối giây 0:00 *\"...dám bỏ xuống một nửa những kỳ vọng không phải của mình!\"*",
            "Identity Split (1,5s)": "*\"Bạn đang ở giai đoạn muốn chạy thật nhanh hay muốn sống chậm lại một nhịp?\"*",
            "Cliffhanger → Long": "*\"Đó mới là bài học đầu tiên trong cuốn sách thay đổi góc nhìn của hàng triệu người — bấm video liên quan để nghe trọn 3 tầng tâm lý phía sau.\"*",
            "Mic-Drop": "*\"Đôi khi thứ làm bạn mệt không phải công việc — mà là cuộc đua bạn chưa từng đăng ký tham gia.\"*",
        },
        "long_blueprint": "Bài tiểu luận điện ảnh 3–4 chương (*Vết xước tâm lý đời thực → Thí nghiệm/Cốt lõi trong sách thật [ghi rõ tác giả, NXB] → Phản biện hai chiều không sùng bái mù quáng → 1 thực hành nhỏ áp dụng ngay tối nay*).",
    },
    "TN": {
        "voice_persona": "Biên tập viên phân tích dữ liệu quốc tế *Vox × Johnny Harris* — khách quan, đa chiều, lần theo chuỗi cung ứng và bản đồ địa chính trị bằng số liệu có mốc thời gian rõ.",
        "hook_patterns": [
            "**Điểm nghẽn địa lý tác động thẳng tới túi tiền VN:** *\"Chỉ cần một con tàu mắc kẹt ở eo biển rộng 30 cây số này — giá cà phê và xăng dầu tại Việt Nam lập tức nhảy số!\"*",
            "**Chuỗi domino kinh tế bất ngờ:** *\"Một cơn hạn hán ở kênh đào bên kia nửa vòng Trái Đất đang làm giá hàng vận chuyển về cảng Cát Lái tăng gấp đôi — bằng cách nào?\"*",
            "**Con số tương phản chấn động:** *\"90% con chip mạnh nhất thế giới chỉ đi qua đúng một hòn đảo nhỏ hơn tỉnh Nghệ An — chuyện gì xảy ra nếu chuỗi này đứt 48 giờ?\"*",
        ],
        "signature_beat": "**Bản đồ địa lý thật `geo_map_v12.js`** vẽ tuyến hàng hải/chuỗi cung ứng có mốc thời gian cut-off + **Thẻ dữ liệu kiểm chứng nguồn gốc** (World Bank / IMF / Tổng cục Thống kê) ở `16–32s`.",
        "taboo_phrases": [
            "Tin đồn chưa kiểm chứng, giật tít kích động chính trị/chiến tranh hoặc suy đoán một chiều.",
            "Nói số liệu kinh tế/thương mại mà KHÔNG ghi rõ mốc năm/quý (cut-off date).",
            "Vẽ bản đồ khối vuông/đa giác thô sơ (BẮT BUỘC dùng `geo_map_v12.js`!).",
        ],
        "endings": {
            "Seamless Loop": "*\"...và khi chuỗi cung ứng toàn cầu đan chặt như mạng nhện, chỉ một mắt xích rung lắc ở nửa kia địa cầu cũng khiến...\"* → nối giây 0:00 *\"...hóa đơn đi chợ ở Việt Nam tăng ngay trong tháng tới!\"*",
            "Identity Split (1,5s)": "*\"Theo bạn, Việt Nam nên tận dụng cơ hội dịch chuyển chuỗi cung ứng này theo hướng nào trước: công nghệ hay nông sản?\"*",
            "Cliffhanger → Long": "*\"Đây mới là điểm nghẽn số 1 — trên bản đồ thương mại toàn cầu còn 4 yết hầu khác quyết định kinh tế 2026, bấm video liên quan xem bản phân tích đầy đủ!\"*",
            "Mic-Drop": "*\"Địa lý chưa bao giờ hết quyền lực — nó chỉ đổi tên thành chuỗi cung ứng.\"*",
        },
        "long_blueprint": "Phóng sự phân tích 4 lớp (*Sự kiện kích hoạt [có ngày] → Bản đồ địa lý & Đường đi dòng hàng/vốn → Góc nhìn đa chiều 2–3 bên liên quan → Tác động thực tế tới Việt Nam & Kịch bản theo dõi*).",
    },
    "QL": {
        "voice_persona": "Cố vấn quản trị sắc bén từng trải qua hàng trăm cuộc họp — vạch trần ngôn ngữ ngầm chốn công sở bằng tình huống đối thoại 2 câu cực thấm, nói không với đạo lý rỗng.",
        "hook_patterns": [
            "**Câu nói công sở có ẩn ý (Subtext):** *\"Khi sếp nhắn 'Em cứ làm theo ý em đi nhé' vào 5 giờ chiều thứ Sáu — đừng mừng vội, dịch sang tiếng thật nó có nghĩa hoàn toàn khác!\"*",
            "**Tình huống đàm phán lương/deadline ai cũng gặp:** *\"Người hỏi tăng lương bằng câu 'Em làm vất vả lắm' thường bị từ chối trong 30 giây — còn người đổi đúng 1 vế câu này lại được gật đầu!\"*",
            "**Nghịch lý quản trị đội nhóm:** *\"Tại sao nhân viên giỏi nhất team thường nghỉ việc trước — còn người làm cầm chừng lại ở lại lâu nhất?\"*",
        ],
        "signature_beat": "**Màn đối thoại 2 tầng (Câu nói bề mặt vs Subtext ngầm)** + **Khung quyết định thực chiến 2×2 / 3 bước** không sáo rỗng ở `18–34s`.",
        "taboo_phrases": [
            "Khẩu hiệu truyền động lực rỗng (*\"Hãy cố gắng hết mình\"*, *\"Tư duy triệu phú\"*, *\"Bí kíp thành công\"*).",
            "Tư vấn pháp lý lao động/kế toán/thuế chính thức (chỉ phân tích tâm lý quản trị & giao tiếp!).",
            "Gây thù hằn cực đoan giữa sếp và nhân viên (luôn cho thấy động cơ thực tế của cả hai phía!).",
        ],
        "endings": {
            "Seamless Loop": "*\"...vì ở chốn công sở, thứ quyết định bạn được thăng chức không phải làm nhiều nhất, mà là...\"* → nối giây 0:00 *\"...biết dịch đúng ẩn ý đằng sau câu 'Em cứ làm theo ý em đi'!\"*",
            "Identity Split (1,5s)": "*\"Gặp sếp giao việc sát giờ về, bạn chọn hỏi thẳng mức ưu tiên hay lặng lẽ làm thêm giờ?\"*",
            "Cliffhanger → Long": "*\"Đó mới là 1 trong 5 câu nói 'nguy hiểm' nhất phòng họp — bấm video liên quan xem trọn bộ cách đáp trả khéo léo mà vẫn giữ ranh giới!\"*",
            "Mic-Drop": "*\"Nỗ lực thầm lặng rất đẹp — nhưng nếu không ai đo được kết quả, nó chỉ là tăng ca miễn phí.\"*",
        },
        "long_blueprint": "Case-study công sở/doanh nghiệp 4 hồi (*Tình huống xung đột thật → Ẩn ý tâm lý của cả 2 phe → Mô hình quản trị/đàm phán cụ thể → Kịch bản câu nói mẫu áp dụng ngay sáng thứ Hai*).",
    },
    "MB": {
        "voice_persona": "Chị gái hiểu biết sâu về chất liệu vải & thiết kế an toàn cho mẹ và bé — giọng ấm áp, nắng sáng, công bằng, cho mẹ quy tắc kiểm tra 3 giây ngay tại nhà mà KHÔNG dọa dẫm gây hoang mang.",
        "hook_patterns": [
            "**Phép thử 3 giây bằng tay ngay tại nhà:** *\"Cầm đôi giày tập đi của bé lên và thử bẻ gập mũi giày trong 3 giây — nếu nó cứng đơ ở giữa, bé đang phải gồng chân mỗi bước!\"*",
            "**Bóc sự thật chất liệu sát thực tế VN:** *\"Áo ghi 'Cotton lạnh' sờ ngoài sạp mát lịm tay — nhưng 80% trong đó lại là sợi tổng hợp giữ nhiệt giữa trưa 38 độ!\"*",
            "**Mẹo quang học tôn dáng thực tế cho mẹ:** *\"Cùng một chiếc đầm dáng suông, chỉ đổi vị trí đường chiết eo lên cao đúng 3 phân — nhìn cao thêm hẳn 5 phân mà vẫn cực thoải mái!\"*",
        ],
        "signature_beat": "**Kính lúp soi sợi thật + Thanh kéo gạt so sánh Before/After (`drawEditorialSlider`)** trên nền nắng sáng *Sunlit Kinfolk* `#FAF6F0` ở `18–34s` (**CẤM tuyệt đối đồng hồ áp suất công nghiệp!**).",
        "taboo_phrases": [
            "Dọa dẫm gây sợ hãi cho cha mẹ (*\"Gây ung thư ngay lập tức\"*, *\"Làm hại con cả đời\"*).",
            "Khẳng định tác dụng y khoa/chữa bệnh da liễu (chỉ giải thích vật lý chất liệu, độ thoáng khí & an toàn thiết kế).",
            "Gắn link/giỏ hàng/giá tiền bịa đặt trong giai đoạn `BUILD_AUDIENCE` (`links_enabled=false`).",
        ],
        "endings": {
            "Seamless Loop": "*\"...chỉ cần nhớ đúng bài test 3 giây này trước khi chốt đồ, mẹ sẽ không còn lo...\"* → nối giây 0:00 *\"...mua nhầm vải bí mồ hôi giữa trưa nắng 38 độ cho bé!\"*",
            "Identity Split (1,5s)": "*\"Các mẹ ở đây hay kiểm tra tem vải trước hay sờ tay trực tiếp trước khi mua đồ cho bé?\"*",
            "Cliffhanger → Long": "*\"Chất liệu mới là bước 1 — còn 4 chi tiết nhỏ trên cổ áo, cúc bấm và đường may cần soi kỹ hơn nữa, bấm video liên quan xem trọn checklist cho mẹ!\"*",
            "Mic-Drop": "*\"Đồ đẹp cho bé không cần đắt nhất — chỉ cần qua được đúng 3 giây thử tay của mẹ!\"*",
        },
        "long_blueprint": "Cẩm nang Lookbook ấm áp 4 phần (*Hiểu lầm phổ biến khi mua đồ → Giải mã khoa học sợi vải/tỷ lệ dáng bằng ảnh macro + slider → Checklist 3 giây tự kiểm tại nhà → Gợi ý phối/chọn an toàn theo thời tiết Việt Nam*).",
    },
}


def build_one(code: str):
    info = TOKENS["channels"][code]
    v9 = V9_ID[code]
    pb = PLAYBOOKS[code]
    ch_dir = ROOT / info["dir"]
    out_p = ch_dir / "CONFIG" / "content_playbook_v3.md"
    out_p.parent.mkdir(parents=True, exist_ok=True)

    hooks_md = "\n".join(f"{i+1}. {h}" for i, h in enumerate(pb["hook_patterns"]))
    taboo_md = "\n".join(f"- ❌ {t}" for t in pb["taboo_phrases"])
    endings_md = "\n".join(f"- **{k}:** {v}" for k, v in pb["endings"].items())

    md = f"""# V3 CONTENT & RETENTION PLAYBOOK — {code} · {info['name_vi']}

> **Hệ sinh thái hình ảnh:** `{v9['studio_identity']}` · **Track:** `{info.get('monetization_track', 'YPP')}`  
> **Quy chuẩn gốc:** Đọc kèm `../../02_HE_THONG/rules/V3_CONTENT_RETENTION_PLAYBOOK.md` & `HOC_TAP/ACTIVE_LESSONS.md`.

## 1. Chất giọng & Tư thế người kể chuyện (`{code}`)
- **Persona:** {pb['voice_persona']}
- **Ngưỡng tốc độ & thời lượng vàng:**
  - **Shorts (`9:16`):** **`48–58 giây`** · **`205–235` từ** (`4.10–4.65 w/s` tự nhiên `1.00×`, CẤM kéo dài `> 60s`!).
  - **Long (`16:9`):** **`10–12 phút`** · **`2,650–3,000` từ** (`4.00–4.65 w/s`, bắt buộc Re-Hook tại `0:45`, `3:00`, `6:00`, `8:30`).

## 2. 3 Công thức Hook 2,5 Giây Độc Quyền Kênh `{code}`
{hooks_md}

## 3. Điểm Đinh Giữ Chân (Signature Retention Beat · `18–35s`)
- {pb['signature_beat']}

## 4. Vùng Cấm Đặc Thù Của `{code}` (Cộng thêm danh sách cấm văn AI chung)
{taboo_md}

## 5. Xoay Vòng 4 Kiểu Kết Retention (Tuyệt đối KHÔNG lặp 2 tập liền nhau & KHÔNG dùng Outro cũ!)
{endings_md}

## 6. Cấu Trúc Video Dài (`16:9`) & Cầu Nối `Shorts → Long`
- **Khung 4 Hồi Long:** {pb['long_blueprint']}
- **Luật Cầu Nối:** Mỗi tập Long của `{code}` bắt buộc đi kèm `2–3` Shorts liên quan trỏ trực tiếp về bằng nút **Related Video** (dùng kiểu kết *Cliffhanger → Long* ở trên).
"""
    out_p.write_text(md, encoding="utf-8")
    print(f"[PLAYBOOK V3] {code} -> {out_p.relative_to(ROOT)}")


def main():
    for code in TOKENS["channels"]:
        build_one(code)


if __name__ == "__main__":
    main()
