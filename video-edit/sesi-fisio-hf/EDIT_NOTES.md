# "Sekali fisio, terus sembuh?" (HyperFrames), nota edit, FINAL

**Status:** FINAL (4 Dis 2026): `UrbanRehab_SekaliFisio_FINAL.mp4`, 1080x1920 30fps, 37.2 s, HyperFrames render `-q delivery` (12 Mbps), audio loudnorm 2-pass + limiter: -14.3 LUFS, puncak -1.3 dBFS, 56 MB. Audit muka final: 339 frame, **0** dengan grafik atas kepala. Check HyperFrames: ok (0 error).
**Alat:** [HyperFrames](https://hyperframes.heygen.com) 0.10.11 (HTML + GSAP dirender jadi MP4), atas permintaan klien.
**Sumber (Drive 4 Dis):**
- WA0007: gym.
- WA0008 dan WA0009: bilik rawatan.
- WA0010: depan kedai, shot lebar.
- WA0011: depan kedai, dekat.
- WA0012: depan poster.
- WA0014: B-roll therapist rawat belakang pesakit (tiada suara).

## Transkrip (faster-whisper large-v3, `words_p.json`, `w12_words.json`)
| Klip | Ayat (yang dipakai) |
|---|---|
| WA0007 | **HOOK:** "Baru sekali buat fisio, tapi expect sakit terus hilang? Sebenarnya tak semestinya macam tu." |
| WA0008 | "Ada pesakit yang nampak perubahan lepas beberapa sesi, tapi ada juga pesakit yang ambil masa yang panjang untuk recover, bergantung kepada dia punya **kecederaan**, bergantung kepada tahap dia punya kesakitan tu lah." |
| WA0009 | "Setiap orang, dia punya badan ni ada proses pemulihan yang berbeza." |
| WA0010 | "So, jangan fokus untuk berapa kali **kena** datang. Fokus untuk cara pemulihan yang betul dulu." |
| WA0011 | "So kalau anda ada sebarang sakit, boleh komen dekat bawah apa anda punya sakit. Nanti kita akan bantu anda untuk dapatkan rawatan." |
| WA0012 | "Kalau anda nak book appointment, boleh tekan **link** dekat bio. Boleh follow juga kita punya account untuk lebih banyak tips yang lebih menarik." |

**Perkataan untuk klien semak:**
- **"kecederaan":** Whisper dengar "kecerahan".
- **"kena datang":** tanpa prompt Whisper dengar "yang akan datang".
- **"link":** tanpa prompt Whisper dengar "ni".

**Dibuang:**
- WA0007: 0–1.5 s (masuk frame).
- WA0012: percubaan pertama "Kalau nak dapatkan rawatan, boleh tekan ni dekat bio. And then kalau nak book appointment" (ulangan) dan senyap 4.4–4.85 s.
- Senyap awal dan akhir setiap klip.

## Timeline (37.2 s)
| Masa | Footage | Grafik (motion) | SFX |
|---|---|---|---|
| 0.00–4.32 | WA0007 1.50+ | **HOOK** "SEKALI FISIO, / TERUS SEMBUH?" (frame 0 dah ada tajuk) + pill SESI 01 + garis mint; pada "tak semestinya" garis coral coret "TERUS SEMBUH?", tag "Tak semestinya ✕", punch-in 1.07 | impact bass, pen scribble, pop |
| 4.32–15.22 | WA0008 0.52+ (B-roll WA0014 4.42–7.62) | Kad "Tempoh pulih tak sama": bar Pesakit A penuh cepat (beberapa sesi ✓), Pesakit B penuh perlahan berdetik → "Bergantung kepada" + 01 Jenis kecederaan + 02 Tahap kesakitan | whoosh ×2, paper swipe, clock tick ×3, pop ×3 |
| 15.22–18.37 | WA0009 1.15+ | Graf 3 lengkung pemulihan A/B/C dilukis → "BERBEZA" coral, punch-in | whoosh, sparkle |
| 18.37–23.17 | WA0010 0.78+ (push-in perlahan) | "✕ Jangan fokus" + kaunter sesi berpusing 1→12 + coret coral → kad "FOKUS: Cara pemulihan yang betul" + tanda ✓ + garis bawah "betul" | tick ×6, impact, swipe, success |
| 23.17–29.12 | WA0011 1.10+ | Kotak komen menaip "Sakit lutut… / Sakit bahu… / Sakit pinggang…" → butang hantar → balasan Urban "Kami bantu anda dapatkan rawatan ✓", punch-in | swipe, menaip, hantar, pop |
| 29.12–33.82 | WA0012 4.80+ | Kad profil Urban: jari tekan "Book appointment" (ripple) + "↑ Link di bio" → tekan "+ Follow" jadi "✓ Following" + "+ Lagi banyak tips" | swipe, click ×2, success, pop |
| 33.82–37.22 | end card | Panel krim naik: logo, "Urban Sports & Rehab Centre", "Fisioterapi & rehabilitasi sukan", WhatsApp 017-800 8083, Taman Mount Austin | whoosh, sparkle |

**Caption:**
- Perkataan demi perkataan (3–4 perkataan). Perkataan aktif jadi mint dan naik sedikit.
- Latar gelap lut sinar ikut saiz teks.
- Duduk bawah dagu ikut ukuran kepala setiap shot. Bagi shot lebar WA0010, caption duduk atas kepala.

**Rekaan (berbeza dari video sebelum ni):**
- **Warna:** kad kaca teal gelap, aksen mint #7FE0C2 dan coral #FF7A5C, teks krim.
- **Font:** Outfit dan Space Mono.
- **Motif:** "perjalanan pemulihan" (bar, graf, kaunter sesi, UI komen dan profil).

## Zon selamat dan muka
- **Zon selamat:** semua teks dalam zon selamat TikTok / Reels / Shorts (`hyperframes check`: x 120–888, y 288–1248, kanan 780 di bawah y 840) dan dalam zon rumah `../tiktok_safe.py`.
- **Logo:** 120,232 (bawah tab TikTok).
- **Kad:** jalur atas y 334–700, iaitu atas kepala. Ukuran kepala (MediaPipe): y 560–1050 untuk shot dekat, dan 1095–1214 untuk shot lebar.
- **Audit muka (`face_audit.py`, render penuh vs render bersih, setiap frame ke-3):** 339 frame, 4 frame ≥1%.
  - 19.3 dan 20.7 s: 1%, kepala kecil shot lebar.
  - 7.5–7.6 s: lapisan bayang atas kembali semasa B-roll tamat, dah dibetulkan untuk final.
  - Tiada kad atau caption atas muka.

## Audio
- **Suara:** audio asal setiap klip (highpass 80 Hz, afftdn, loudnorm -16 masa transcode proxy).
- **Muzik:** "Inspiring Progress" oleh Soundrider/Dope (Jamendo, **CC BY 3.0**, https://www.jamendo.com/track/1670591), 128 BPM, masuk pada downbeat 7.525 s.
  - Volume 0.13 bawah suara, naik ke 0.55 pada end card, fade keluar.
  - Carve HyperFrames (`carve.mjs`): dip -7 hingga -15 dB pada 250 Hz–2.5 kHz. **Jalankan carve semula selepas setiap `build.py`** (build menulis semula index.html).
  - Suara -20.5 LUFS vs muzik+SFX -27.8 LUFS dalam mix (suara 7 dB di atas).
- **SFX:** rakaman sebenar dari Freesound (melalui Openverse, semua **CC0**):
  - pbimal (click)
  - Mafon2 (pop)
  - ListenTonyBoy (pen scribble)
  - Kastenfrosch (send)
  - GabFitzgerald (approval)
  - Frank1100 (paper swipe)
  - trullilulli (clock tick)
  - sam_daiya (typing)
  - LloydEvans09 (whoosh)
  - qubodup (swosh)

  Tambahan: HyperFrames bundled (Pixabay licence: impact-bass-1, sparkle).
- **Loudness akhir:** preview dinormalkan ke -14.9 LUFS, puncak -1.3 dBFS.
- **Kredit wajib (CC BY):** "Music: Inspiring Progress by Soundrider/Dope (CC BY 3.0)". Letak dalam caption post.

## Bina dan render
```bash
python build.py <hf_project> words_p.json w12_words.json [--preview]      # writes index.html + compositions/
node <skills>/media-use/audio/scripts/carve.mjs --comp index.html          # carve the music bed (after every build)
npx hyperframes check --json
npx hyperframes render . -o full.mp4 -q draft                              # preview
python build.py <hf_project> words_p.json w12_words.json --clean && npx hyperframes render . -c index_clean.html -o clean.mp4 -q draft
rm index_clean.html                                                        # only one root composition may stay in the project
python face_audit.py full.mp4 clean.mp4 selfie_multiclass.tflite audit/ --skip=33.82-37.3
```
Footage proxy: 1080x1920 H.264 CRF 17 g=15. Muzik, SFX dan logo dalam `assets/` projek (scratch, bukan git).
