# LỘ TRÌNH & KỊCH BẢN CUỐN CHIẾU 2 TUẦN — TT · THẾ GIỚI THUẬT TOÁN (World of Algorithms)

> **Kỳ hạn:** `20/12/2026 – 02/01/2027` · **Chuẩn:** `12.1-2TUAN` · **Định mức:** `6 Short (9:16) + 2 Long (16:9)` · **Hệ sinh thái:** `SCIENCE_TECH (Tactile Real-World Metaphor · drawAlgorithmStepGraph · drawCutawayCalloutLeader)`

## 1. Bảng điều phối 8 video trong 2 tuần

| Tuần | Mã tập | Định dạng | Tiêu đề VI (Viral VN) | Kiểu kết V12 | Tông nhạc | Trạng thái |
|---:|---|---|---|---|---|---|
| Tuần 1 | `TT_NGAY_001` | SHORT 9:16 | Tại sao trời vừa lất phất mưa là giá xe công nghệ nhảy gấp 3? | Identity Split Debate | `neutral` | `PLANNED` |
| Tuần 1 | `TT_NGAY_002` | SHORT 9:16 | Điện thoại có nghe lén bạn nói chuyện để chạy quảng cáo không? | Mic-Drop Punchline | `neutral` | `PLANNED` |
| Tuần 1 | `TT_NGAY_003` | SHORT 9:16 | Tại sao AI thông minh thế mà vẫn bịa chuyện mặt tỉnh bơ? | Seamless Loop | `neutral` | `PLANNED` |
| Tuần 1 | `TT_LONG_01` | **LONG 16:9** | Bên trong thuật toán TikTok & YouTube: 3 giây đầu quyết định mọi thứ ra sao? | Long Binge Bridge | `neutral` | `PLANNED` |
| Tuần 2 | `TT_NGAY_004` | SHORT 9:16 | Google Maps biết đường phía trước đang kẹt xe bằng cách nào? | Identity Split Debate | `playful` | `PLANNED` |
| Tuần 2 | `TT_NGAY_005` | SHORT 9:16 | Mật khẩu 8 ký tự bị AI bẻ khóa trong bao lâu? Con số gây sốc! | Mic-Drop Punchline | `serious` | `PLANNED` |
| Tuần 2 | `TT_NGAY_006` | SHORT 9:16 | Bấm xem vé máy bay nhiều lần có bị thuật toán tự tăng giá không? | Identity Split Debate | `neutral` | `PLANNED` |
| Tuần 2 | `TT_LONG_02` | **LONG 16:9** | Từ Chatbot sang AI Agent 2027: Cách AI tự làm việc thay vì chỉ trả lời | Long Binge Bridge | `neutral` | `PLANNED` |

## 2.1. Kịch bản chi tiết — TUẦN 1 (20/12 – 26/12/2026)

### `TT_NGAY_001` — Tại sao trời vừa lất phất mưa là giá xe công nghệ nhảy gấp 3? (SHORT)
- **Xu hướng / Thời sự:** Đặt xe công nghệ (Grab/Be/Xanh SM) mùa mưa & cao điểm lễ cuối năm 2026 · **Trụ cột:** Thuật toán đời sống VN
- **Hook 0–2,5s:** "Bình thường cuốc xe đi làm có 35 nghìn, trời vừa lất phất vài hạt mưa giá nhảy vọt lên 110 nghìn — có phải app cố tình 'chặt chém' bạn không?"
- **Dàn ý kịch bản:**
  - 0–3s [HOOK]: Màn hình app đặt xe mưa đêm nhảy giá gấp 3 lần.
  - 3–18s [CƠ CHẾ SURGE PRICING]: Thuật toán chia thành phố thành hàng trăm ô lục giác (H3 Hex Grid). Mỗi phút nó đếm 2 con số trong ô của bạn: số người đang mở app đặt xe (Cầu) vs số tài xế đang rảnh (Cung).
  - 18–38s [VÒNG LẶP CUNG–CẦU]: Trời mưa làm người đặt tăng gấp 4 còn tài xế lại tắt app trú mưa → thuật toán tự nhân hệ số giá để: (1) kéo tài xế từ ô bên cạnh chạy sang, (2) lọc bớt người chưa cần đi gấp.
  - 38–50s [MẸO ĐỜI THỰC]: Chỉ cần đi bộ cách ngã tư đông người 200m sang ranh giới ô lục giác bên cạnh hoặc chờ 5–7 phút sau đợt cao điểm, hệ số giá có thể tụt xuống rõ rệt!
  - 50–55s [KẾT]: Bạn từng phải trả cuốc xe mùa mưa kỷ lục bao nhiêu tiền rồi?
