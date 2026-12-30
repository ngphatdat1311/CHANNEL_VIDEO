# STORYBOARD 7 CỘT & BẢN THIẾT KẾ HÌNH/ÂM — `SH_S038_V12`

> **Tập:** `SH-S038` · **Định dạng:** YouTube Shorts `9:16` (`1080×1920 @ 30fps`) · **Mục tiêu:** `49–54s` (`~214` từ TTS)  
> **Phong cách V12.2:** Clean Real-Footage Editorial (`~72%` clip/ảnh quay thật sạch bối cảnh trung tính/châu Á + `~28%` 2 mô hình giải phẫu đổ bóng 2.5D nền kem dịu `#EAE3D2` đồng bộ ánh sáng, 0 sticker rối, 0 HUD pill)  
> **Archetype xoay vòng:** **#4 — Visual Detective Board** (khác hoàn toàn `#1` của `SH_S037`, `#2` của `SH_S036`, `#3` của `SH_S035`)  
> **Giọng đọc:** Nữ `Aoede` (`gemini-3.1-flash-tts-preview`, `--mode paragraph`, `1.00×`) · **Nhạc nền:** `--tone serious` (nghiêm túc/điều tra khoa học, 0 nhạc hài, `-15.8 dB`, 2 cú `BGM_CUT`)  
> **Phụ đề V12.2:** 1 hàng sạch (`3–5` từ/nhịp), chữ trắng viền đen, highlight vàng `#FFD60A` từng từ, `stripAlpha: 0`.

---

## 1. Bảng Storyboard 7 Cột

| Nhịp | Thời lượng dự kiến | Loại nhịp | Lời thoại (Display) | Hình ảnh chính (72% Quay thật / 28% Mô hình 2.5D nền kem `#EAE3D2`) | Hiệu ứng / Chuyển cảnh V12.2 | Âm thanh / Foley / BGM |
|---|---|---|---|---|---|---|
| **B01** | `0.0–6.5s` | `HOOK` | Đi tiệc tất niên, có người nhấp nửa ly bia mặt đã đỏ như tôm luộc — ai cũng trêu nhóm máu tốt, nhưng sự thật hoàn toàn ngược lại! | **Clip thật 1 (0–3.2s):** Cận cảnh rót bia vàng sủi bọt/nâng ly sáng rõ + **Thẻ vàng `drawYellowHookCard`** (`UỐNG 1 NGỤM ĐỎ MẶT / KHÔNG PHẢI MÁU TỐT!`). **Clip thật 2 (3.2–6.5s):** Bạn bè nâng ly trên bàn tiệc ấm áp. | Crossfade mượt `0.22s`, bỏ thẻ vàng sau `3.1s` | Nhạc nền `--tone serious` trầm sâu + Foley cụng ly / rót nước |
| **B02** | `6.5–11.0s` | `TWIST` | Đỏ mặt không phải máu tốt, mà là dấu hiệu gan bạn đang ứ đọng một chất độc cực mạnh! | **Clip thật 3:** Cận cảnh ly bia đặt xuống bàn ánh sáng rõ (nhịp trung tính sáng khớp luma chuẩn bị vào mô hình). | **`BGM_CUT`** ngắt nhạc 1.5s + Zoom-in mượt `1.00 → 1.07` | **`BGM_CUT`** + Foley nhịp gõ cảnh báo |
| **B03–B04** | `11.0–19.0s` | `MECHANISM` | Khi cồn vào cơ thể, gan chia hai bước: bước một biến cồn thành chất độc gây nóng mặt, tim đập nhanh. Bước hai cần enzyme ALDH2 dọn sạch chất độc đó thành dạng vô hại. | **Mô hình 2.5D M01 (`M01_LIVER_2_STEPS` · nền kem dịu `#EAE3D2`):** Lá gan đổ bóng khối 2.5D chân thực + sơ đồ 2 trạm xử lý sống động (Cồn → Trạm 1: Chất độc đỏ cam → Trạm 2: Enzyme `ALDH2` hóa giải thành giấm xanh ngọc vô hại). | Crossfade êm `0.22s` (độ sáng đồng bộ, không nhấp sáng!) | Nhạc nền vào lại mượt + Foley chuyển cảnh |
| **B05** | `19.0–25.0s` | `DATA_BOMB` | Nhưng theo Viện Y tế Quốc gia Mỹ, khoảng 36% người Đông Á mang biến thể gen khiến ALDH2 hoạt động cực chậm. | **Clip thật 4:** Đường phố / không khí sinh hoạt châu Á sáng rõ + con số nổi sạch **`~36% NGƯỜI ĐÔNG Á`** (không hộp UI AI). | Push-in mượt `1.00 → 1.05` | Nhạc nền tăng nhịp điều tra |
| **B06** | `25.0–31.0s` | `VISUAL_CLIMAX` | Chất độc ứ lại trong máu làm mạch máu dưới da giãn rộng, khiến mặt bạn đỏ bừng, nóng ran và choáng váng. | **Mô hình 2.5D M02 (`M02_MICROSCOPE_FLUSH_400X` · nền kem dịu `#EAE3D2`):** Thị kính hiển vi quang học **`400× · GIÃN MẠCH DƯỚI DA`** mô phỏng thành mạch giãn phình từ `100% → 175%` + hồng cầu dồn mạnh + ảnh SEM hồng cầu thật (Public Domain NCI/NIH). | Zoom-Through vào thị kính `400×` | Foley nhịp mạch đập |
| **B07** | `31.0–38.0s` | `WARNING` | Đáng lo nhất: chất độc này gây hại tế bào, khiến người đỏ mặt nếu cố uống thường xuyên có nguy cơ ung thư thực quản cao hơn hẳn. | **Clip thật 5:** Ly bia bị đẩy nhẹ ra xa / đặt xuống bàn ánh sáng rõ (cảnh báo văn minh, 0 hình ghê rợn). | **`BGM_CUT`** ngay *"Đáng lo nhất"* | **`BGM_CUT`** + nhịp nhấn trầm nghiêm túc |
| **B08** | `38.0–42.5s` | `MYTH_BUST` | Vì do gen nên không thể tập uống cho quen hay dùng mẹo che đỏ mặt được đâu. | **Clip thật 6:** Rót ly nước lọc trong veo / trà chanh tươi mát sáng rõ. | Cut sạch gọn | Foley rót nước mát lành |
| **B09** | `42.5–49.5s` | `ENDING` | Tiệc cuối năm nay, thấy bạn mình vừa uống đã đỏ mặt, đừng ép thêm ly nữa — đó là còi báo động đang cứu họ! | **Clip thật 7 (OUTRO_NO_LOGO):** Hai ly nước lọc / trà nâng lên vui vẻ văn minh trong ánh sáng ấm áp, **0 logo kênh**. | Mic-Drop Punchline sạch gọn | Nhạc nền dịu êm kết tròn |

---

## 2. Kế Hoạch Thumbnail 100% Ảnh Chụp Thực Tế (`1080×1920` · 9:16)
- **Nền chính:** 100% ảnh chụp thực tế cận cảnh ly bia vàng bọt trắng sắc nét tương phản cao (sạch logo thương hiệu).
- **Chữ lớn (`1–3` chữ):** **`KHÔNG PHẢI`** (trắng) / **`MÁU TỐT!`** (vàng `#FFD60A`), 0 viền khung hộp, 0 sơ đồ vẽ code.
