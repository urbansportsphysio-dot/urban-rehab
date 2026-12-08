# Punca sakit belakang tak pergi-pergi (Yamuna Ganesan), HyperFrames, nota edit, FINAL

**Status:** FINAL (8 Dis 2026): `UrbanRehab_PuncaSakit_FINAL.mp4`, 1080x1920 30fps, 58.1 s, HyperFrames `-q delivery`, x264 CRF 16, loudnorm 2-pass + limiter: -14.1 LUFS, puncak -1.5 dBFS, 70 MB. Audit muka final (MediaPipe): 535 frame + 152 frame syot lebar (crop) = **0**. QA zon TikTok lulus.
- Spec preview: 540x960 dengan tera air "PREVIEW".
- Spec final: 1080x1920 30fps, CRF 16, kira-kira -14 LUFS.

**Panjang:** 58.1 s (< 1 minit, permintaan klien). Terdiri daripada 53.5 s cakap dan 4.6 s end card "TINDAKAN".

**Sumber (Drive 1CaDdAXL7jSMo6MdAxP7mBbrkkHFvdtbk):**

| Klip | Kandungan |
|---|---|
| WA0042 | Close-up depan sijil, soalan pembuka |
| WA0043 | Pengenalan, kemudian penerangan dengan model tulang belakang |
| WA0044 | Syot lebar di gym: "semua pesakit berbeza" |
| WA0045 | Syot lebar depan banner: "sakit hilang ≠ pulih", CTA |
| WA0047 / WA0048 / WA0050 | B-roll (konsultasi / latihan atas mat / rawatan) |
| WA0046 | Reel contoh (podcast, gaya kuning/hitam) |
| WA0041 | Putaran 1 s. Tidak digunakan. |

## Transkrip dan perkataan untuk klien semak
Transkrip ialah faster-whisper large-v3, disimpan di scratch `p32/a/words.json`.

| Whisper dengar | Ditulis sebagai |
|---|---|
| "Yemuna" | **Yamuna** |
| "nerf" | **nerve** (grafik tulis "SARAF") |
| "tengkau" | **tengkuk** |
| "pasien" | **pesakit** |

- Whisper terlepas perkataan "Saya,", "Untuk" dan "Tolong". Ketiga-tiganya didengar jelas dan dimasukkan ke dalam caption secara manual.
- "17 years" disebut dalam BI. Grafik menulis "17 TAHUN PENGALAMAN".

## Potongan
Fail `edl.json` disnap ke 20 ms paling senyap dengan `snap_edl.py`, menjadi `edl_snapped.json`. 16 segmen:

1. **HOOK (WA0042):**
   - "Pernah tak kamu orang ingat, kenapa saya punya sakit belakang ni tak pergi-pergi eh"
   - "sakit tengkuk, sakit leher ke apa"
   - "Saya pergi urut atau apa-apa treatment lain dekat luar"
   - "okey. Pasal datang balik pula"
   - "Kenapa tak rasa lega-lega eh?"
2. **Pengenalan (WA0043):** "Saya, Yamuna Ganesan, sebagai seorang fisioterapi yang berpengalaman, 17 years"
3. **Isi (WA0043):**
   - "ramai orang tak tahu yang bukan hanya otot saja yang memainkan peranan. Even tulang dengan disk, nerve, semua memainkan peranan."
   - Dengan model tulang belakang: "Disk ialah, ini tulang dia, di tengah-tengah ini disk. Mungkin disk ini terkeluar atau urat ini tersepit."
4. **WA0044:**
   - "Semua pesakit, dia berbeza", atas B-roll WA0048
   - "Tolong jangan bandingkan pesakit A, B, C"
5. **WA0045:**
   - "Sakit dah hilang. Itu bermaksud bukan kita dah sepenuhnya recover."
   - "Untuk nak tahu kita punya condition ni dah recover ke belum, tolong datang kat kita. Kita akan buat first assessment and consultation."
   - B-roll WA0047 masuk pada "first assessment".

**Dibuang:**
- Semua ulangan dan "Tapi" yang tergantung.
- Jeda ≥ 0.25 s.
- Penerangan panjang WA0043 19–33 s, yang mengulang "semua memainkan peranan".
- Sebahagian besar WA0044 dan WA0045 yang mengulang mesej yang sama.

## Grafik (ikut struktur reel contoh)

