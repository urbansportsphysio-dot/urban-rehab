# Skit: "Sakit 5 tahun, nak sembuh sekali datang?" (sakit bahu), nota edit, FINAL

**Status:** FINAL v2 (2 Dis 2026): `UrbanRehab_Sakit_5_Tahun_FINAL_v2.mp4` (layout zon selamat TikTok). Versi lama: `UrbanRehab_Sakit_5_Tahun_FINAL.mp4`, 1080x1920 30fps, 21.2 s, x264 CRF 16, dialog + SFX (tiada muzik latar), -14.0 LUFS, puncak -1.2 dBFS, 13 MB. Audit muka final = 0 frame.
**Sumber (Drive 2 Dis):** WA0003 dan WA0004 (12 s setiap satu): therapist (scrub hitam, kiri) rawat bahu pesakit atas katil. Tiada video contoh untuk projek ni.

## Transkrip (faster-whisper large-v3, `words.json`)
**WA0003**
- 1.70 T: "Abang, bahu ni dah berapa lama sakit?"
- 4.00 P: "Dah 5 tahun dah sakit."
- 5.84 T: "5 tahun?"
- 6.70 T: "Itu kenapa hari ni **baru** nak datang?" (perkataan "baru" Whisper kurang yakin; sila semak)
- 8.40 P: "Sebelum ni boleh tahan lagi sakit je."
- 11.26 T (pandang kamera): "Okay, jap. Stop jap."

**WA0004**
- 0.66 P: "Abang, berapa lama nak sembuh ni?"
- 2.96 T: "(Kau) kena tengok abang ni condition tu macam mana." Perkataan "Kau" dibuang dari caption, audio kekal.
- 6.22 P: "Kalau hari ni tak boleh?"
- 8.08 T: "Hari ni memang tak boleh lah abang. Baru sekali."

## Struktur v2 (21.2 s)
v2 (2 Dis, permintaan klien): klip "Okay, jap. Stop jap." dibuang dan muzik latar dibuang (SFX kekal). Masa di bawah ikut v1; selepas 8.53 s semua beranjak 1.5 s ke depan.
| Output | Sumber | Grafik | SFX |
|---|---|---|---|
| 0.00 | WA0003 1.55–3.80 | **HOOK** tetap di atas: "SAKIT 5 TAHUN, / NAK SEMBUH SEKALI DATANG?" · kinetic caption (perkataan semasa dalam kotak kuning) | – |
| 2.27 | WA0003 3.92–5.82 | caption | swoosh halus |
| 4.17 | WA0003 5.82–6.60 | punch-in zoom · **5 TAHUN?!** merah bergegar | impact + pop |
| 4.93 | WA0003 6.62–8.08 | caption | swoosh halus |
| 6.40 | WA0003 8.30–10.45 | chip **TAHAN SAKIT: 5 TAHUN** | pop |
| ~~8.53~~ | ~~WA0003 10.95–12.45~~ | **dibuang di v2**: therapist pandang kamera, "Okay, jap. Stop jap." | – |
| 10.03 | WA0004 0.50–2.60 | caption | swoosh |
| 12.13 | WA0004 2.90–5.45 | caption | swoosh halus |
| 14.70 | WA0004 6.10–7.75 | chip **SEMBUH DALAM 1 SESI?** | pop |
| 16.37 | WA0004 7.95–11.10 | cop **BARU SEKALI DATANG!** tepat pada "Baru sekali" | impact |
| 19.50 | end card | logo Urban · "Sakit dah lama? Jangan tunggu lagi." · "Lagi lama tunggu, lagi lama nak pulih." · WhatsApp 017-800 8083 | whoosh, ding, pop |

**Bahagian dibuang:**
- 1.5 s senyap di awal setiap klip.
- Jeda antara ayat yang lebih 0.3 s.
- WA0003 10.45 s ke atas, termasuk "Okay, jap. Stop jap." (v2).
- Hujung WA0004.

**Audio:** dialog asal (highpass 90 Hz, denoise, loudnorm) + SFX. **Tiada muzik latar** (v2, permintaan klien). Mix -14.0 LUFS. Muzik marimba boleh ditambah semula dengan `--music`.
**Muka:** audit MediaPipe setiap frame ke-3 = 0 frame teks/grafik atas kepala. Frame hitam-putih dikecualikan sebab itu efek, bukan grafik. Caption duduk atas badan pesakit, hook di dinding/langsir.

## Render
```bash
python render_skit.py <raw_dir> build out_PREVIEW.mp4 --seg=selfie_multiclass.tflite --audit
python render_skit.py <raw_dir> build out_FINAL.mp4 --final [--music]
```

## Zon selamat TikTok (v2 layout, 2 Dis)
Klien post di TikTok dan dapati hook atas terpotong serta logo tertutup. Sebabnya: skrin telefon lebih tinggi dari 9:16, jadi TikTok potong ~9% kiri dan kanan. Status bar + tab "For You" pula tutup ~12% atas, nama/caption/lokasi tutup ~28% bawah, dan butang like/share tutup ~14% kanan.
Semua grafik kini dalam zon x 0.10–0.86, y 0.12–0.72 (`SAFE_*` dalam `render_skit.py`):
- **Logo:** kecil, kiri atas pada 0.125H.
- **Hook:** 3 baris pada 0.195H, dipusatkan pada x 0.48.
- **Chip / "5 TAHUN?!" / cop:** pada 0.365H, antara hook dan rambut therapist.
- **Caption:** dipindah ke kawasan langsir/katil di kanan-tengah (x 0.61, y 0.495, lebar 0.46W). Kawasan bawah dah ditutup UI TikTok, dan kepala ada di 0.41–0.76H.
- **Semakan:** `../tiktok_safe.py` lukis zon UI TikTok atas frame. Audit muka = 0 frame.
- Format ini kini standard untuk semua video. Lihat `CLAUDE.md` di root repo.