- **Hình ảnh (~60% thật / ~40% code):** 60% clip thật mưa phố VN, tài xế công nghệ, màn hình bản đồ + 40% lưới lục giác H3 & drawAlgorithmStepGraph Cung–Cầu.
- **Thumbnail thật 100%:** Ảnh thật đường mưa VN + con số ×3 đỏ rực + 'GIÁ NHẢY GẤP 3!'
- **Kiểu kết & Nhạc nền:** `Identity Split Debate` · `--tone neutral`
- **Nguồn cần kiểm chứng:** Uber H3 hexagonal hierarchical spatial index & dynamic surge pricing supply-demand algorithm

### `TT_NGAY_002` — Điện thoại có nghe lén bạn nói chuyện để chạy quảng cáo không? (SHORT)
- **Xu hướng / Thời sự:** Người dùng Việt ai cũng từng nghi điện thoại nghe lén khi vừa nói chuyện xong đã thấy quảng cáo · **Trụ cột:** Thuật toán mạng xã hội
- **Hook 0–2,5s:** "Vừa ngồi trà đá kể với bạn chuyện muốn mua nồi chiên không dầu, 10 phút sau mở điện thoại lên thấy quảng cáo ngập màn hình — nó có thật sự bật micro nghe lén không?"
- **Dàn ý kịch bản:**
  - 0–3s [HOOK]: Hai người ngồi quán cà phê VN nói chuyện → mở điện thoại hiện đúng quảng cáo món vừa nhắc.
  - 3–18s [SỰ THẬT KỸ THUẬT]: Ghi âm 24/7 của hàng tỷ người sẽ ngốn pin, ngốn 4G cực lộ liễu và các nhóm bảo mật đã soi lưu lượng mạng nhiều năm vẫn chưa thấy bằng chứng ghi âm liên tục.
  - 18–38s [THỨ ĐÁNG SỢ HƠN]: Thuật toán KHÔNG CẦN nghe lén — nó dùng 'Biểu đồ xã hội & Vị trí'! Bạn và người bạn kia vừa dùng chung 1 Wi-Fi quán cà phê → hôm qua người bạn kia từng tìm mua nồi chiên → thuật toán suy luận hai người cùng gu nên bắn quảng cáo sang máy bạn luôn!
  - 38–50s [HIỆU ỨNG TÂM LÝ]: Cộng thêm hiệu ứng Baader-Meinhof: hàng ngày bạn lướt qua 500 quảng cáo không nhớ, chỉ nhớ đúng 1 cái trùng hợp rồi rùng mình.
  - 50–55s [KẾT]: Không cần bật micro — dữ liệu hành vi và mối quan hệ của bạn đã đủ để AI đoán trước suy nghĩ rồi!
- **Hình ảnh (~60% thật / ~40% code):** 60% clip thật quán cà phê VN, lướt điện thoại + 40% drawAlgorithmStepGraph mạng liên kết Wi-Fi / Social Graph.
- **Thumbnail thật 100%:** Ảnh thật điện thoại đặt trên bàn cà phê + 'KHÔNG NGHE LÉN?!'
- **Kiểu kết & Nhạc nền:** `Mic-Drop Punchline` · `--tone neutral`
- **Nguồn cần kiểm chứng:** Northeastern University (2018) 17,000-app audio monitoring study & Collaborative Filtering / Lookalike Audience targeting

