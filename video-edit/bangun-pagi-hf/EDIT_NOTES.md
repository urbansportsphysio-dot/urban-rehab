# Bangun pagi, sakit belakang (Yamuna Ganesan), HyperFrames

**Status:** FINAL delivered 12 Dec 2026 (UrbanRehab_BangunPagiSakitBelakang_FINAL.mp4), 59.6 s. Next: caption + covers if asked.

Drive folder 1kZHpKnhIjMLR9rzN5gWG1ENWjsm1weql: WA0049-WA0055, seven 464x832 60 fps WhatsApp clips (soft; the proxies are
upscaled to 1080x1920 30 fps with hqdn3d + unsharp). Bedroom, Malay. Whisper large-v3 word timings: `words.json`.

## Voice check (male voice?)
- Pitch alone misled here: her voice drops to 95-110 Hz (creaky / lying down) in WA0049, WA0050, WA0052 and WA0054.
- Resemblyzer speaker embeddings (cosine to her WA0051 + WA0053 voice vs. the cameraman) settle it:
  - Every phrase of WA0049-WA0054 is her (0.70-0.91 similarity).
  - The only male voice is WA0055 "Satu, dua, tiga… Okey" (the cameraman's count).
- WA0055 is used only as picture (the hook b-roll, audio muted).

## Story (edl_snapped.json, 55.96 s + 3.6 s end card = 59.56 s)
1. **Hook:** WA0055 b-roll (she wakes, gets up holding her back) with WA0054's line under it (J-cut):
   "Pernah tak bangun pagi, taruh kaki kat bawah, terus macam rasa tertangkap."
2. WA0054 "Lepas tu jalan pergi gosok gigi pun rasa tertangkap dan sakit belakang."
3. WA0052 "Tapi selepas jalan dalam beberapa second atau beberapa minit atau selepas mandi, rasa lega, tak berapa sakit."
4. WA0050:
   - "Kenapa perkara ni berlaku ya?"
   - "(yang) ni adalah kerana joint stiffness, muscle tightness, mungkin ada inflammation dekat dalam spine atau ke otot."
   - "Sebenarnya, jangan salahkan tilam."
   - "So, apa kita boleh buat?"
5. **DEMO:** WA0049 "Cara bangun daripada katil adalah bengkokkan kaki, taruh kaki ke bawah, tolak tangan dan terus naik."
6. WA0051 "Anda bangun dengan rasa kesakitan setiap hari dan rasa sakit ni menjadi teruk setiap hari."
7. **CTA:** WA0053 "So orang JB, sampai bila nak bangun dengan kesakitan? Jangan tunggu. Kami dari Urban Sports and Rehab Centre
   sedia membantu anda dan mencari punca kesakitan belakang setiap pagi bangun."

Cut, and why:
- "Sebagai fisioterapi yang berpengalaman 17 tahun, saya selalu beritahu saya punya pasien" (used in the last video, and
  needed to get under 1 minute).
- "atau… Salam" after "tilam": unclear, possibly "bantal".
- WA0051 "jangan tunggu" (the CTA says it) and "Itu adalah alam/alarm untuk kita mengetahui…" (the word is unclear).
- Both "Pernah/Ada tak rasa macam ni?" questions (repeats; first word unclear).
- Clip endings "Sebenarnya, ok kat ni", "Masih!" (laughing) and "Okey?".

## Look: "Ramalan Cuaca Pagi" (TV weather forecast), new
- **Framing:** full screen. Preview v1 scaled the footage 0.88 on a cobalt weather map; the client asked for full screen
  on 11 Dec. The map now shows only behind the end card. Her face stays above y ~900; only hair tips reach y ~1130.
- **Lower band** (x 120-780, compact, inside the HyperFrames TikTok/IG/Shorts zone y <= 1248, x <= 780 below 840):
  - Hourly-forecast tiles (y 984-1064).
  - Weather bar, a TV lower third that flips in (y 1072-1168): animated icon, sun-yellow kicker, white title. Text and icon
    swaps crossfade stacked layers.
  - Caption ticker (y 1176-1248): white strip with a red LANGSUNG tag and a yellow pill on the active word. Captions are
    chunked by dynamic programming so each one stays on screen >= 0.6 s.
- **Beats:**
  - RAMALAN PAGI card top-left on the hook ("Bangun pagi ni… BELAKANG TERTANGKAP!", storm cloud with lightning) + "Pagi ini: ribut".
  - "Gosok gigi pun sakit".
  - Hourly forecast 06:30 sakit, 06:40 jalan, 06:50 mandi, 07:00 lega (sun).
  - Radar "Kenapa begini?".
  - 3 punca as weather systems: sendi kaku = frost, otot tegang = wind, radang = heat (thermometer).
  - "Bukan salah tilam" (bed + red X).
  - "Apa nak buat?".
  - 4 langkah tiles for the demo.
  - 7-day forecast bars rising to red under "Amaran cuaca: sakit makin teruk".
  - CTA bar: Orang JB, then Jangan tunggu, then the Urban logo.
  - End card "Ramalan esok: bangun pagi tanpa sakit" + WhatsApp.
- **Palette:** navy #0A1640, cobalt #1D4ED8, sky #38BDF8, sun #FFC83D, storm #FF4D5E, mint #34D399.
- **Font:** Rubik 500-900 (not used before).

## Audio
- `voice_prep.sh`: every proxy at -16 LUFS. The hook voice is `WA0054_vo.m4a` under the muted WA0055 picture.
- **Music:** "Bossa Antigua" by Kevin MacLeod (incompetech.com), CC BY 4.0. 0.13 under the voice, 0.55 on the end card.
  **Credit it in the caption.**
- **SFX:** premium Sonniss GDC picks (`sfx_sources.json`):
  - rooster at the open
  - distant / close thunder on "tertangkap"
  - ice crack (sendi kaku), wind gust (otot tegang), sizzle (radang)
  - harp + birdsong on "lega" and the end card
  - clock ticks on the demo steps
  - plus the house set: swipes, pops, scan, boing, alarm, kalimba.

## Build
- `python build.py <hf_project> --preview | --clean`
- `hyperframes render -q draft` (preview) / `delivery` (final)
- `encode.sh`

## QA (preview)
- `hyperframes check`: 0 errors (only container_overflow from the push-in and composition-size warnings).
- Safe zone sheet (`tiktok_safe.py`, 20 times): text, chips and the ticker stay inside the zone; the end card sits above 0.72 H.
- Face audit, first pass: 8 frames hit.
  - At 4.5 s, the hook card corner caught her head as she rose. Fix: the card now exits at 4.30 s.
  - At 37.1–37.6 s, her head swung into the top-left logo during the demo. Fix: the logo hides from 36.71 s until the next clip.
- Face audit, second pass: **0 frames** (596 checked, end card skipped).

## QA (preview v2, full screen)
- At full scale her hair reaches y ~1100 in the CTA. The CTA bar is a slim 70 px variant at y 1102, which fixed 8 hair hits at 44.3–46.0 s.
- `hyperframes check`: 0 errors, all text >= 28 px, nothing outside the TikTok/IG/Shorts zone. The end-card line_unread warning only
  shows with the default 9 samples; with `--at 56.6,57.2,58.5` it is gone (the lines show from 56.5 s).
- Face audit: **0 frames** (596 checked).

## v3: male voice at ~30 s (client, 11 Dec)
- The client heard a male voice at ~30 s. That is the bed demo (WA0049, film 30.51-37.61).
- Resemblyzer still scores those chunks as her (0.79-0.84), and her mouth moves on screen. So the client's ear decides, and
  the clip is muted (`"mute": true` in `edl_snapped.json`).
- What stays: the picture, the 4 step tiles and the captions, which now read as on-screen instructions. The clock ticks stay,
  and the music lifts to 0.7 for that stretch (about -24 dB mean, against -16 for speech).
- "So, apa kita boleh buat?" (WA0050, 29.4-30.4 s) is kept. Ask the client if the voice they meant was there instead.

## v4: demo voice restored (client: "30-37 second tu kenapa takda suara? Bagi balik suara dia")
- The demo voice is hers, so WA0049 is unmuted again.
- Likely source of the "male voice" at ~30 s: the house `boing` SFX on "tilam" (28.2-30.0 s). It is a steady voiced hum at
  116-121 Hz for 1.8 s, right in the male speaking range. Replaced with `pop`.
- The long `whoosh_b` at the demo start (3.4 s, voiced rumble at ~70 Hz) was also dropped. The `swipe` stays.
- **Lesson:** check SFX with pyin before using them. A long voiced tone at 80-180 Hz can read as a man's voice under speech.

## FINAL (12 Dec 2026)
- `build.py` without `--preview`, then `render -q delivery`, then `encode.sh` at 1080x1920, CRF 16: -14.2 LUFS, peak -2.5 dBFS, 59.58 s, 30 fps.
- `hyperframes check`: 0 errors.
- Face audit: **0 frames** (596 checked).
- Safe-zone sheet: clean.
