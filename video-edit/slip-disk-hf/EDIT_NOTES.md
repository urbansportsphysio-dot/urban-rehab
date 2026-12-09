# Slip disk? Kena operasi ke? (Yamuna Ganesan), HyperFrames, nota edit, PREVIEW

**Status:** PREVIEW v2 (9 Dis 2026). v1 → v2: klien minta buang 45–47 s ("Perlukah pembedahan atau", silap cakap), dan kad CTA ditukar. Fail: `UrbanRehab_SlipDisk_PREVIEW.mp4`, 540x960 dengan tera air "PREVIEW", kira-kira -14 LUFS. v2: 56.5 s, -14.1 LUFS, puncak -1.3 dBFS, 10.2 MB. Audit muka (MediaPipe, 522 frame, end card dilangkau) = **0** (v1 juga 0). QA zon TikTok lulus. Final hanya selepas klien kata **"Render final"**. Spec final: 1080x1920 30fps, HyperFrames `-q delivery`, x264 CRF 16, loudnorm 2-pass + limiter.

**Panjang:** 56.4 s (< 1 minit, permintaan klien). Terdiri daripada 52.2 s cakap dan 4.2 s end card "TINDAKAN".

**Sumber (Drive 1rvNXxk-HZpsmk59bpiZ7WQb9Z1cSFi5Y):**

| Klip | Kandungan |
|---|---|
| WA0007 (16 s) | Lakonan pesakit panik, duduk di gym: hook |
| WA0009 (138 s) | Penerangan: duduk dengan model tulang belakang (0–76 s), kemudian berdiri di wall bar (CTA) |
| WA0008 (6 s, landskap) | B-roll: fisio rawat pesakit atas mat. Tiada suara. Whisper reka "Terima kasih kerana menonton!" pada bunyi bilik, diabaikan. |
| WA0050 (7 s, landskap) | B-roll: fisio terangkan kepada pesakit atas katil. Ada suara BI yang tak berkaitan, jadi digunakan tanpa bunyi (PIP end card). |
| WA0046 | Reel contoh (podcast kuning/hitam, sama dengan video punca-sakit) |

## Transkrip dan perkataan untuk klien semak
faster-whisper large-v3 dengan cap masa perkataan, disimpan di scratch `p33/a/words.json`.

| Whisper dengar | Ditulis sebagai |
|---|---|
| "Slick Disk" | **slip disk** |
| "fizioterapi" | **fisioterapi** |
| "Rehab Center" | **Rehab Centre** |

Bahagian BI dikekalkan dalam caption seperti yang disebut ("you definitely can go back to your daily activity without the operations", "Then, I think it's a time for you to go and see a doctor"). Grafik ditulis dalam BM.

## Potongan
`edl.json` (18 baris pilihan tangan) → `split_pauses.py` (buang jeda dalaman > 0.34 s, pad 0.09 s) → `snap_edl.py` (snap ke 20 ms paling senyap) → `edl_snapped.json`, 28 segmen, 52.24 s. (Segmen WA0009 121.26–123.65 "Perlukah pembedahan atau" dibuang dari `edl_snapped.json` dan `heads.json` atas permintaan klien.)

1. **HOOK (WA0007):** "Ha? Slip disk? Doktor cakap slip disk? Saya kena buat operation ke? Selepas operation saya boleh berjalan ke? Macam mana ni? Ada tak anda terfikir macam tu?"
2. "Jangan panik. Tunggu, tunggu, tunggu."
3. "Sepanjang saya 17 tahun berpengalaman sebagai fisioterapi, saya pernah rawat ramai pesakit yang ada slip disk tanpa mereka buat operasi."
4. "Dengan treatment fisioterapi, kita tidak perlu pergi untuk operasi. You definitely can go back to your daily activity without the operations."
5. **Tanda bahaya:** "But let's say, kaki saya lemah sangat… saya rasa tak boleh kencing, tak boleh berak. Then, I think it's a time for you to go and see a doctor."
6. "Tapi, dia macam disturb saya punya daily activity. Susah nak kerja, susah nak jalan, rasa kebas ataupun rasa sakit turun kat kaki."
7. **CTA (wall bar):** "~~Perlukah pembedahan atau~~ (dibuang, silap cakap) saya boleh buat treatment dan saya boleh recover? Nak tahu? Perlu datang. Kami Urban Sports and Rehab Centre."

**Dibuang:** semua ulangan dan permulaan semula, jeda janggal, WA0009 23–38 s (ulang mesej "tak perlu operasi"), 72–121 s (penerangan panjang yang berulang), dan "ataupun… sebenarnya" yang tergantung.

## Grafik (ikut struktur reel contoh)

