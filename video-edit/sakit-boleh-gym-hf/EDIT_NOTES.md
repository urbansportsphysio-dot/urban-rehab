# "Saya ada sakit, boleh tak saya pergi gym?" (Ms Yamuna): edit notes

**Status:** PREVIEW sent (540x960, watermark). Waiting for "Render final".

**Source:** Drive folder `1ImYlf9zD4ppmtC8THbaKDmqlawvhkYF1`, clips WA0016-WA0019 and WA0048.
- WA0016/18/19 are landscape files with a -90 rotation tag; ffmpeg auto-rotates them.
- The full transcript is in the `build.py` docstring. Word timestamps are in `words.json`.

## Cut (59.4 s)
| Piece | Clip | Source | Line |
|---|---|---|---|
| P1 | WA0048 | 0.66-4.34 | Ramai orang tanya saya, saya ada sakit, boleh tak saya pergi gym untuk buat senaman? (hook) |
| P2 | WA0048 | 4.98-6.86 | The answer is yes and no. |
| P3 | WA0048 | 9.08-13.26 | Tapi penting pergi gym sebab movement is the best medicine for the body. |
| P4 | WA0048 | 13.62-19.34 | Tapi kita kena tahu macam mana modify exercises itu supaya tak rasa beban dekat tempat yang sakit. |
| P5a/b | WA0048 | 20.32-26.36, 26.70-33.52 | Katakan saya ada sakit dekat lutut ... then you have to stop. |
| P7a/b/c | WA0048 | 34.10-39.00, 39.30-41.82, 42.18-45.44 | Katakan saya angkat berat untuk shoulder ... then we have to stop. |
| P8 | WA0048 | 57.46-60.56 | So maknanya kita kena pergi tengok orang profesional. |
| E1a/b | WA0017 | 4.30-6.14, 6.44-9.56 | Kalau anda berada di Johor Bahru, datang ke Urban Sports & Rehab Centre. Kami sedia membantu anda. |
| E2 | WA0019 | 0.18-4.86 | Kita periksa dulu dan akan bantu anda untuk return to sport atau ke gym. |
| E3 | WA0018 | 0.40-4.50 | So remember, not just train hard, but train smart. |
| END | | 3.6 s | the smart card holds 0.5 s, then the end card |

**Left out:**
- "Kenapa ada yes dan no?" and "Macam mana,".
- The treadmill example, to keep the video under 1 minute and because its logic trails off.
- The "siapa... eh, tak apa" flub.
- WA0016 (repeats the professional point) and WA0017's "So remember, always seek professional advice", which
  repeats P8.
- Every "Thank you".

Every piece was transcribed on its own: all words whole.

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
- Face audit (selfie_multiclass, full vs clean render): 0/559 frames with graphics on a head.
- TikTok safe sheet: clean.
- Loudness: -13.8 LUFS, peak -1.9 dBFS.
- Bug fixed: a GSAP `filter` tween from "none" starts at brightness(0), which flashed black at the cuts. Every filter tween
  is now a fromTo with explicit values.