### `TT_NGAY_003` — Tại sao AI thông minh thế mà vẫn bịa chuyện mặt tỉnh bơ? (SHORT)
- **Xu hướng / Thời sự:** Trào lưu AI Agent & LLM cuối 2026 — vì sao AI đôi khi 'bịa chuyện như thật'? · **Trụ cột:** AI & Trí tuệ nhân tạo 2026–2027
- **Hook 0–2,5s:** "Hỏi AI một câu lịch sử hay luật pháp, nó trả lời trôi chảy, trích cả số điều khoản nghe cực uy tín — nhưng kiểm tra lại thì 100% là đồ bịa! Vì sao lại thế?"
- **Dàn ý kịch bản:**
  - 0–3s [HOOK]: Màn hình chat AI trả lời cực tự tin rồi bị đóng dấu đỏ 'SAI BÉT!'.
  - 3–18s [BẢN CHẤT LLM]: Mô hình ngôn ngữ lớn (LLM) KHÔNG phải cuốn bách khoa toàn thư tra cứu sự thật — nó là cỗ máy 'đoán chữ tiếp theo có xác suất mượt nhất'!
  - 18–38s [CƠ CHẾ ẢO GIÁC]: Khi gặp câu hỏi thiếu dữ liệu, thay vì nói 'tôi không biết', thuật toán được thưởng vì câu trả lời trôi chảy nên nó tự ghép các mảnh chữ nghe hợp lý nhất thành một lời nói dối hoàn hảo (Hallucination).
  - 38–50s [CÁCH DÙNG CHUẨN 2027]: Luôn bật tìm kiếm web (Grounding/RAG), yêu cầu trích link gốc để tự bấm kiểm tra và ra lệnh rõ 'nếu không có nguồn thật hãy nói không biết'.
  - 50–55s [KẾT]: AI là trợ lý siêu tốc, nhưng người kiểm chứng cuối cùng vẫn phải là bộ não của bạn!
- **Hình ảnh (~60% thật / ~40% code):** 60% clip thật người làm việc laptop/màn hình AI + 40% drawAlgorithmStepGraph mô phỏng dự đoán xác suất từng token.
- **Thumbnail thật 100%:** Ảnh thật màn hình laptop mờ + chữ lớn 'AI BỊA CHUYỆN!'
- **Kiểu kết & Nhạc nền:** `Seamless Loop` · `--tone neutral`
- **Nguồn cần kiểm chứng:** LLM next-token prediction & hallucination mechanism (OpenAI / DeepMind / Anthropic RAG grounding)

### `TT_LONG_01` — Bên trong thuật toán TikTok & YouTube: 3 giây đầu quyết định mọi thứ ra sao? (LONG)
- **Xu hướng / Thời sự:** Giải mã cách thuật toán đề xuất điều khiển hàng giờ lướt điện thoại mỗi ngày của người Việt · **Trụ cột:** Thuật toán YouTube & TikTok
- **Hook 0–2,5s:** "Mỗi lần bạn mở điện thoại định lướt '5 phút rồi ngủ' nhưng ngoảnh đi ngoảnh lại đã 2 giờ sáng — đây là cách hệ thống AI gợi ý hàng tỷ video vận hành từng mili-giây sau màn hình."
- **Dàn ý kịch bản:**
  - Chương 1 [0:00–1:30]: Hook bài toán 100 triệu video mỗi ngày → thuật toán lọc thế nào để đưa đúng 1 video cho bạn trong 50 mili-giây?
  - Chương 2 [1:30–3:45]: Phễu 2 tầng — Tầng 1 'Ứng viên' (Candidate Generation lọc từ triệu video xuống vài trăm) & Tầng 2 'Xếp hạng' (Ranking chấm điểm từng video).
  - Chương 3 [3:45–6:00]: 5 tín hiệu mạnh nhất thuật toán đo ngầm (thời gian dừng ngón tay, xem lại/Loop, tỷ lệ xem hết, chia sẻ, và cảm giác thỏa mãn sau xem).
  - Chương 4 [6:00–8:15]: Bài toán Khai thác vs Khám phá (Exploration vs Exploitation) — vì sao đôi lúc feed tự dưng hiện một chủ đề lạ hoắc để thử phản ứng của bạn?
  - Chương 5 [8:15–10:15]: Bong bóng thông tin (Filter Bubble) & cách 'huấn luyện ngược' lại thuật toán để điện thoại phục vụ mục tiêu học tập/kiếm tiền của bạn.
  - Kết [10:15–11:15]: Tóm gọn công thức + góc nhìn thú vị cho cả người xem lẫn người làm nội dung.
