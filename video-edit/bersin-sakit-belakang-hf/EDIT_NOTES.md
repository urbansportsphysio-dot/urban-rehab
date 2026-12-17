# Bersin, batuk, tiba-tiba sakit belakang? (Ms Yamuna, set 4), HyperFrames

**Status:** FINAL (17 Dec 2026): `UrbanRehab_BersinSakitBelakang_FINAL.mp4`, 1080x1920 30fps, x264 CRF 16, 54.6 s, -13.8 LUFS, peak -2.1 dBFS.
Final QA: check passed, no PREVIEW watermark, face audit 510 frames **0 frames**, safe-zone sheet clean.

Earlier: PREVIEW v1 (17 Dec 2026): `UrbanRehab_BersinSakitBelakang_PREVIEW.mp4`, 540x960, 54.6 s, -13.8 LUFS.
QA: hyperframes check passed (0 errors, 0 warnings); face audit 510 frames, **0 frames** (end card skipped); tiktok_safe sheet clean.
The check's own face detector flags "text over face" (info level) in the left column. These are the tiny photos on the
certificates behind her; MediaPipe finds no head there.

Drive folder 1v8n0SOzTGrWcdq_wIa7Clg3_Q0E9giyg ("Ms yamuna 4"): WA0025-WA0028, 720x1280 portrait (WA0028 stored 1280x720, -90 deg).
She stands in front of the certificate wall; from WA0026 she holds a spine model.

## Transcript (faster-whisper large-v3, `words.json`; re-run with a medical-terms prompt for the unsure words)
- WA0025: "Ada tak anda rasa, saya bersin, batuk, eh tiba-tiba rasa sakit belakang? Kenapa ya? Dia ada kaitan dengan spine ke? Ya, dia memang ada kaitan dengan spine. [Bila dia...]"
- WA0026: "Bila kita ada masalah dekat spine, mungkin slip disc atau boleh disc bulge, disc degeneration, apa akan berlaku ialah disc ni akan mengecut. Bila dia mengecut, otot pun mengecut. So sudden movement of like bersin atau batuk."
- WA0027: "Dia adalah movement mengejutkan kepada disc kita. So apa akan jadi? Radangnya akan naik, sensitif pun akan naik juga. So dia punya compression akan jadi lebih sikit. So pasal tu, bila kita bersin atau batuk, kita boleh kadang-kadang rasa sakit turun ke kaki atau rasa semut-semut, macam gigit-gigit atau cucuk-cucuk."
- WA0028: "Ini kerana sebab dia compress dekat kita punya nerve. Jangan takut. Kalau anda rasa macam ni, terus datang ke Urban Sports & Rehab Centre. Saya dengan pasukan saya akan membantu anda. [Thank you.]"
- Unsure (flagged to the client):
  - "turun ke kaki": without the prompt, Whisper heard "terungkan kaki".
  - "gigit-gigit": Whisper heard "gigi-gigi".
  - "pasukan": Whisper heard "pasokan".
  - "lebih sikit": p 0.99 in BM; in English mode Whisper hears "a little bit higher".

## Edit (54.6 s = 51.0 s body + 3.6 s end card)
HK WA0025 0.90-4.80 | Q 5.50-7.84 | Y 9.12-11.14 |
A1 WA0026 0.14-1.98 | A2 2.22-4.96 | A3 5.24-8.18 | A4 8.76-10.32 | A5 10.60-11.48 | A6 11.98-15.14 | A7 15.32-16.95 |
B1 WA0027 0.10-5.20 | B2 5.48-7.40 | B3 7.58-10.40 | B4 10.54-17.90 |
C1 WA0028 0.18-3.70 | C2 4.14-5.48 | C4 5.88-7.24 | C5 7.64-9.74 | C6 9.96-12.40
- Cut:
  - the half-start "Bila dia" at the end of WA0025 (WA0026 restarts with "Bila kita")
  - "Thank you"
  - every pause of about 0.25 s or more (energy gaps)
- Kept: the 0.4 s pause in "Jangan... takut".
- Jump cuts inside a clip alternate a 1.00 / 1.07 punch-in on an inner layer (origin on the head top).
- Every clip change has a "tremor" transition: a shake (x ±22) + blur 12 px + scale 1.06, with a short quake rumble.

## Look: "Amaran Gempa" (seismograph / earthquake alert), new
A sneeze or cough is a sudden quake for the spine. She stands right of centre and holds the spine model at x 380-760, so every graphic sits in a left column x 120-372:
- **Seismograph strip** (y 296-384), on the whole time. The trace scrolls at 110 px/s past a red needle and spikes on each "bersin" / "batuk"; the strip jolts on the big spikes.
- **Cards** (y 402-806):
  - ACHOO! / UHUK! / "tiba-tiba SAKIT BELAKANG?!"
  - "Ada kaitan dengan SPINE?" + "YA ✓" stamp
  - "MASALAH SPINE" 1 slip disc / 2 disc bulge / 3 disc degeneration, then the disc shrinks ("DISC MENGECUT ↓") and the muscle bars squeeze ("OTOT MENGECUT ↓")
  - "GERAKAN MENGEJUT" magnitude 3.1 → 8.4 → 9.1 with BERSIN / BATUK chips, then "= kejutan pada disc"
  - "APA AKAN JADI?" with RADANG ↑ / SENSITIF ↑ / TEKANAN ↑ bars
  - "SIMPTOM": sakit turun ke kaki / semut-semut / gigit-gigit, cucuk-cucuk
  - "SARAF TERTEKAN": two vertebrae squeeze a nerve that turns red
  - "JANGAN TAKUT" + clinic plate + "✓ Pasukan kami sedia membantu"
- **Captions** from y 826: a dark card with an orange left bar, wrapping inside 252 px. There is one caption composition per clip run.
- **End card**: seismograph paper, the trace settles flat, "GEGARAN? STABIL", "Rawat punca sakit belakang anda.", brand, WhatsApp, location.
- **Palette**: card #15171C, paper #F5F0E1, orange #FF6B1A, red #E63B2E.
- **Fonts (new)**: Bebas Neue, Sofia Sans Condensed.
- **Bug found**: ids inside compositions must not reuse root ids. A chip called `#w2` took the root transition blur meant for the video wrapper `#w2`; it is now `#gw2`.

## Heads (`track_*.json`, HeadSeg every 0.5 s)
WA0025 x 450-870 y 378-900; WA0026 x 517-866 y 326-830; WA0027 x 500-890 y 229-850; WA0028 x 480-878 y 262-760.

## Audio
- Voice: voice_prep (-13 LUFS, TP -1) per clip.
- Music: "Pamgaea" by Kevin MacLeod (incompetech.com), CC BY 4.0, at 0.06 under the voice and 0.8 on the end card.
- SFX (`sfx_sources.json`): 21 cues at 0.08-0.16. These are pops on the list items, thuds on the big spikes, an alert beep on "sakit belakang" and "apa akan jadi", swipes on the bars, and a quake rumble at the 3 clip changes.
