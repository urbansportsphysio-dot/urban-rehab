# "Sakit pinggang: rehat baring je, atau kena bergerak?" (Amirul): edit notes

**Status:** FINAL rendered: `UrbanRehab_RehatAtauGerak_FINAL.mp4`, 1080x1920, 30 fps, 33.3 s, x264 CRF 16, -13.9 LUFS, peak -1.9 dBFS,
no watermark (the scratchpad holds the render; it is not in git).

**Source:** Drive folder `1LQhcHYTSRZzC75wt5LJmQ_Fgj9c9W3c9`, clips WA0022-WA0025 (720x1280, 30 fps).
Full transcript and the unsure words are in the `build.py` docstring. Word timestamps are in `words.json`.

## Cut (33.3 s)
| Piece | Clip | Source | Line |
|---|---|---|---|
| A | WA0022 | 0.36-5.34 | Kalau kita ada sakit pinggang, apa yang kita kena buat? ... benda lain? (hook) |
| B | WA0023 | 3.14-9.58 | Kalau rasa sakit pinggang tu sikit-sikit je ... tak bagus juga untuk kita punya pinggang. |
| C1 | WA0024 | 1.66-6.30 | And then bila dah rasa selesa sikit ... ataupun berjalan ke, |
| C2 | WA0024 | 6.56-9.80 | bagi kita punya pinggang ni ada movement, supaya ... tak jadi stiff. |
| D1 | WA0025 | 1.86-8.66 | So kalau anda ada sebarang sakit pinggang ... dapatkan rawatan. |
| D2 | WA0025 | 9.22-12.80 | Boleh follow juga kita punya account. Kita berada dekat Taman Mount Austin, Johor Bahru. |
| END | | 3.6 s | end card |

Cut out: the "Ok," lead-in, the silent heads, the walk-to-phone tails, a 0.44 s pause after "berjalan ke" and a 0.6 s pause
before "Boleh follow". Every piece was transcribed on its own (`cutcheck_ms.py`): all words whole.

**Unsure words (flag to the client):**
- "kat kita **punya** tempat" (Whisper: "beri" / "pergi")
- one word after "Kita berada dekat" (Whisper: "tahir" / "tahi"); the caption leaves it out
- possibly "kawan-kawan" after "account" (not captioned)

## Look: "Papan Tanda Jalan" (Malaysian road signs)
- Fonts: Fira Sans Condensed + Atkinson Hyperlegible. Neither font was used before.
- Music: Carefree (Kevin MacLeod, CC BY 4.0) at 0.09 under the voice, 1.0 on the end card.
- Transitions: drive out left, then drive in from the right over the asphalt, with a car pass-by whoosh.
- SFX are listed in `sfx_sources.json`.

## Checks (preview and final)
- HyperFrames check: passed, 0 warnings.
- Face audit (selfie_multiclass, full vs clean render): 0/297 frames with graphics on a head, on both the preview and the final.
- TikTok safe sheet: clean. Cards and captions sit at x 128-772, y 790-1210. The head is at y 180-741.
- Loudness: -13.9 LUFS, peak -1.9 dBFS. WA0023 was 1.4 dB hotter than the other clips and has been levelled.
