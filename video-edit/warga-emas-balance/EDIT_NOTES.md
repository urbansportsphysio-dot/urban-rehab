# Reel: "5 tanda awal warga emas berisiko jatuh" (Amirul), nota edit

**Status:** FINAL dirender (1080x1920, 52.0s, −14.9 LUFS, tanpa watermark).
**Sumber (Drive "Tanda warga emas hilang balance"):** 10 take Amirul (VID-20261126-WA0020/21/23/25/27/28/29/30/31/32), B-roll WA0034 (pakcik berjalan, luar, tiada audio), WA0037 & WA0038 (pesakit latihan balance di parallel bar, Urban).
**Hasil:** **52.0s** (48.4s + 3.6s end card), BM.

## Susunan
| Output | Klip | Ayat | Grafik / FX |
|---|---|---|---|
| 0:00–0:07.4 | WA0020 (B-roll WA0034 dulu) | **HOOK**: "Anda punya mak ayah, bila berjalan selalu tak seimbang, tolong jangan anggap benda ni normal, sebab ni kita kena improvekan dia punya keseimbangan, dia punya muscle." | B-roll pakcik berjalan + tajuk **MAK AYAH SELALU / HILANG IMBANGAN?** · stamp ❌ BUKAN NORMAL! · ⚖ BAIKI KESEIMBANGAN · 💪 KUATKAN OTOT |
| 0:07.4–0:10.8 | WA0021 | "So ni 5 tanda awal warga emas berisiko untuk jatuh." | **5 TANDA** di belakang badan (segmentasi), ⚠ WARGA EMAS BERISIKO JATUH |
| 0:10.8–0:14.9 | WA0023 | 1: "…dia tak stabil, dan dia jalan tu huyung-hayang" | tracker 1-5 (atas) · kad 🚶 JALAN TAK STABIL · **skrin bergoyang** masa "huyung-hayang" · buang "ok" di depan |
| 0:14.9–0:20.1 | WA0025 | 2: "…selalu berpaut pada dinding ataupun perabot. Macam ni contohnya." + demo | kad 🧱 BERPAUT PADA DINDING · WA0027 = take sama (resolusi rendah), tak guna |
| 0:20.1–0:26.1 | WA0029 | 3: "…bila nak bangun dari kerusi dah susah. Contohnya macam ni." + demo bangun pegang pinggang | kad 🪑 SUSAH BANGUN DARI KERUSI · 😣 ADUH, SUSAH NAK BANGUN |
| 0:26.1–0:30.2 | WA0028 | 4: "…langkah tu pendek, lepas tu dia jalan tu perlahan" | kad 👣 LANGKAH PENDEK & PERLAHAN · 🐢 PERLAHAN |
| 0:30.2–0:34.2 | WA0030 | 5: "…selalu rasa pening kepala dan rasa macam nak terjatuh" | kad 😵 PENING & RASA NAK JATUH · skrin bergoyang (pening) |
| 0:34.2–0:43.6 | WA0031 (B-roll WA0037, WA0038) | "So kalau anda ada ibu bapa ataupun nenek ke atuk ke yang ada tanda-tanda ni, cepat-cepat dapatkan rawatan, pergi jumpa fisioterapi untuk bantu mereka selesaikan masalah keseimbangan." | B-roll pesakit latihan balance · ✅ JUMPA FISIOTERAPI · pause 0.56s dipotong |
| 0:43.6–0:48.4 | WA0032 | "So kalau anda datang boleh tekan link dekat bio, boleh follow juga kita punya account untuk lebih banyak tips daripada kami." | kad lokasi Taman Mount Austin · 🔗 LINK DI BIO · insert hijau 🔔 FOLLOW |
| 0:48.4–0:52.0 | end card | | logo · "Mak ayah selalu hilang imbangan? Jumpa fisioterapi kami." · WhatsApp 017-800 8083 · Taman Mount Austin, Johor Bahru |

## Pembetulan subtitle (perlu sahkan)
"masa" → **muscle** · "berkursi" → **dari kerusi** · "huyuh hayang" → **huyung-hayang** · "sempat rasa pening" → **selalu** rasa pening · "ibu apa" → **ibu bapa** · "maslima" (tak jelas) tak dipaparkan · "kesimbangan" → keseimbangan.

## SFX & muzik
impact (buka, BUKAN NORMAL, 5 TANDA) · riser · pop + tick setiap kad tanda · whoosh (goyang, transition blur) · swoosh (B-roll, lokasi) · ding (JUMPA FISIOTERAPI, FOLLOW, end card). Muzik original lebih kuat (0.2, duck 10 dB).

## Pipeline
```bash
ffmpeg -i VID-...-WA00xx.mp4 -vn -ac 1 -ar 16000 WA00xx.wav
python transcribe.py large-v3 ms WA00*.wav ; python align.py WA00xx_wh.json WA00xx.wav WA00xx_al.json
python -I render_balance.py <raw_dir> <work_dir> selfie_multiclass.tflite <build_dir> out.mp4 [--final]
```
