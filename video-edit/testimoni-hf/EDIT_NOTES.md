# Testimoni pesakit (sakit belakang, 22 sesi), HyperFrames, nota edit, FINAL

**Status:** FINAL (7 Dis 2026): `UrbanRehab_Testimoni_FINAL.mp4`, 1080x1920 30fps, 53.6 s, HyperFrames `-q delivery`, loudnorm 2-pass + limiter: -14.0 LUFS, puncak -1.4 dBFS, 78 MB. Audit muka final: 433 frame, **0**. Caption dirender seperti preview (nama "Mas Mati" dan perkataan yang ditanda belum disahkan klien).
**Panjang:** 53.5 s (< 1 minit, permintaan klien): 49.9 s cakap + 3.6 s end card.
**Sumber (Drive 7 Dis):**
- WA0039: 83 s, satu kamera statik, pesakit duduk di gym.
- WA0041: 6.8 s, B-roll pesakit buat latihan band di wall bar (dari belakang).

## Transkrip penuh (faster-whisper large-v3)
"Saya [Mas Mati?], saya adalah pesakit Urban Sports dan saya dah mula buat rawatan mulai daripada bulan Oktober hari tu. Masa tu saya datang dalam keadaan yang amat sakit sebab saya susah untuk tidur, duduk dan semua aktiviti memang [menggagalkan?] lah bagi saya. So bila saya dapat rekomen daripada anak saudara, dia suruh datang sini, saya pun buat rawatan dari sini. Saya ambil 22 sesi dan dari sekarang mulai Disember saya dah merasa selesa. Saya rasa segala aktiviti yang dulu saya [tak?] boleh buat, sekarang saya dah boleh lakukan. Saya rasa berterima kasih lah dengan Urban, dengan dia punya terapis... So saya rekomen lah untuk sesiapa yang ada masalah back pain, [sila?] datang lah kemari. Sebab terapis yang ni ada terapis yang terlatih. So mereka akan guide you sampai you betul-betul sihat, and then you boleh repeat juga untuk masa yang akan datang. Kalau you dah habis session, you boleh datang walk-in lagi. Just call je ataupun buat appointment ataupun walk-in pun boleh, mereka terima. Ok, terima kasih."

**Untuk klien semak:**
- **Nama pesakit:** Whisper dengar "Mas Mati". Caption tunjuk "Mas Mati", sila betulkan ejaan.
- **"menggagalkan":** mungkin "menyusahkan" / "mengganggu".
- **"sila datang":** Whisper dengar "setika".
- **"yang dulu saya boleh buat":** kemungkinan "tak boleh".

## Potongan (`edl.json`, masa sumber WA0039; sempadan disemak dengan envelope tenaga 50 ms)
**Hook dulu:**
- "Masa tu saya datang dalam keadaan yang amat sakit, sebab saya susah untuk | tidur, | duduk dan semua aktiviti ... bagi saya." (11.08–21.16, 3 potongan buang jeda)

**Lepas tu:**
- Pengenalan: "Saya ..., saya adalah pesakit Urban Sports" (1.22–5.40)
- "saya dah mula buat rawatan ... Oktober hari tu." (5.98–10.72)
- "Saya ambil 22 sesi" (27.64–30.56) + "dari sekarang mulai Disember saya dah merasa selesa." (30.90–34.56), atas **B-roll WA0041**
- "Saya rasa | segala aktiviti ... sekarang saya dah boleh lakukan." (34.56–40.30)
- "Saya rasa berterima kasih dengan Urban" (40.80–43.36)
- "Saya recommend lah untuk sesiapa yang ada masalah back pain, | sila datang lah kemari." (52.32–57.42)
- "Sebab terapis ... terlatih." (57.92–61.02)
- "So mereka akan | guide you sampai you betul-betul sihat." (61.46–65.70)
- "Just call je ataupun buat appointment ataupun | walk-in pun boleh, mereka terima." (73.72–79.74)

**Dibuang:**
- Cerita anak saudara (21–27.6).
- Ayat terima kasih yang panjang (43.4–50.5).
- "repeat juga / masa yang akan datang / habis session walk-in lagi" (66–73, ulangan CTA).
- "Ok, terima kasih" penutup.
- Semua jeda ≥ 0.3 s.

Jump cut kamera statik disorok dengan zum berselang-seli pada muka (1.16–1.38x, origin 520,900) dan B-roll.