| Masa | Babak | Grafik |
|---|---|---|
| 0–8.2 | HOOK | Tag merah "DOKTOR KATA...", cip putih "Slip disk" (impact) → anak panah → cip merah "Operasi?" yang bergegar (ikut "FOUNDER → BISNES"), cip navy "Boleh jalan lagi?", garis ECG merah. Kemudian kad "Pernah **panik** macam ni?". Zum masuk dan gegar pada "operation". |
| 8.2–10.2 | Tenang | Kad mint "Jangan panik." dengan ikon pause, tiga titik "TUNGGU" menyala pada setiap "tunggu". |
| 10.2–14.0 | Kredibiliti | Kad dengan cincin gauge biru mengisi ke "17 TAHUN", "Yamuna Ganesan", "Fisioterapis". |
| 14.0–20.1 | Bukti | Kad video B-roll WA0008 (rawatan atas mat), label "RAMAI PESAKIT SLIP DISK", cip "✓ Pulih tanpa operasi" (kad setinggi 336 px supaya caption muat di atas kepala). |
| 20.1–24.1 | Imbang | Ikut seesaw dalam contoh: "✕ Operasi" vs "Fisio + senaman", neraca condong ke fisio pada "treatment", garis merah memotong "Operasi" pada "tidak perlu", label "KEBANYAKAN KES: TAK PERLU OPERASI". |
| 24.1–28.9 | Aktiviti | Kad "Balik ke **aktiviti harian** ✓" dengan 4 ikon: JALAN / KERJA / SUKAN / TIDUR. |
| 28.9–36.7 | Tanda bahaya | Ikut sorotan "PENGHALANG": cahaya merah berdenyut, "⚠ Tanda bahaya", 3 cip "Kaki lemah sangat / Tak boleh kencing / Tak boleh berak" tepat pada perkataan, kemudian "✚ Jumpa doktor" + "SEGERA, JANGAN TUNGGU". |
| 36.7–45.3 | Bila perlu fisio | Kad "Cuma **aktiviti harian** terganggu?", cip di sebelah kanan kepala: Susah kerja / Susah jalan / Rasa kebas / Sakit turun ke kaki. |
| 45.3–52.2 | CTA | Kad "Boleh **rawat** & **recover?**": "rawat" biru pada "treatment", "recover?" hijau dengan ✓ pada "recover", kemudian "Nak tahu? **Perlu datang.**", kemudian kad logo Urban + Taman Mount Austin. |
| 52.2–56.4 | End card | Ikut contoh: "Tindakan:" dengan senarai semak yang ditanda satu-satu, PIP bulat (B-roll WA0050), logo, butang WhatsApp 017-800 8083, Taman Mount Austin. |

**Rekaan (berbeza dari semua video sebelum ni):**
- **Gaya:** "kad aplikasi klinikal".
- **Warna:** navy #0B1E3F, biru elektrik #2F6BFF, merah amaran #FF3B3B, mint #10C98F, atas kad putih bucu bulat dengan bayang lembut.
- **Font:** Bricolage Grotesque 800 untuk tajuk, Inter untuk UI dan caption (woff2 tempatan).
- **Ikon:** SVG sendiri (amaran, palang doktor, tanda semak, pin lokasi, ikon aktiviti).
- **Caption:** pil putih, perkataan aktif biru.

## Zon selamat dan muka
- Kepala (MediaPipe HeadSeg, `heads.json`, kesatuan per segmen): y 660–1311 dan x ≤ 687 dalam setiap syot.
- Semua kad di jalur atas, x 132–912 dan y 292–~690. Cip "bila perlu fisio" di rel kanan (tepi kanan x 858) bersebelahan kepala, x1 kepala ≤ 615 untuk segmen itu.
- Caption satu baris, bawahnya = atas kepala − 26 (dihadkan ke y 600–760).
  - Segmen 9 (14.0–17.3 s): beliau condong ke depan, jadi caption dinaikkan ke bawah y 698. Audit pertama jumpa 2 frame di sini, dan selepas pembetulan audit diulang.
- Zum jump-cut berlabuh pada atas kepala, jadi kepala tidak naik ke jalur grafik.
- Logo kecil di (119, 234). End card dalam y 292–1130, pusat 0.48.

## Audio
- **Suara:** highpass, afftdn, compressor, loudnorm -16 per klip.
- **Muzik:** "Wallpaper" oleh Kevin MacLeod (incompetech.com), CC BY 4.0.
  - Paras 0.15 bawah suara. Diukur pada render: muzik kira-kira 12 dB di bawah suara (renderer ini tidak kurangkan muzik, jadi paras 0.4 asal terlalu kuat, cuma ~4 dB di bawah suara). Naik ke 0.8 pada end card, fade keluar.
  - **Kredit wajib dalam caption post:** "Music: Wallpaper by Kevin MacLeod (incompetech.com), CC BY 4.0".
- **SFX premium (54):** Sonniss GDC Game Audio Bundle (2020/2023/2026). Royalty-free, boleh guna komersial, tiada kredit diperlukan. Sumber fail ada di scratch `p33/sfx_raw/sources.json`.
  - Impact/boom/punch pada "slip disk", "operation", "treatment", "tanda bahaya" dan "jumpa doktor".
  - Whoosh pada setiap babak, pop/bubble pada setiap cip, tick pada "tunggu".
  - Riser ke "17", notif pada "tanpa operasi", amaran pada setiap tanda bahaya, click pada setiap simptom dan tanda semak.

## Bina semula
```
python heads.py <footage_dir> edl_snapped.json selfie_multiclass.tflite heads.json
python build.py <hf_project> edl_snapped.json <words.json> --clean     # footage sahaja, untuk audit muka
python build.py <hf_project> edl_snapped.json <words.json> --preview
hyperframes render -q draft -o full.mp4 ; hyperframes render -q draft -c index_clean.html -o clean.mp4
python ../sesi-fisio-hf/face_audit.py full.mp4 clean.mp4 selfie_multiclass.tflite out --skip=52.2-57
python ../tiktok_safe.py full.mp4 sheet.png <t...>
```