- **Hình ảnh (~60% thật / ~40% code):** 60% footage thật người trẻ VN lướt điện thoại, phòng máy chủ + 40% 7 sơ đồ thuật toán drawAlgorithmStepGraph (2-stage funnel, scoring weights, exploration loop).
- **Thumbnail thật 100%:** 3 mẫu A/B 16:9: (A) Ngón tay lướt màn hình + sơ đồ phễu sáng + 'CÁCH AI GÂY NGHIỆN', (B) Đồng hồ 2h sáng + 'BẪY 3 GIÂY ĐẦU', (C) Logo mắt nhìn vào màn hình + 'THUẬT TOÁN BIẾT GÌ?'
- **Kiểu kết & Nhạc nền:** `Long Binge Bridge` · `--tone neutral`
- **Nguồn cần kiểm chứng:** Google Deep Neural Networks for YouTube Recommendations (Covington et al.) & TikTok Monolith paper (ByteDance)

## 2.2. Kịch bản chi tiết — TUẦN 2 (27/12/2026 – 02/01/2027)

### `TT_NGAY_004` — Google Maps biết đường phía trước đang kẹt xe bằng cách nào? (SHORT)
- **Xu hướng / Thời sự:** Đợt nghỉ Tết Dương Lịch 2027 — cả triệu người mở Google Maps đi chơi/về quê · **Trụ cột:** Thuật toán tìm đường & giao thông
- **Hook 0–2,5s:** "Không lắp camera ở từng con hẻm nhỏ Việt Nam — làm sao Google Maps biết chính xác đoạn đường cách bạn 3 cây số đang tắc đỏ lòm và tính đúng tới từng phút?"
- **Dàn ý kịch bản:**
  - 0–3s [HOOK]: Bản đồ Google Maps đỏ rực tuyến đường cửa ngõ cuối năm.
  - 3–18s [NGUỒN DỮ LIỆU]: Chính hàng nghìn chiếc điện thoại trong túi những người đang đi phía trước là 'cảm biến sống'! Khi bật vị trí, máy gửi ẩn danh tốc độ di chuyển về máy chủ.
  - 18–38s [CƠ CHẾ ĐỒ THỊ]: Bình thường đoạn đường đó xe chạy 40 km/h, bỗng hàng trăm điện thoại tụt xuống còn 5 km/h → bản đồ lập tức chuyển đỏ và dùng thuật toán tìm đường ngắn nhất (A* / Graph Neural Network) bẻ lái bạn sang tuyến vắng hơn!
  - 38–50s [TWIST THÚ VỊ]: Nghệ sĩ Simon Weckert năm 2020 từng kéo 1 xe đẩy chất 99 chiếc điện thoại bật Maps đi bộ trên phố vắng Berlin — và Google Maps lập tức báo 'kẹt xe đỏ rực' dù ngoài đường không có 1 chiếc ô tô nào!
  - 50–55s [KẾT]: Bạn từng bị Google Maps dẫn vào con hẻm nhỏ xíu nào nhớ đời chưa?
- **Hình ảnh (~60% thật / ~40% code):** 60% clip thật kẹt xe VN, màn hình dẫn đường Maps + 40% drawAlgorithmStepGraph thuật toán A* tìm đường quanh nút đỏ.
- **Thumbnail thật 100%:** Ảnh thật đường tắc đỏ rực trên màn hình Maps + '99 MÁY LỪA MAPS!'
- **Kiểu kết & Nhạc nền:** `Identity Split Debate` · `--tone playful`
- **Nguồn cần kiểm chứng:** Google Maps crowdsourced floating car data, DeepMind Graph Neural Networks ETA (2020), Simon Weckert 99-phone art hack

