# 3 tanda perlu jumpa fisio (Yamuna Ganesan, sakit belakang), HyperFrames

**Status:** PREVIEW sent (11 Dec 2026). QA: face audit 812 frames, **0 frames** (end card skipped); tiktok_safe sheet OK; hyperframes check 0 errors; preview -14.2 LUFS.

Drive folder 1KAU0gE_2Q8t-HI6ColwsxWZK3R0wHMOe: WA0037, 40, 41, 42, 43, 44. Talking head in a hotel garden, Malay.
- Whisper large-v3 missed 1-30 s of WA0044 (a dropped 30 s window), so that stretch was transcribed again on its own.
- Merged word timings: `words.json`.

## Story (edl.json -> snap_edl.py -> hand fixes -> edl_snapped.json, 77.6 s + 3.6 s end card)
1. **Hook:**
   - WA0037 "Pernah tak sakit belakang ni berulang-ulang? Hari ni sakit, esok sakit." The repeated "rasa macam berulang-ulang" is cut.
   - WA0041 "Duduk lama sakit, pakai kasut pun sakit, jalan pun sakit. Ish macam mana ni sakit ni?"
2. **Abaikan:** WA0043 "berbulan-bulan ... tak apalah boleh tahan ... esoklah jumpa doktor / fisio". Its second half repeats WA0041, so it is cut.
3. **Kredibiliti:**
   - WA0040 "pengalaman 17 tahun ... pesakit datang bila sakit dah teruk".
   - WA0040 "Sebenarnya tak payah tunggu pun sakit tu jadi teruk".
   - The flub "jatankah? macam mana saya cakap?" and the repeated CTA are cut.
4. **Soalan:** WA0044 "Macam mana nak tahu bila nak jumpa fisio?"
5. **Tanda:**
   - TANDA 1: sakit datang balik lepas 3 hari / makin kerap. The English "compared to what it was last time" is cut.
   - TANDA 2: tak boleh tidur, bangun pagi, drive, duduk 5 minit. "Itu nombor dua" is cut.
   - TANDA 3: aktiviti harian terbatas, "dulu boleh buat, tapi sekarang dah tak boleh buat".
6. **Kesimpulan:** WA0044 "Kalau ada tiga tanda ini, inilah masa ... fisioterapi". WA0042's "Inilah masa terbaik" repeats it, so that part is dropped.
7. **CTA:** WA0042 "Jangan tunggu. Datang sekarang. Kami di Urban Sports and Rehab Centre akan bersedia untuk membantu anda." The "So" and "Thank you" are cut.

Hand fixes to the cut points:
- WA0037 out at 2.94 (end of "-ulang" tail).
- WA0041 kept to 7.78.
- WA0040 30.72-33.84.
- WA0044 TANDA 2 ends at 27.78; TANDA 3 starts 28.75 (the gap before "Nombor").
- WA0042 ends at 17.30.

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
  - DUDUK LAMA / PAKAI KASUT / JALAN
  - 1→3→6 BULAN SAKIT? + ABAIKAN button + "ESOK LAH" snoozes
  - YAMUNA GANESAN 17 TAHUN FISIOTERAPIS
  - JANGAN TUNGGU SAMPAI ZON MERAH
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
- **SFX:** ignition click/holo, pops on chips, tick for the month flip, click on ABAIKAN, notification on each "esok lah",
  alert on "teruk", warn on each tell-tale, alarm on "tiga tanda", granted on "membantu anda".

## Build
python build.py <hf_project> --preview | --clean; hyperframes render -q draft (preview) / delivery (final); encode.sh.
