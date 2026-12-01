# Funny content: "POV: Bila kena tunjuk exercise susah kat pesakit", nota edit, FINAL

**Status:** FINAL (1 Dis 2026): `UrbanRehab_Demo_Penat_FINAL.mp4`, 1080x1920 30fps, 29.5 s, x264 CRF 16, SFX sahaja (tiada muzik latar), -15.3 LUFS, puncak -3.2 dBFS, 32 MB. Audit muka final = 0 frame.
**Sumber (Drive 1 Dis):**
- WA0015 (55 s): pesakit buat BOSU step, therapist terang, pesakit cuba semula dan hilang imbangan, therapist demo, lepas tu penat.
- WA0016: therapist jalan ke dispenser, minum air, tercungap.
- WA0020: therapist masuk bilik rawatan dan rebah atas katil.
- **WA0014 = video contoh** (screen recording reel klinik lain: "POV: When you have to demonstrate a hard exercise to your patient", "That wasn't it. No, no, no. Let me demonstrate." / "Pop, jump, side, side" / "Good?" → penat, minum air, rebah).

**Transkrip:** klip mentah tiada dialog yang boleh diguna. Dalam WA0015 ada bunyi hentakan BOSU pada 5–7 s; WA0016 cuma sembang orang lain di belakang. Whisper hanya keluarkan "Terima kasih" (halusinasi), jadi dialog dibuat sebagai teks BM ikut contoh. Audio contoh ialah sound trending, tidak dimasukkan.

## Struktur (29.5 s)
| Output | Klip (sumber) | Grafik | SFX |
|---|---|---|---|
| 0.00–4.47 | WA0015 33.0–38.6 (1.25x): pesakit cuba BOSU dan hilang imbangan | **HOOK:** caption POV tetap di atas · "Bukan macam tu..." | pop |
| 4.47–6.87 | WA0015 38.6–41.0: therapist masuk | "Tak, tak, tak. Meh saya tunjuk." | swoosh, pop |
| 6.87–11.87 | WA0015 41.0–48.5 (1.5x): demo | **NAIK! · TAHAN! · TURUN! · ULANG!** (pop kuning ikut langkah) | ding setiap langkah |
| 11.87–13.37 | WA0015 48.5–50.0 | "Faham?" | pop |
| 13.37–15.17 | WA0015 50.0–51.8: pegang dada, penat | bateri **TENAGA THERAPIST** 100% → 15% | riser, bip menurun |
| 15.17–18.73 | WA0016 0.3–2.6 (1.3x) + 3.4–6.3 (1.6x): jalan ke dispenser | bateri 15% → 5% | bip |
| 18.73–21.73 | WA0016 6.4–9.4: minum air, tercungap | "Sekejap... nak minum air..." · bateri 5% → 3% | pop, bip |
| 21.73–25.43 | WA0020 0.3–4.0: masuk bilik, rebah atas katil | bateri 3% → 1% | impact (rebah) |
| 25.43–26.53 | freeze | cop **K.O.** · bateri 0% | impact |
| 26.53–29.53 | end card | logo Urban · "Exercise susah? Kami tunjuk step by step sampai anda faham." · WhatsApp 017-800 8083 | whoosh, ding, pop |

**Bahagian dibuang:**
- WA0015: cubaan awal pesakit yang berulang (0–11 s) dan therapist bercakap lama (12–32 s).
- WA0015 51.8 s ke atas: kepala therapist naik masuk kawasan caption, dan hujung klip tangan tutup kamera.
- WA0016: jeda semasa ambil cawan.
- WA0020: hujung klip baring kaku.

**Muzik:** **tiada muzik latar** (permintaan klien 1 Dis: klien letak background sound sendiri dalam app). SFX kekal pada level yang sama macam dalam mix asal (gain loudnorm mix penuh, soft-clip pada 2 impact), puncak -3.2 dBFS. Versi dengan muzik marimba masih boleh dirender dengan `--music`.
**Muka:** audit MediaPipe setiap frame ke-3 = 0 frame teks/grafik atas kepala.
**Trending sound:** kalau nak guna sound reel asal, mute audio video ni dalam app dan pilih "Use audio" dari reel contoh.

## Render
```bash
python render_skit.py <raw_dir> build out_PREVIEW.mp4 --seg=selfie_multiclass.tflite --audit
python render_skit.py <raw_dir> build out_FINAL.mp4 --final            # SFX sahaja
python render_skit.py <raw_dir> build out_FINAL.mp4 --final --music    # dengan muzik marimba
```
