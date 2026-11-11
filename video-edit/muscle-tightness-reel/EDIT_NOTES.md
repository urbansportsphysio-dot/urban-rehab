# Reel: "Otot selalu tegang walaupun kerap massage?", nota edit, PREVIEW v2 (dengan B-roll klinik)

**Status:** preview sahaja (540x960, watermark). Final 1080x1920 **belum render**.
**Sumber (Drive):** 5 take berasingan (VID-20261111-WA0004/6/8/10/12), therapist lelaki bercakap ke kamera di 5 lokasi klinik.
**Hasil:** 5 klip (38s mentah) → **27.4s** (23.6s cakap + 3.8s end card). Bahasa: BM.

## Susunan & keputusan
| Output | Klip | Ayat | Keputusan |
|---|---|---|---|
| 0:00–0:03.8 | WA0004 | "Perasan tak kenapa kita punya otot ni selalu tegang walaupun kita dah kerap pergi massage?" | **HOOK**, buang "Okey" |
| 0:03.8–0:08.3 | WA0012 | "Sebenarnya tak semestinya massage ni boleh bantu untuk kurangkan ketegangan muscle." | "muscle ni" → **"massage ni"** (perlu sahkan) |
| 0:08.3–0:12.8 | WA0006 | "Kadang-kadang dia terjadi sebab kita punya otot ni kurang bekerja, ataupun kita punya otot ni overuse." | simpan |
| 0:12.8–0:18.5 | WA0008 | "Tapi kalau anda jumpa fisioterapi, kami akan bantu anda untuk cari punca masalah dan bantu anda untuk tingkatkan anda punya pergerakan." | buang hujung "anda punya muscle…" (terputus) |
| 0:18.5–0:23.6 | WA0010 | "So, kalau anda ada masalah ketegangan otot, boleh komen kat bawah. Kita akan bantu anda untuk hilangkan anda punya muscle tightness." | **guna take ke-2**; buang take 1 ("…datang chat kat kita tempat. Sekejap, sekejap.") |
| 0:23.6–0:27.4 | end card | | logo Urban · "Otot selalu tegang? Jumpa fisioterapi kami." · WhatsApp 017-800 8083 · "atau komen di bawah" |

## Graphics (band atas kepala, tak kena muka)
OTOT SELALU TEGANG? → WALAUPUN KERAP MASSAGE? · ❌ TAK SEMESTINYA → MASSAGE = HILANG TEGANG? · OTOT KURANG BEKERJA → ATAU OVERUSE · JUMPA FISIOTERAPI → ✓ CARI PUNCA MASALAH → ✓ TINGKATKAN PERGERAKAN · OTOT TEGANG? → KOMEN DI BAWAH ↓
Kinetic caption BM (otot/tegang merah, massage kuning, fisioterapi/punca/pergerakan hijau), badge logo Urban kiri atas, punch-in kecil pada setiap pertukaran klip.

## SFX & audio
impact (buka) · pop ("tegang", "massage") · impact ("semestinya") · swoosh setiap tukar lokasi · pop ("kurang", "overuse") · ding ("fisioterapi") · tick ("punca", "pergerakan") · pop + sparkle ("komen") · whoosh + ding (end card). Muzik original, duck 15 dB. Setiap take diseimbangkan kekuatan suaranya (dirakam pada jarak berbeza), −14 LUFS.

```bash
python -I align.py <clip>_w.json <clip>.wav <clip>_al.json        # per clip
python -I render_reel.py <raw_dir> <work_dir> <build_dir> out.mp4 [--final]
```

## v2: B-roll klinik (gambar berkaitan)
Footage klinik sendiri (dari folder sebelum ni), tiada isu copyright. Suara terus berjalan di bawah:
| Output | Ayat | B-roll |
|---|---|---|
| ~8.8–10.6s | "…sebab kita punya otot ni kurang bekerja" | latihan otot bola antara lutut atas gym ball (podcast ACL 2, WA0019) |
| ~10.6–12.8s | "…ataupun… overuse" | lompat step box (podcast ACL 3, WA0017) |
| ~15.2–16.6s | "…cari punca masalah" | therapist menilai pesakit atas mat (podcast ACL 1, WA0004) |
| ~16.6–18.5s | "…tingkatkan pergerakan" | bridge atas foam roller dengan therapist (podcast ACL 3, WA0022) |
Push-in perlahan pada setiap B-roll; swoosh masuk B-roll. Fail B-roll disalin ke `<raw_dir>/../broll/`.