## Grafik
| Masa | Babak | Grafik |
|---|---|---|
| 0.0–9.5 | HOOK | Petikan serif italik "“Saya datang dalam keadaan *amat sakit*" → kad "SEBELUM RAWATAN": Susah tidur ✕ / Susah duduk ✕ / Semua aktiviti terganggu ✕ (muncul tepat pada "tidur", "duduk", "aktiviti") |
| 9.5–18.4 | Pengenalan | Kad ★★★★★ "Pesakit Urban Sports · Testimoni sebenar · sakit belakang" + garis masa OKT → DIS ("Mula rawatan") |
| 18.4–25.0 | B-roll latihan | Kaunter "22 sesi fisioterapi" berpusing 1→22 · bar Oktober → Disember terisi · pill "✓ Dah rasa *selesa*" |
| 25.0–32.7 | Sekarang | Kad "SEKARANG": Boleh tidur ✓ / Boleh duduk ✓ / Aktiviti macam dulu ✓ (tanda ✓ pada "sekarang") · pill "♥ Terima kasih, Urban!" |
| 32.7–44.6 | Syor | "Ada masalah **BACK PAIN**? Saya syorkan datang sini." · lencana "✓ Terapis terlatih / Dibimbing sampai betul-betul sihat" |
| 44.6–49.9 | Cara datang | 3 butang Call / Appointment / Walk-in muncul tepat pada setiap perkataan |
| 49.9–53.5 | End card | Petikan "“Sekarang saya dah boleh lakukan semua aktiviti." — Pesakit Urban Sports, 22 sesi · logo · WhatsApp 017-800 8083 |

**Rekaan (berbeza dari video sebelum ni):**
- **Gaya:** "warm review". Kad plum #2A1631 dengan aksen gradien rose #F2637E → peach #FFB38A, bintang emas.
- **Font:** Playfair Display italik untuk kata-kata pesakit, Montserrat untuk UI.
- **Ikon:** garis SVG (katil, kerusi, berjalan, telefon, kalendar).
- **Caption:** Montserrat putih, garis bawah gradien bawah perkataan aktif, berlabuh di bawah y 1236 (bawah dagu).

## Zon selamat dan muka
- **Kepala pesakit** (kamera statik, MediaPipe pada crop): x 418–635, y 787–1054 selepas zum. Semua kad di jalur atas y 300–760, caption di bawah dagu.
- **`hyperframes check`:** ok. `../tiktok_safe.py`: bersih.
- **Audit muka** (`../sesi-fisio-hf/face_audit.py --crop=240,600,840,1200`): 433 frame, **0**. B-roll (pesakit dari belakang) dan end card dikecualikan. Kad B-roll dirapatkan supaya tak kena tudung.

## Audio
- **Suara:** audio asal (highpass 80 Hz, afftdn, loudnorm -16).
- **Muzik:** "Lucky Acoustic" oleh Jesse Keller (Jamendo, **CC BY 3.0**, https://www.jamendo.com/track/1540859), akustik hangat.
  - Volume 0.11 bawah suara, 0.5 pada end card.
  - Carve HyperFrames. **Jalankan carve semula selepas setiap build.**
  - Suara -18.5 LUFS vs muzik+SFX -31.8 LUFS.
- **SFX lembut (Freesound CC0 + HyperFrames):** whoosh, pop, tick, success, click, sparkle, ping.
- **Preview:** -14.5 LUFS, puncak -1.1 dBFS.
- **Kredit wajib:** "Music: Lucky Acoustic by Jesse Keller (CC BY 3.0)".

## Bina dan render
```bash
python edl.py WA0039_16k.wav edl.json                                # cut list (hand-checked boundaries)
python build.py <hf_project> edl.json assembled_words.json [--preview]
node <skills>/media-use/audio/scripts/carve.mjs --comp index.html    # after every build
npx hyperframes check --json && npx hyperframes render . -o full.mp4 -q draft
python build.py <hf_project> edl.json assembled_words.json --clean   # index_clean.html: render with -c, then delete it
python ../sesi-fisio-hf/face_audit.py full.mp4 clean.mp4 selfie_multiclass.tflite audit/ --skip=18.4-24.98,49.87-53.5 --crop=240,600,840,1200
```
`assembled_words.json` = Whisper word times on the assembled voice (timeline time), with fixes in `build.py` (`FIX`, `DROP`).
