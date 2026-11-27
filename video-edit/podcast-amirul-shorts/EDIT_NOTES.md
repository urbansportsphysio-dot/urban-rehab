# The Healing Mic: 7 klip TikTok dari episod "ACL Injury: Why Recovery Takes 1 Year" (Yamuna & Amirul), nota edit

**Status:** FINAL (27 Nov 2026). 7 fail `HealingMic_ACL_<nama>.mp4`, 1080x1920 30fps, x264 CRF 16, audio loudnorm (-15 hingga -16 LUFS), 55–100 MB setiap satu.
**Sumber:** episod penuh (IMG_9012 + IMG_9013, mezzanine 1080x1920) + transkrip forced-aligned (`aligned.json` dari `podcast-st-physio-acl`), dibetulkan dengan `fix_transcript.py` (PHRASE_FIX / SUB_FIX yang sama dengan subtitle episod penuh).
**Gaya:** sama macam shorts ACL sebelum ni: kinetic caption perkataan demi perkataan (perkataan penting dalam kotak berwarna), chip di atas kepala, badge Healing Mic, progress bar, name tag, SFX, muzik, end card + WhatsApp. Grafik & end card dalam BM (perbualan BM/English).
**Baru untuk episod ni:**
- Crop ikut penutur (`"who": "A"|"Y"`): Amirul kanan / Yamuna kiri dalam two-shot, zoom ~1.75x. Kalau muka penutur tak dijumpai (kamera dah zoom / orang luar frame), auto guna wide.
- Kad "beat" atas latar blur: senarai (`type: list`) dan graf bar animasi (`type: bars`).
- Muzik lebih kuat (gain 0.18, duck ke -12 dB; dulu 0.13 / -14 dB).
- **Grafik tak halang muka** (permintaan klien): model segmentasi MediaPipe selfie_multiclass (`--seg=`) cari rambut + muka pada 3 frame setiap potongan. Chip kekal di atas kepala (0.135H) bila kawasan tu kosong; kalau tak, turun ke ruang kosong tertinggi; close-up kamera (muka penuh tengah frame) → chip di dada + caption turun ke 0.845H. Name tag turun di bawah dagu bila perlu (caption ikut turun masa tag keluar). Badge Healing Mic disembunyi kalau kepala sampai penjuru kiri atas. Gambar orang kecil dalam banner diabaikan.
- **Audit** (`--audit`): setiap frame ke-3 dibandingkan piksel grafik vs piksel kepala; laporan + gambar di `build/audit/`. Keputusan akhir: s2, s3, s5 = 0 frame; selebihnya hanya 1–9 frame terpencil dengan liputan 0–2% (rambut terjuntai di bahu / progress bar di hujung rambut), tiada pada muka.
- Caption: ayat baru (termasuk selepas potongan) mula dengan huruf besar.

## Klip
| # | Fail | Tajuk / hook | Panjang | Sumber |
|---|---|---|---|---|
| 1 | `s1_tiga_kali` | "Saya ada pasien seorang yang dah tiga kali kena ACL." "Tiga kali?" "...semua sebab jatuh bilik air." | 36s | 9:38–10:29 |
| 2 | `s2_satu_tahun` | "Untuk ACL ni untuk kita get back main sukan balik, ambil masa satu tahun. Tak boleh kurang lah." | 50s | 10:35 + 20:21–22:00 |
| 3 | `s3_lima_otot` | "Ramai orang bila exercise, banyak fokus dekat quads saja... calf dengan glutes ramai orang abaikan." | 50s | 15:30–18:00 |
| 4 | `s4_sakit_pinggang` | "Ramai juga patient yang datang sini, dia bukan sakit ACL, dia kata sakit pinggang." | 42s | 12:27–14:33 |
| 5 | `s5_jangan_youtube` | "Untuk ACL memang jangan tengok YouTube ataupun tengok TikTok ke apa-apa." | 46s | 28:53–30:15 |
| 6 | `s6_bengkak` | "Sebenarnya ramai orang tak tahu kenapa joint tu jadi bengkak. Sebab otot tu tak kuat." | 38s | 30:45–31:47 |
| 7 | `s7_boleh_jalan` | "Ramai orang ingat kalau dah boleh jalan, dah boleh naik turun tangga, it's okay. Very wrong actually." | 46s | 22:19–24:21 |

Masa sumber = masa dalam audio gabungan (IMG_9012 + IMG_9013). Butiran setiap potongan, chip dan kad dalam `specs/*.json`.

