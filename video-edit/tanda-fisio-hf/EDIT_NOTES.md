# 3 tanda perlu jumpa fisio (Yamuna Ganesan, sakit belakang), HyperFrames

**Status:** FINAL + caption/covers delivered (11 Dec 2026; CAPTIONS.md, thumbnail.py): UrbanRehab_3TandaJumpaFisio_FINAL.mp4, 1080x1920 30fps CRF 16, 58.8 s, -14.2 LUFS. PREVIEW v2: male voice removed. QA: face audit 588 frames, **0 frames** (end card skipped); tiktok_safe sheet OK; hyperframes check 0 errors; preview -14.2 LUFS.

Drive folder 1KAU0gE_2Q8t-HI6ColwsxWZK3R0wHMOe: WA0037, 40, 41, 42, 43, 44. Talking head in a hotel garden, Malay.
- Whisper large-v3 missed 1-30 s of WA0044 (a dropped 30 s window), so that stretch was transcribed again on its own.
- Merged word timings: `words.json`.

## v2 (client: "kurang dari 1 minit" + "ada suara lelaki, buang part tu")
- **Male voice = all of WA0041** ("Duduk lama sakit, pakai kasut pun sakit, jalan pun sakit. Macam mana ni sakitnya?").
  Median pitch per word (librosa pyin) is 70-120 Hz there; her voice is 200-380 Hz everywhere else. Removed.
  The off-camera "Satu, dua, tiga" (WA0044 0-1 s, ~95 Hz) and the WA0043 tail (~70 Hz) are male too; both were already outside the edit.
- To get under 60 s:
  - WA0043 starts at "berbulan-bulan" (the repeated "Adakah sakit belakang anda" is gone) and ends at "boleh tahan lagi".
  - "Sebenarnya tak payah tunggu" is dropped (the CTA says "jangan tunggu").
  - TANDA 2 keeps only "tak boleh tidur / bangun pagi je sakit".
  - End card is 3.2 s.
- Total **58.8 s** (55.6 s body + 3.2 s end card).

## Story (edl_snapped.json)
1. **Hook:** WA0037 "Pernah tak sakit belakang ni berulang-ulang? Hari ni sakit, esok sakit."
2. **Abaikan:** WA0043 1.88-6.54 "berbulan-bulan, tapi anda rasa tak apalah, saya boleh tahan lagi".
3. **Kredibiliti:** WA0040 "pengalaman 17 tahun ... pesakit datang bila sakit dah teruk".
4. **Soalan:** WA0044 "Macam mana nak tahu bila nak jumpa fisio?"
5. **Tanda:**
   - TANDA 1: sakit datang balik lepas 3 hari / makin kerap.
   - TANDA 2 (18.64-23.22): tak boleh tidur, bangun pagi je sakit.
   - TANDA 3: aktiviti harian terbatas, "dulu boleh buat, tapi sekarang dah tak boleh buat".
6. **Kesimpulan:** WA0044 "Kalau ada tiga tanda ini, inilah masa ... fisioterapi".
7. **CTA:** WA0042 "Jangan tunggu. Datang sekarang. Kami di Urban Sports and Rehab Centre akan bersedia untuk membantu anda."

Caption fixes (FIX in build.py, keyed by film time):
- Drop "Sudah" at the cut, "Jadi" (really "So") and the invented "Kita".
- "takpelah" -> "tak apalah", "tiga" -> "3", "bantuan" -> "membantu anda".

## Look: "dashboard warning lights" (new)
The body is treated as a car.
- **Footage:** scaled 0.8 into a rounded "infotainment screen" (864x1536 at 108,136) on a carbon dashboard. Her long hair puts the head
  mask at y 330-1240 in full frame, so this scaling is what frees a top band and a bottom band inside the HyperFrames TikTok
  zone (y 290-1248, x <= 780 below 840).
- **Instrument cluster** (y 1140-1246, x 112-780):
  - SAKIT gauge with a needle that follows the story.
  - Trip-computer screen with the captions (active word as an amber/red/teal block).
  - Three tell-tale lights that switch on at TANDA 1/2/3. All three flash red on "tiga tanda" and turn teal on "membantu anda".
- **Opening:** an ignition self-test (all lights flash, needle sweeps).
- **Top band** (y 304-, per-segment head tops in heads.json): chips for each beat:
  - SAKIT BELAKANG BERULANG-ULANG?
  - HARI INI / ESOK
  - 1→3→6 BULAN SAKIT? + ABAIKAN button
  - YAMUNA GANESAN 17 TAHUN FISIOTERAPIS
  - BILA PERLU JUMPA FISIO?
  - TANDA n/3 cards with sub-chips
  - 3/3 LAMPU AMARAN MENYALA = MASA JUMPA FISIO
  - JANGAN TUNGGU / DATANG SEKARANG
  - Urban card
- **End card:** "Lampu amaran menyala? Jumpa fisio." + WhatsApp.
- **Fonts:** Saira Extra Condensed / Saira Condensed / Saira (new).
- **Palette:** carbon #0B0D10, amber #FFB020, red #FF3B30, teal #22E3C4.

## Audio
- `voice_prep.sh`: every proxy at -16 LUFS.
- **Music:** "Local Forecast - Elevator" by Kevin MacLeod (incompetech.com), CC BY 4.0. 0.15 under the voice, 0.6 on the end card.
  **Credit it in the caption.**
- **SFX:** ignition click/holo, pops on chips, tick for the month flip, click on ABAIKAN,
  alert on "teruk", warn on each tell-tale, alarm on "tiga tanda", granted on "membantu anda".

## Build
python build.py <hf_project> --preview | --clean; hyperframes render -q draft (preview) / delivery (final); encode.sh.
