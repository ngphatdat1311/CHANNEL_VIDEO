# KIỂM ĐỊNH ÂM THANH & PHỤ ĐỀ MỀM — `KH_LONG_12_V12` (V2 MASTER — `Gemini 3.1 Puck`)

- **Tập:** `KH_LONG_12_V12` (*7 bẫy vật lý vô hình trên đường phố Việt Nam bạn gặp mỗi ngày*)
- **Kênh / Format:** `KH` (*Khoa Học Giải Mã*) · Long `16:9` (`1920×1080 @ 24fps` CFR Rec.709)
- **Trạng thái nghe thẩm định (PART H):** `DA_NGHE_100%_PASS` (đã nghe toàn bộ 4 phân đoạn `audit_p1..p4.mp3` từ `00:00 → 11:04.4` bằng `read_file`)

---

## 1. Khóa Single-Model Voiceover (`100% Gemini 3.1 Flash TTS Preview — Puck`)

- **Model & Giọng:** `gemini-3.1-flash-tts-preview` · Giọng nam **`Puck`** (`mode = paragraph`, 20/20 đoạn đồng nhất 100% cùng 1 model, tuyệt đối không pha tạp model).
- **Tổng thời lượng master:** **`664.366s`** (`11 phút 04,4 giây`) · Tốc độ trung bình **`4.36 từ/giây`** (nhịp kể chuyện documentary chuẩn vàng, `0` WARN tốc độ trên `qa_check.py`).
- **Kiểm tra phát âm thực tế (100% Ear Audit):** Mọi thuật ngữ kỹ thuật (*Hydroplaning*, *NASA Walter Horne*, *Bernoulli*, *Vapor Lock*, *DOT 3/4*, *Pascal*, *bugi*, *đèo Bảo Lộc/Hải Vân/Prenn/Ô Quy Hồ*) phát âm rõ nét, truyền cảm, nhấn nhá tự nhiên tại 4 cú *Sawtooth Re-Hook*, `0` lặp chữ, `0` hụt cuối.
- **Căn mốc từng từ:** `faster-whisper large-v3-turbo-int8` → `word_timestamps.json` (`2,895` từ, `exact_match = 93.7%`).

---

## 2. Bản Trộn Nhạc Nền Xoay Vòng 4 Track (CC BY 4.0)

- **Chuẩn loudness đo FFmpeg `ebur128`:** Integrated **`-13.7 LUFS`** · True Peak **`-1.5 dBFS`** · `LRA 3.5 LU` · **`0 aecho`** · Sidechain ducking mượt theo giọng đọc, crossfade `1.5s` tại ranh giới chương.

| Chương | Thời điểm chính xác (`audio_timing_v9.json`) | Beat | Nhạc nền (Kevin MacLeod — CC BY 4.0) |
| :--- | :--- | :---: | :--- |
| `CH1_INTRO` | `00:00 → 01:07` (`0.25s → 67.46s`) | `B01–B06` | `bgm_doc_deep_noise.mp3` (*Deep Noise*) |
| `CH2_RAIN_HYDRO` | `01:08 → 03:27` (`67.78s → 207.42s`) | `B07–B18` | `bgm_tech_cipher.mp3` (*Cipher*) |
| `CH3_TRUCK_BERNOULLI` | `03:28 → 05:54` (`207.74s → 353.87s`) | `B19–B30` | `bgm_tech_newer_wave.mp3` (*Newer Wave*) |
| `CH4_TIRE_BRAKE` | `05:54 → 08:46` (`354.19s → 525.60s`) | `B31–B44` | `bgm_editorial_spy_glass.mp3` (*Spy Glass*) |
| `CH5_HYDROLOCK_RULES` | `08:46 → 10:43` (`525.92s → 642.70s`) | `B45–B54` | `bgm_doc_deep_noise.mp3` (*Deep Noise*) |
| `CH6_OUTRO` | `10:43 → 11:04` (`643.02s → 663.55s`) | `B55–B56` | `bgm_doc_deep_noise.mp3` (fade-out `2.5s`) |

---

## 3. Kiểm Định Phụ Đề Mềm `phu_de_vi.srt`

- **`203` cue chuẩn Soft CC (nhúng `mov_text`, KHÔNG burn lên hình):** `≤ 2 dòng/cue`, `≤ 42 ký tự/dòng`, đã chuẩn hóa sạch toàn bộ ký hiệu **`25–30%`**, **`120°C`**, **`230°C`**, **`140–155°C`**, **`400–500°C`**, **`ml`**, **`bugi`**, `0` lỗi xẻ đôi từ ghép, `0` lỗi treo từ, `0` lỗi tốc độ (`0 FAIL`).
