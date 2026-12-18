# "Saya ada sakit, boleh tak saya pergi gym?" (Ms Yamuna): edit notes

**Status:** PREVIEW v2 sent (540x960, watermark): sentence endings fixed. Waiting for "Render final".

**Source:** Drive folder `1ImYlf9zD4ppmtC8THbaKDmqlawvhkYF1`, clips WA0016-WA0019 and WA0048.
- WA0016/18/19 are landscape files with a -90 rotation tag; ffmpeg auto-rotates them.
- The full transcript is in the `build.py` docstring. Word timestamps are in `words.json`.

## Cut (59.8 s), v2: every sentence finishes before the cut
Client feedback on preview 1: "Setiap hujung transition tu, ayat mesti tak full. Bagi aku habis cakap dulu baru masuk
next part." Each piece end was re-measured on a 40 ms RMS envelope and now sits 0.15-0.25 s after her last word has died
away (below -55 dB). Where the next word starts at once (P4 "sakit" -> "Macam", E1b "Centre" -> "Kami"), the cut sits in
the 40-80 ms gap between the words. P8 was clipping "profesional" (end 60.56; the word runs to ~60.80) and now ends at
60.88. The whip zoom out is shorter (0.12 s) and starts only in the silent tail. E2 and E3 get a short silent pre-roll,
and the swoosh lands in that gap.

| Piece | Clip | Source | Line |
|---|---|---|---|
| P1 | WA0048 | 0.66-4.52 | Ramai orang tanya saya, saya ada sakit, boleh tak saya pergi gym untuk buat senaman? (hook) |
| P2 | WA0048 | 4.98-7.02 | The answer is yes and no. |
| P3 | WA0048 | 9.08-13.42 | Tapi penting pergi gym sebab movement is the best medicine for the body. |
| P4 | WA0048 | 13.62-19.32 | Tapi kita kena tahu macam mana modify exercises itu supaya tak rasa beban dekat tempat yang sakit. |
| P5a/b | WA0048 | 20.32-26.46, 26.70-33.68 | Katakan saya ada sakit dekat lutut ... then you have to stop. |
| P7a/b/c | WA0048 | 34.10-39.16, 39.30-42.02, 42.18-45.62 | Katakan saya angkat berat untuk shoulder ... then we have to stop. |
| P8 | WA0048 | 57.46-60.88 | So maknanya kita kena pergi tengok orang profesional. |
| E1a/b | WA0017 | 4.30-6.24, 6.44-8.00 | Kalau anda berada di Johor Bahru, datang ke Urban Sports & Rehab Centre. |
| E2 | WA0019 | 0.04-5.06 | Kita periksa dulu dan akan bantu anda untuk return to sport atau ke gym. |
| E3 | WA0018 | 0.30-4.64 | So remember, not just train hard, but train smart. |
| END | | 3.2 s | the smart card holds 0.5 s, then the end card |

**Left out:**
- "Kenapa ada yes dan no?" and "Macam mana,".
- v2: "Kami sedia membantu anda." E2 says the same ("akan bantu anda"), and dropping it pays for the longer tails
  while keeping the video under 60 s. The "SEDIA MEMBANTU!" line left the Urban card with it.
- The treadmill example, to keep the video under 1 minute and because its logic trails off.
- The "siapa... eh, tak apa" flub.
- WA0016 (repeats the professional point) and WA0017's "So remember, always seek professional advice", which
  repeats P8.
- Every "Thank you".

Every piece was transcribed on its own (v2 cuts too): all words whole, and every piece ends on a full sentence or clause.

**Unsure words (flag to the client):**
- "sandar dekat gym ball" (Whisper: "sadar")
- "The answer": Whisper sometimes hears a short "Okay," just before it

## Look: "Papan WOD Gym" (gym whiteboard, marker writing, magnets)
- Fonts: Permanent Marker + Andika. Neither font was used before.
- Music: Take a Chance (Kevin MacLeod, CC BY 4.0). It is 37 s long, so it is looped with a 3 s crossfade. It plays at 0.022
  under the voice (about -41 LUFS) and at 0.3 on the end card.
- Transitions: a whip zoom at every clip change. Jump cuts inside WA0048 alternate a 1.00 / 1.06 punch-in around the top
  of her head.
- Layout: she sits low in the frame (head + hair at y 840-1580), so all cards and captions sit in the top band.
  - Cards: y 300-570.
  - Captions: y 590-712.
  - Width: x 158-878.

## Checks (preview)
- HyperFrames check: passed, 0 warnings.
- Face audit (selfie_multiclass, full vs clean render): 0/598 frames with graphics on a head (v2).
- TikTok safe sheet: clean.
- Loudness: -13.8 LUFS, peak -2.5 dBFS (v2 preview, 59.8 s).
- Bug fixed: a GSAP `filter` tween from "none" starts at brightness(0), which flashed black at the cuts. Every filter tween
  is now a fromTo with explicit values.
