# AUDIO AUDIT REPORT V12.0 — `KH_LONG_11_V12`

- **Tập:** `KH_LONG_11_V12` — *4 bí mật khoa học trong bếp Việt: sai 1 độ là hỏng món!* (`16:9` Long · Kênh `KH`)
- **Trạng thái kiểm thính (`PART H`):** `DA_NGHE_100%_THUC_TE` (qua `read_file`)

## 1. Khóa 1 Model TTS Duy Nhất & Nhịp Độ Tự Nhiên (`1.00×`)
- **Model khóa duy nhất:** `gemini-3.1-flash-tts-preview` (giọng `Orus`, Bắc chuẩn, `--mode paragraph`, 20/20 đoạn đồng nhất — tự xoay API key `#k1 -> #k2 -> #k3` khi gặp quota 429 nhưng giữ nguyên 100% cùng 1 model, 0 pha tạp model 2.5/VieNeu).
- **Tổng thời lượng:** `690.389s` (`11 phút 30.4 giây`).
- **Tốc độ nói tự nhiên:** `4.10 từ/giây` (nằm gọn trong chuẩn Long `4.00–4.65 w/s`, `atempo = 1.00×`, `0 aecho`).
- **Word-level alignment (`word_aligner_v12.py` · `small-int8`):** `2,828` từ, `exact_match = 88.6%`, xuất `/tmp/kh_long_11_v12/audio/word_timestamps.json` + `audio_timing_v9.json`.

## 2. Kết Quả Nghe Kiểm Chứng 100% Giọng Đọc (`dialogue_master_vi.wav`)
Đã chia 4 mảnh liên tiếp và nghe trọn vẹn 100% bằng `read_file`:
1. `audit_p1.mp3` (`00:00 → 02:52.6`, Intro + Ch.1 Phở): Sạch 100%, phát âm chuẩn `collagen`, `gelatin`, `Maillard`, `Tonkotsu`, `100°C`, `85–90°C`. 0 lỗi lặp từ / vỡ tiếng.
2. `audit_p2.mp3` (`02:52.6 → 05:45.2`, Ch.2 Nước mắm Phú Quốc): Sạch 100%, phát âm chuẩn `Clostridium`, `Pseudomonas`, `protease`, `pepsin`, `trypsin`, `glutamat`, `umami`, `TCVN 5107`. 0 lỗi lặp từ / vỡ tiếng.
3. `audit_p3.mp3` (`05:45.2 → 08:37.8`, Ch.3 Bánh chưng xanh ngọc): Sạch 100%, phát âm chuẩn `clorofin`, `ion magie`, `ion hydro`, `pheophitin`, `amilozo`, `amilopectin`. 0 lỗi lặp từ / vỡ tiếng.
4. `audit_p4.mp3` (`08:37.8 → 11:30.4`, Ch.4 Cà phê phin nhôm + Outro): Sạch 100%, phát âm chuẩn `SCA`, `tanin`, `polyphenol`, `cacbonic`, `205 W/m·K`, `inox`, `82°C`, `92–94°C`, lời dẫn mượt nối sang `KH_LONG_10`.

## 3. Mix 4-Track BGM Xoay Vòng + CapCut SFX + CC0 Foley & 2 Vòng Nghe Mix
- **4 BGM không lời xoay vòng (crossfade 2.0s đúng ranh giới chương):**
  1. `00:00.0 → 03:20.3` (Intro + Ch.1 Phở): `bgm_satire_funkorama.mp3`
  2. `03:20.3 → 06:18.1` (Ch.2 Nước mắm): `bgm_tech_newer_wave.mp3`
  3. `06:18.1 → 08:44.9` (Ch.3 Bánh chưng): `bgm_tiktok_chill_wave.mp3`
  4. `08:44.9 → 11:30.4` (Ch.4 Cà phê + Outro): `bgm_curious_investigations.mp3`
- **12 điểm `BGM_CUT`** đồng bộ từ `audio_timing_v9.json` (drop êm xuống `0.12` + hồi mượt `0.30s`, không sidechain pumping).
- **SFX & Foley:** `33` cues CapCut SFX (`capcut_sfx_studio.py`) + `21` cues CC0 Foley thực tế (nước sôi, xèo chảo, giọt nước, đồng hồ, kính hiển vi, gõ gỗ thùng chượp, lật giấy, ly thủy tinh, sub drop).
- **Vòng nghe mix 1 (`audit_mix_transitions.mp3`):** Phát hiện BGM ở `-28.5 dB` hơi nổi dải trống/bass ở Intro & Ch.1–Ch.2, nghe dài 11 phút có thể mỏi tai.
- **Vòng sửa & nghe mix 2 (`audit_mix_transitions.mp3`):** Hạ BGM `-5.5 dB` xuống `-34.0/-34.5 dB` + lọc EQ `highpass=120Hz, lowpass=8500Hz, -2.5dB @ 2.2kHz` nhường dải giọng nói → Nghe lại 5 vùng chuyển chương (100s) qua `read_file`: giọng `Orus` sáng rõ, BGM êm dịu chuẩn phim tài liệu khoa học, chuyển chương & SFX mượt.
- **Chỉ số Master (`master_final_sfx_vi.wav`, 48kHz stereo, 2-pass `loudnorm` + `ebur128`):**
  - Integrated Loudness: **`-14.0 LUFS`**
  - Loudness Range: **`3.0 LU`**
  - True Peak: **`-1.5 dBTP`**

## 4. Phụ Đề Soft CC (`phu_de_vi.srt`) & Phonetic SRT (`tts_vi.srt`)
- `phu_de_vi.srt`: `197` cues 2 dòng sạch (`≤ 42 ký tự/dòng`, max `4.40s/cue`, `0` ngắt dòng treo từ) — sẽ dùng làm Soft CC cho Long `16:9` (không burn-in).
- `tts_vi.srt`: `197` cues thuần âm vị tiếng Việt (`0` chữ số Ả Rập).
- **Auto-QA Đợt 3 (`qa_check.py --channel KH --format long --audio-timing --srt --tts-srt`):** **`0 FAIL`** (`[PASS]`).