### `TT_NGAY_005` — Mật khẩu 8 ký tự bị AI bẻ khóa trong bao lâu? Con số gây sốc! (SHORT)
- **Xu hướng / Thời sự:** Cuối năm giao dịch ngân hàng, chuyển khoản Tết dày đặc — hiểu đúng về bảo mật · **Trụ cột:** An toàn mạng & Mã hóa
- **Hook 0–2,5s:** "Nhiều người đặt mật khẩu kiểu ngày sinh hay tên cộng '123456' cho dễ nhớ — nhưng với dàn card đồ họa năm 2026, tin tặc mất đúng bao nhiêu giây để dò ra?"
- **Dàn ý kịch bản:**
  - 0–3s [HOOK]: Màn hình nhập mật khẩu dấu sao + bộ đếm thời gian nhảy vèo 0,01 giây.
  - 3–18s [CƠ CHẾ DÒ MẬT KHẨU]: Tin tặc không ngồi gõ tay từng cái — họ lấy danh sách dữ liệu bị lộ rồi chạy hàm băm (Hash) thử hàng chục tỷ tổ hợp mỗi giây trên cụm GPU!
  - 18–38s [SO SÁNH THỜI GIAN]: Mật khẩu 8 chữ số bị bẻ gần như tức khắc; 8 ký tự chữ thường + số mất vài phút đến vài giờ; NHƯNG chỉ cần tăng lên **14–16 ký tự dạng cụm từ ngẫu nhiên** (VD 4 từ tiếng Việt không liên quan + số), thời gian dò nhảy vọt lên hàng triệu năm!
  - 38–50s [LỚP KHÓA THỨ 2]: Quan trọng nhất vẫn là bật xác thực 2 lớp (2FA bằng App/Passkey) và KHÔNG dùng chung 1 mật khẩu cho Facebook với ngân hàng!
  - 50–55s [KẾT]: Năm mới 2027 sắp tới — dành 2 phút đổi lại mật khẩu chính ngay hôm nay nhé!
- **Hình ảnh (~60% thật / ~40% code):** 60% clip thật gõ phím/điện thoại bảo mật + 40% drawAlgorithmStepGraph phép tính tổ hợp mũ ($62^8$ vs $94^{16}$).
- **Thumbnail thật 100%:** Ảnh thật ổ khóa trên bàn phím + 'BẺ TRONG 1 GIÂY!'
- **Kiểu kết & Nhạc nền:** `Mic-Drop Punchline` · `--tone serious`
- **Nguồn cần kiểm chứng:** NIST SP 800-63B password length guidance & Hive Systems GPU password cracking benchmark

### `TT_NGAY_006` — Bấm xem vé máy bay nhiều lần có bị thuật toán tự tăng giá không? (SHORT)
- **Xu hướng / Thời sự:** Săn vé máy bay & đặt phòng đi chơi dịp Tết Dương Lịch / Tết Âm Lịch 2027 · **Trụ cột:** Thuật toán thương mại điện tử
- **Hook 0–2,5s:** "Mở web xem vé máy bay về quê Tết, chần chừ nửa tiếng quay lại thấy giá tăng thêm 400 nghìn — có thật là web đặt cookie ép giá riêng bạn không?"
- **Dàn ý kịch bản:**
  - 0–3s [HOOK]: Màn hình đặt vé máy bay nhảy giá đỏ + biểu tượng trình duyệt ẩn danh.
  - 3–18s [CƠ CHẾ HẠNG VÉ (FARE BUCKETS)]: Thực tế các hãng bay hiếm khi tăng giá chỉ vì 1 cookie — thứ làm giá nhảy vọt là hệ thống 'Xô giá vé' (Fare Buckets)!
  - 18–38s [GIẢI THÍCH ELI5]: Trên 1 chuyến bay 180 ghế, hãng chia thành nhiều xô: 20 vé rẻ nhất (xô A), 40 vé trung bình (xô B), 50 vé cao (xô C). Đúng lúc bạn phân vân, 2 người khác mua nốt 2 vé cuối của xô A → hệ thống lập tức nhảy sang xô B đắt hơn!
  - 38–50s [TWIST]: Ngoài ra khi bạn mở tìm vé, hệ thống có thể 'giữ chỗ tạm' 15 phút làm xô A tạm hết — nên nếu thấy vừa tăng giá nhẹ, đợi 20 phút tải lại đôi khi vé rẻ lại hiện ra!
  - 50–55s [KẾT]: Bạn đã chốt xong vé về quê ăn Tết 2027 chưa?
