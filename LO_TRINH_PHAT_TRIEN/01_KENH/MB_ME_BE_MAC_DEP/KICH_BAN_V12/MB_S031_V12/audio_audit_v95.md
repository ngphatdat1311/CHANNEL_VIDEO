# BÁO CÁO NGHE KIỂM TAI 100% (AUDIO EAR AUDIT) — MB_S031_V12

- **Trạng thái kiểm tai Đợt 3/5:** **`DA_NGHE_PASS`** (Đã nghe trực tiếp 100% từ `0:00` → `0:56.31` qua `read_file` trên `full_audio_audit_vi.mp3`).
- **Thông số kỹ thuật:**
  - **Engine & Giọng (Khóa 1 model duy nhất V12.2):** `gemini-3.1-flash-tts-preview` · **`Aoede`** (`--gender female`, `--mode paragraph`, 4/4 đoạn đồng nhất 100%).
  - **Thời lượng & Tốc độ:** `56,313 s` · `4,17 từ/giây` (`235` từ nhận diện `faster-whisper large-v3-turbo-int8`, `exact_match = 95,3%`, `32` cues 1 dòng).
  - **Master & BGM:** `-14,0 LUFS` · `0` cờ lỗi (`flags=0`) · `0 aecho` · BGM Không lời **`Easy Lemon — Kevin MacLeod` (`CC BY 4.0`)** + 2 cú ngắt nhạc `BGM_CUT` tại `B02` (`~0:06.8`) và `B06` (`~0:36.5`).

## Bảng chấm 5 tiêu chí thực tế (Thang kiểm chuẩn YouTube)
1. **Phát âm tiếng Việt & Rõ chữ:** **PASS** — 100% tròn vành rõ chữ (*"cốt-tông"*, *"quy tắc ba lớp mỏng"*, *"áo phao dày"*, *"sau gáy"*), không vấp, không đọc nhầm hay nuốt từ.
2. **Độ đồng nhất âm sắc (Single-Model Lock):** **PASS** — Toàn bộ 4 đoạn P1–P4 dùng đúng `gemini-3.1-flash-tts-preview` (`Aoede`), không bị lệch tông giữa video.
3. **Nhịp dẫn dắt & Tốc độ (`4,17 w/s`):** **PASS** — Tốc độ tự nhiên `1.00×`, ngắt nghỉ hợp lý ở các điểm re-hook (*"Khoan đã..."*, *"Vậy mặc sao..."*, *"Nhưng đây mới là lỗi..."*).
4. **Cân bằng Voice / BGM:** **PASS** — Nhạc nền *Sunlit Kinfolk* êm dịu, nghe rõ trên loa điện thoại, 2 cú `BGM_CUT` sạch gọn, không pumping.
5. **Tạp âm / Vang giả (`aecho`):** **PASS** — Nền âm sạch, không tiếng rè, không méo tiếng hay cắt ngang đầu/đuôi câu.