## Grafik utama
- **1:** 3 KALI KENA ACL! · ✗ BUKAN SEBAB SUKAN → JATUH BILIK AIR · "SAYA BUKAN ATLET" / TAK PERLU REHAB? · kad KALI PERTAMA (rehab hospital sahaja, < 10 sesi) · KALI KE-2 (tak konsisten, < 3 bulan) · KALI KE-3 ✓ proper rehab + B-roll hamstring atas bola · KENA ACL KALI KEDUA? → SEBAB TAK BUAT PROPER REHAB.
- **2:** ACL = 1 TAHUN / TAK BOLEH KURANG! · 1 TAHUN?! TERKEJUT · 6 BULAN: DAH BOLEH JALAN / DAH OKAY? · "SAYA MAIN FUN JE" / 1 TAHUN UNTUK ATLET JE? · ✗ TAK JUGA! · LUTUT KENA TAHAN SAMPAI TUA · KEKUATAN ≥ 90% berbanding kaki sihat · ✓ SEMINGGU 3 KALI, SAMPAI 1 TAHUN + montaj B-roll (ROM → step → lunge → agility).
- **3:** FOKUS QUADS JE? · CALF & GLUTES ✗ SELALU DIABAIKAN · 5 OTOT WAJIB KUAT · #1 CALF (GASTROCNEMIUS)/SERAP HENTAKAN · #2 VMO/SOKONG LUTUT · #3 VASTUS LATERALIS · #4 GLUTEUS MEDIUS · #5 GLUTEUS MAXIMUS · kad senarai 5 otot.
- **4:** SAKIT PINGGANG? · BUKAN SAKIT ACL... · ACL SURGERY 10 TAHUN LEPAS · OTOT LUTUT MASIH LEMAH · OTOT LAIN COMPENSATE · DULU: SAKIT LUTUT → LAMA-LAMA: SAKIT PINGGANG · 5-10 TAHUN KEMUDIAN: PINGGANG · ANKLE · LEHER.
- **5:** ✗ JANGAN IKUT YOUTUBE / TIKTOK · ✓ RIGHT EXERCISE ✓ RIGHT TIME (Yamuna) · "SAYA TENGOK YOUTUBE..." · TAK SESUAI UNTUK SEMUA · VIDEO: WEEK 2 DAH JALAN vs PESAKIT: WEEK 4 BELUM BENGKOK · ✓ BUAT ASSESSMENT DULU · SALAH EXERCISE = LAGI SAKIT / RECOVERY LAGI LAMBAT.
- **6:** KENAPA LUTUT BENGKAK? / OTOT TAK KUAT · DAH 6-7 BULAN / MASIH BENGKAK / TAPI TAK SAKIT · kad bar "SIAPA TANGGUNG BEBAN?" (otot kuat: otot 85% sendi 25% → otot lemah: otot 25% sendi 90%) · ✓ KUATKAN OTOT!
- **7:** DAH BOLEH JALAN ✓ NAIK TURUN TANGGA ✓ → = DAH PULIH? SALAH! · cerita pesakit Yamuna: ACL 12-13 TAHUN LEPAS · REHAB ~3 BULAN JE · < 3 KALI SEMINGGU · SUPER WEAK! · MULA SEMULA DARI BASIC · OTOT MASIH TAK KUAT → COMPENSATE.

## Pipeline
```bash
python fix_transcript.py aligned.json aligned_fixed.json words.txt
python -I render_short.py specs/s1_tiga_kali.json mezz1080.mp4 a48.wav aligned_fixed.json broll build out.mp4 --check   # semak potongan sahaja
python -I render_short.py specs/s1_tiga_kali.json mezz1080.mp4 a48.wav aligned_fixed.json broll build out.mp4 --seg=selfie_multiclass.tflite [--audit] [--final]
```
B-roll latihan (klip baru dari klien 27 Nov, WA0002 lama dah pernah guna dalam content lain, jadi diganti):
- Klip 1, "baru buat proper rehab": `VID-20261127-WA0003.mp4` (hamstring curl atas bola dengan therapist).
- Klip 2, montaj perjalanan 1 tahun: `WA0005` ROM lutut awal ("Itu setahun tu untuk orang yang konsisten") → `WA0004` step/balance ("Selepas operasi") → `WA0006` lunge dengan bola berat ("sampailah satu tahun") → `WA0007` agility cone ("seminggu tiga kali kena datang").
- Belum diguna: tiada (semua 5 klip baru dipakai). Klip landskap dipapar penuh atas latar blur (`broll_frame`).
Final HD: guna `HQ_WINDOWS` dari 4K asal IMG_9013 (crop penutur 1.75x perlukan sumber lebih besar dari 1080 supaya tajam).
- Offset IMG_9013 dalam timeline gabungan = 388.2667 s (disahkan dengan padanan frame).
- Setiap short: potongan dengan jarak < 4 s digabung jadi satu window [a-0.6, b+0.8], dipotong dari 4K (libx264 CRF 14, 30fps), diberi kepada render melalui env `HQ_WINDOWS='[[a,b,path],...]'`, kemudian dipadam.
- Audit final: s3, s5 = 0 frame; s1 = 5 frame (0%); s2, s4 = 1 frame (0%); s7 = 2 frame (≤1%); s6 = 10 frame (≤2%, chip/tag kena hujung rambut di bahu atau bawah dagu). Tiada grafik atas mata/hidung/mulut.