- **Hình ảnh (~60% thật / ~40% code):** 60% clip thật sân bay Tân Sơn Nhất/Nội Bài, đặt vé điện thoại + 40% mô hình các xô giá vé Fare Buckets đổ đầy tuần tự.
- **Thumbnail thật 100%:** Ảnh thật màn hình vé máy bay tăng giá + 'BÍ MẬT XÔ VÉ!'
- **Kiểu kết & Nhạc nền:** `Identity Split Debate` · `--tone neutral`
- **Nguồn cần kiểm chứng:** Airline revenue management fare classes / buckets & ATPCO dynamic pricing mechanics

### `TT_LONG_02` — Từ Chatbot sang AI Agent 2027: Cách AI tự làm việc thay vì chỉ trả lời (LONG)
- **Xu hướng / Thời sự:** Xu hướng AI nóng nhất bước sang 2027: từ Chatbot sang AI Agent tự hành · **Trụ cột:** AI Agents & Kỷ nguyên 2027
- **Hook 0–2,5s:** "Năm 2023–2025 bạn phải ngồi hỏi từng câu rồi copy-paste kết quả từ AI. Bước sang 2027, thế hệ AI Agent có thể tự đọc file, tự mở công cụ, tự kiểm tra lỗi và hoàn thành trọn chuỗi việc — nguyên lý đằng sau nó là gì?"
- **Dàn ý kịch bản:**
  - Chương 1 [0:00–1:30]: Hook so sánh 1 việc làm bằng Chatbot truyền thống vs AI Agent tự chạy 5 bước.
  - Chương 2 [1:30–3:45]: Kiến trúc lõi của 1 AI Agent: Não (LLM) + Bộ nhớ (Memory/RAG) + Tay chân (Tool Calling / MCP) + Vòng lặp tự sửa sai (Reflection).
  - Chương 3 [3:45–6:00]: Multi-Agent (Đội quân nhiều AI chia vai: 1 con viết, 1 con kiểm lỗi, 1 con tổng hợp) — vì sao chia vai lại chuẩn hơn ép 1 con làm hết?
  - Chương 4 [6:00–8:15]: 3 giới hạn thực tế hiện tại (ảo giác cộng dồn, chi phí token, rủi ro bảo mật Prompt Injection) — không tô hồng!
  - Chương 5 [8:15–10:15]: 4 kỹ năng con người ngày càng đắt giá trong kỷ nguyên AI Agent 2027.
  - Kết [10:15–11:15]: Tóm gọn tư duy 'làm sếp điều phối AI' thay vì sợ AI thay thế.
- **Hình ảnh (~60% thật / ~40% code):** 60% footage thật dân công nghệ, lập trình, văn phòng hiện đại + 40% 8 sơ đồ drawAlgorithmStepGraph (ReAct loop, Tool Calling, Multi-Agent).
- **Thumbnail thật 100%:** 3 mẫu A/B 16:9: (A) Sơ đồ 1 người điều khiển 4 luồng AI + 'KỶ NGUYÊN AI AGENT', (B) Chatbot vs Agent + 'KHÁC BIỆT 2027', (C) Bàn làm việc hiện đại + 'CÁCH AI TỰ LÀM VIỆC'
- **Kiểu kết & Nhạc nền:** `Long Binge Bridge` · `--tone neutral`
- **Nguồn cần kiểm chứng:** Yao et al. ReAct (Reasoning + Acting) framework, Tool Use / Model Context Protocol (MCP) architecture
