# Funny content: "Bila pesakit cerita kisah hidup dia...", nota edit, FINAL

**Status:** FINAL (28 Nov 2026): `UrbanRehab_Pesakit_Cerita_FINAL.mp4`, 1080x1920 30fps, 17.1 s, x264 CRF 16, -14.7 LUFS, 15 MB. Audit muka final = 0 frame.
**Sumber (Drive 28 Nov):**
- WA0018: therapist pegang resistance band.
- WA0023: salinan WA0018 resolusi rendah, tak diguna.
- WA0020: kettlebell, bongkok dan kemudian berdiri.
- WA0022: cable handle.
- WA0024: bola Swiss.
- **WA0025 = video contoh** (screen recording reel klinik lain: "When the patient is telling you their whole life story and you're waiting to show them the next exercise").

**Transkrip:** semua klip tiada percakapan, cuma bunyi bilik (-50 hingga -56 dB). Whisper cuma keluarkan halusinasi ("Thank you for watching"), jadi tiada subtitle. Klip contoh pun tiada audio.

## Struktur (17.1 s)
| Output | Klip (sumber) | Grafik | SFX |
|---|---|---|---|
| 0.0–2.5 | WA0018 0.3–2.8: pegang band, tunggu | **HOOK:** caption meme tetap di atas sepanjang video · gelembung pesakit "Dulu masa saya kecil kan..." | pop |
| 2.5–4.9 | WA0020 0.8–3.2: beku separuh bongkok, pandang kamera | ⏱ 10 MINIT KEMUDIAN · "...lepas tu saya pindah JB..." | swoosh, tick x3, pop |
| 4.9–7.4 | WA0022 2.5–5.0: pegang cable, angguk | ⏱ 25 MINIT KEMUDIAN · "...anak saudara saya pulak kahwin..." (gelembung bawah dagu) | swoosh, tick x3, pop |
| 7.4–9.9 | WA0024 1.5–4.0: tunggu atas bola | ⏱ 40 MINIT KEMUDIAN · "...kucing jiran saya pun sakit lutut tau!" | swoosh, tick x3, pop |
| 9.9–12.3 | WA0020 3.6–6.0: hulur kettlebell, "dah boleh mula?" | ⏱ 1 JAM KEMUDIAN · "Eh, tadi saya cerita sampai mana?" | swoosh, tick x3, pop |
| 12.3–13.2 | WA0018 6.9–7.8: lepas band, senyum | | swoosh |
| 13.2–14.1 | freeze frame | cop merah **SESI DAH HABIS** | impact, muzik berhenti |
| 14.1–17.1 | end card | logo Urban · "Kami sabar dengar cerita anda, dan rawat sampai pulih." · WhatsApp 017-800 8083 | whoosh, ding, pop |

**Bahagian dibuang:**
- Bahagian kaku yang berulang dalam setiap klip: band 3–6.9 s, cable 0–2.5 s dan 5–7 s, bola 0–1.5 s dan 4–5.8 s.
- Saat therapist berjalan keluar frame.

**Muzik:** groove marimba ringan (sintesis sendiri, bebas hak cipta) yang berhenti tepat pada punchline, kemudian sambung semula di end card. Loudness -14 LUFS.
**Muka:** audit segmentasi (MediaPipe, setiap frame ke-3) = 0 frame grafik atas kepala/muka.
**Trending sound:** kalau nak guna sound reel asal, mute audio video ni dalam app dan tekan "Use audio" dari reel contoh.

## Render
```bash
python render_skit.py <raw_dir> build out_PREVIEW.mp4 --seg=selfie_multiclass.tflite --audit
python render_skit.py <raw_dir> build out_FINAL.mp4 --final
```