| Masa | Babak | Grafik |
|---|---|---|
| 0–6.4 | HOOK | Tag "PERNAH RASA?", stem kuning "SAKIT BELAKANG", stem hitam "TAK PERGI-PERGI?" dengan anak panah berdenyut. Kemudian cip "+ TENGKUK" dan "+ LEHER". |
| 6.4–13.5 | Urut | Ikut "FOUNDER → BISNES" dalam contoh. Kotak "SAYA PERGI / URUT", label "+ rawatan lain di luar", anak panah, kotak hitam "TAPI SAKIT / BALIK!", ikon ulang ↺ berputar. |
| 13.5–15.0 | Soalan | "KENAPA TAK RASA" dengan teks besar "LEGA?" yang bergoyang |
| 15.0–20.9 | Pengenalan | Nama "YAMUNA GANESAN" (wipe), bar "FISIOTERAPIS", kaunter odometer 1→17 "TAHUN PENGALAMAN" |
| 20.9–30.3 | Punca | Ikut cincin konsentrik dalam contoh. Panel krim jatuh dari atas, cincin dan senarai OTOT / TULANG / DISK / SARAF menyala kuning tepat pada setiap perkataan. Tajuk "BUKAN OTOT SAJA!". |
| 30.3–38.3 | Disk | Ikut sorotan "PENGHALANG" dalam contoh. Cip "DISK = kusyen antara tulang", cahaya kuning, "TERKELUAR" (impact), "Atau urat... TERSEPIT!" |
| 38.3–42.5 | Banding | "SEMUA PESAKIT BERBEZA" atas B-roll latihan, kemudian "JANGAN BANDINGKAN" dan kotak A ≠ B ≠ C |
| 42.5–49.7 | Pulih | "SAKIT HILANG" ≠ "DAH PULIH 100%", bar "TAHAP PEMULIHAN" berhenti ~62% dengan label "BELUM 100%!", kemudian "DAH PULIH KE BELUM?" |
| 49.7–53.5 | CTA | "DATANG KE URBAN", kemudian "LANGKAH PERTAMA / FIRST ASSESSMENT / + KONSULTASI" atas B-roll konsultasi |
| 53.5–58.1 | End card | Ikut contoh. Hitam "TINDAKAN:" dengan senarai semak yang ditanda satu-satu, PIP bulat konsultasi, logo, WhatsApp 017-800 8083, Taman Mount Austin. |

**Rekaan (berbeza dari video sebelum ni):**
- **Warna:** gaya "highlighter", kuning #FFD400 / hitam #0E0E0E / krim #F6F0DC.
- **Font:** Anton (woff2 tempatan) untuk stem, dengan bayang keras 8 px "neo-brutalist". Inter 900 untuk caption.
- **Caption:** kotak kuning pada perkataan aktif. Kata kunci kuning.

## Zon selamat dan muka
- Kepala (MediaPipe, `heads.json`):
  - WA0042/43 (dekat): y 630–1266
  - WA0044/45 (lebar): y 735–1080
- Semua grafik di jalur atas, y 298–~670.
- Caption untuk syot dekat: satu baris di atas kepala, bawah pada y 628.
- Caption untuk syot lebar dan B-roll: di bawah dagu, mula y 1118.
- Zum jump-cut berlabuh pada atas kepala, jadi kepala tidak naik ke jalur grafik.
- Logo kecil (119, 234). End card dalam y 292–1190, pusat 0.48.

## Audio
- **Muzik:** "Lofy" oleh macouno (CC BY 3.0, https://www.jamendo.com/track/317391).
  - Paras 0.55 bawah suara (bed kira-kira 14–15 dB di bawah suara selepas mix renderer) dan di-carve (duck) pada suara. Naik ke 1.0 pada end card.
  - **Kredit wajib dalam caption post.**
- **SFX (45):** impact bass (hook, LEGA, TERKELUAR, TERSEPIT), whoosh pada setiap babak, pop pada setiap stem/cip, tick pada kaunter, click pada setiap cincin dan tanda semak, ping, sparkle, scribble, success.

## Bina semula
```
python build.py <hf_project> edl_snapped.json <words.json> --clean   # footage sahaja, untuk audit muka
python build.py <hf_project> edl_snapped.json <words.json> --preview
node ~/.claude/skills/media-use/audio/scripts/carve.mjs --comp index.html
```
