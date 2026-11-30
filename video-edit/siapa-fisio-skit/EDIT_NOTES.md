# Funny content: "Wah, cepatnya awak pulih! Siapa fisioterapi awak?", nota edit, FINAL

**Status:** FINAL (30 Nov 2026): `UrbanRehab_Siapa_Fisio_FINAL.mp4`, 1080x1920 30fps, 12.0 s, x264 CRF 16, -14.5 LUFS, 10 MB. Audit muka final = 0 frame.
**Sumber (Drive 30 Nov):**
- WA0022: therapist duduk, lip-sync soalan.
- WA0023: duduk, pakai cermin mata, kemudian bangun.
- WA0024: pakai cermin mata, bangun, kemudian jalan bergaya ke kamera.
- WA0026: pesakit (tudung) tunjuk "awak lah".
- **WA0025 = video contoh** (screen recording reel klinik lain: "Wow, you recovered so fast! / Who's your physical therapist? / You are..." + trending sound).

**Transkrip:** klip mentah tiada percakapan sebenar (gerak bibir sahaja / bunyi bilik, -51 hingga -54 dB; WA0023 ada bunyi bangun dari kerusi). Whisper hanya keluarkan halusinasi, jadi teks dialog ditulis ikut contoh dalam BM. Audio contoh ialah lagu trending, tidak dimasukkan.

## Struktur (12.0 s), potongan ikut masa contoh
| Output | Klip (sumber) | Teks | SFX |
|---|---|---|---|
| 0.00–3.57 | WA0022 0.0–3.6 | chip **LEPAS 3 BULAN REHAB...** (hook konteks) · "Wah, cepatnya awak pulih!" → (2.35 s) "Siapa fisioterapi awak?" | pop ×2 |
| 3.57–5.07 | WA0026 1.1–2.6: pesakit tunjuk | "Awak lah..." (atas kepala) | swoosh, pop |
| 5.07–6.43 | WA0023 0.3–1.7: pakai cermin mata | "Eh... saya ke?" (atas kepala) · flash putih bila cermin mata dipakai | swoosh, riser, sparkle |
| 6.43–7.43 | WA0024 2.0–3.4 (1.4x): bangun, gaya | flash · zoom punch ikut beat | impact |
| 7.43–9.03 | WA0024 3.5–6.7 (2x): jalan bergaya ke kamera | "Biasa lah..." · zoom punch ikut beat | swoosh, pop |
| 9.03–12.03 | end card | logo Urban · "Nak pulih cepat macam ni?" · "Rehab dengan physio kami." · WhatsApp 017-800 8083 | whoosh, ding, pop |

**Bahagian dibuang:**
- WA0022: hujung 0.5 s yang kaku.
- WA0026: awal dan akhir klip yang kaku.
- WA0023: bahagian bangun yang kabur. WA0024 dah ada bahagian bangun yang lebih jelas.
- WA0024: 1.5 s pertama (ulang pakai cermin mata) dan hujung klip.

**Muzik:** groove marimba ringan (sintesis sendiri). Loudness -14.5 LUFS.
**Muka:** audit MediaPipe, setiap frame ke-3 (kecuali frame flash) = 0 frame teks/grafik atas kepala.
**Trending sound:** kalau nak guna sound reel asal, mute audio video ni dalam app dan pilih "Use audio" dari reel contoh. Potongan dah ikut masa contoh.

## Render
```bash
python render_skit.py <raw_dir> build out_PREVIEW.mp4 --seg=selfie_multiclass.tflite --audit
python render_skit.py <raw_dir> build out_FINAL.mp4 --final
```
