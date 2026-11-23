# Reel: "Strok: 6 bulan pertama (golden period)", nota edit, PREVIEW v2

**Status:** preview sahaja (540x960, watermark). Final 1080x1920 **belum render**.
**Sumber (Drive "Stroke golden period"):** 5 take therapist (VID-20261123-WA0014/15/17/18/19), WA0016 (2s senyap, tak guna), 4 B-roll rehab strok (WA0020 jalan di parallel bar, WA0021 bola di parallel bar, WA0022 latihan tangan di wall bar, WA0023 pesakit kerusi roda di wall bar), **WA0024 = video contoh** (huzeifastudio "Before & After CapCut", sisi EDITED).
**Hasil:** **34.8s** (31.2s cakap + 3.6s end card), BM, −14.7 LUFS.

## Gaya (ikut video contoh)
- Caption **kotak putih kecil, teks hitam bold, huruf kecil**, 2–4 perkataan, paras dada
- **Zoom jump-cut**: wide ↔ close bertukar setiap ayat
- **Kad ikon atas kepala** (kotak hitam + emoji + label): 🧠 OTAK CEPAT ADAPT · ⏳ JANGAN TUNGGU · 🔁 KONSISTEN
- **Kad lokasi** (v2, permintaan client): kad putih besar, pin merah, "**Taman Mount Austin, / Johor Bahru**", turun dari atas
- **Tajuk di belakang orang** (therapist di-segment, background ditukar tekstur gelap): **6 BULAN PERTAMA** + pill GOLDEN PERIOD STROK, macam "5 Teknik" dalam contoh
- **Bulatan putih di belakang subjek** semasa "lagi cepat buat rehab, lagi cepat recovery" + (v2) **graf anak panah hijau naik di belakang badan**, chip ⚡ REHAB AWAL dan 📈 RECOVERY LAGI CEPAT
- **Insert hijau skrin penuh** macam "SAVE" dalam contoh: 🔔 **FOLLOW** dan 📤 **SHARE** (suara terus berjalan)
- **Transition blur** antara take + whoosh; B-roll dengan push-in perlahan

## Susunan & keputusan
| Output | Take | Ayat | Keputusan |
|---|---|---|---|
| 0:00–0:05.5 | WA0014 | "Kalau anda punya keluarga dah kena strok, enam bulan pertama sangat penting untuk bantu mereka punya proses recovery." | **HOOK** + 6 BULAN PERTAMA di belakang |
| 0:05.5–0:10.6 | WA0015 | "Bila enam bulan pertama ni, kita punya otak untuk pesakit strok ni, dia akan lebih cepat untuk adapt certain movement." | buang "So"; Whisper "pressure stroke" → **pesakit strok** · B-roll jalan parallel bar |
| 0:10.6–0:13.0 | WA0015 | "Lagi cepat anda buat rehab, lagi cepat anda punya recovery." | bulatan putih |
| 0:13.0–0:19.4 | WA0017 | "Jangan tunggu lama-lama, dapatkan cepat rawatan, dan yang paling penting kena konsisten buat rehab supaya lagi cepat anda punya proses recovery." | "rehat" → **rehab**; "puasa dekalvi" → **proses recovery** (perlu sahkan); buang hujung "je lah" · B-roll latihan tangan & wall bar |
| 0:19.4–0:25.8 | WA0018 | "Yang mana tengah tengok video ni, ada keluarga yang dah kena strok boleh cepat-cepat hantar diorang untuk buat rehab. Boleh datang juga, kita dekat area Taman Mount Austin, Johor Bahru." | buang stutter "ada yang"; buang frasa tak jelas "dekat kedepan tempat"; "Monastir" → **Mount Austin** (perlu sahkan) · B-roll bola parallel bar |
| 0:25.8–0:31.2 | WA0019 | "Untuk lebih banyak tips yang lebih menarik, boleh follow dulu kita punya account dan boleh share juga kita punya video untuk hari ni." | insert FOLLOW & SHARE |
| 0:31.2–0:34.8 | end card | | logo · "Keluarga kena strok? Jangan tunggu. Mula rehab awal." · WhatsApp 017-800 8083 · Taman Mount Austin, Johor Bahru |

## SFX & muzik
impact (buka, tajuk 6 BULAN) · sparkle (bulatan putih) · pop (kad ikon) · swoosh (B-roll) · whoosh (blur transition) · ding (FOLLOW, SHARE) · whoosh + ding end card. Muzik original agak kuat (duck 11 dB).

## Teknikal
Segmentasi orang: model MediaPipe selfie_multiclass_256x256 dijalankan dengan LiteRT (`pip install ai-edge-litert`), hanya pada frame efek.
`python -I render_ref.py <raw_dir> <work_dir> selfie_multiclass.tflite <build_dir> out.mp4 [--final]`
