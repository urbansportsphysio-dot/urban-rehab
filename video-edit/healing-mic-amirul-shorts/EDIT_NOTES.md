# Healing Mic: 10 TikTok shorts from "Di Sebalik Seorang Sports Therapist"

Source: the full episode in `video-edit/healing-mic-amirul-full` (Amirul Akmal with Puga). The joined IMG_9814 + IMG_9815
timeline, its word transcript (`words.json`), its EDL and its head masks (`heads3.json`) are reused. The stroke uncle story
is already its own short (`video-edit/healing-mic-amirul-hf`), so it is not cut again.

## The 10 shorts

| id | Topic | Hook (played first) | Music (Kevin MacLeod) | Length |
|---|---|---|---|---|
| 01_bola | Why he became a sports therapist | "Maybe nak jadi atlet tu tak boleh... so at least kita boleh tolong atlet." | Inspired | 51.3 s |
| 02_lifestyle | Many have started exercising, but... | "kita still kena ada knowledge untuk recovery" | Fresh Air | 41.6 s |
| 03_coach | Coach vs sports therapist | "Bila player dia ada injury, berapa lama dia nak kena rehat..." | Fearless First | 56.8 s |
| 04_cedera | A sports therapist can get injured too | "Kita sports therapist pun, kita still boleh kena injury juga." | Carefree | 51.7 s |
| 05_student | Advice for students | "Kena betul-betul master daripada segi anatomi..." | Exhilarate | 65.1 s |
| 06_mesin | Don't depend fully on machines | "kita tak boleh bergantung penuh pada mesin" | Dreamer | 45.2 s |
| 07_massage | What sport massage is for | "Sport massage ni bukan untuk kurangkan muscle tightness je..." | Easy Lemon | 55.9 s |
| 08_acl | His first ACL patient, back to badminton | "Dia kata tolong sangat, saya nak main badminton balik." | Lasting Hope | 52.1 s |
| 09_giveup | Ever wanted to give up? | "dalam diam dia doakan kita balik" | Heartwarming | 52.5 s |
| 10_rapid | Rapid fire | (none, opens on the "RAPID FIRE" plate) | Daily Beetle | 24.1 s |

The hook is taken out of its place in the story, so nothing is heard twice. Each piece runs from the start of a word
to the end of a word and is then cut against the full episode's EDL, so fillers, stutters and long pauses stay out and no
sentence is cut off.

## Cut edges (why no word is clipped)
Whisper's word times are often 0.1–0.2 s off in fast speech, so a cut placed on them can clip a word ("sports
scien-") or catch the start of the next one. Every piece edge is therefore moved onto the real gap in the voice
track (10 ms level envelope of `voice48k.wav`):
- An edge that is already silent (< -42 dBFS) stays.
- Otherwise the end moves to the first silence in the next 0.15 s (the start: the last silence in the 0.15 s before).
  Failing that, it moves to the deepest gap (< -35 dB) nearby.
- No source time is ever played twice, so two pieces that touch can't repeat a syllable ("game. game.").
- Hand-fixed spots from the waveform, in `A_FIX` / `B_FIX` / `SEG_FIX` / `SRC_FIX` in `shorts.py`:
  - rapid-fire start after "kan";
  - the last "Football" answer, which the full episode's EDL also clips (1623.83–1624.47);
  - "walaupun kita" in 01;
  - 04's hook end: "injury" there was a phantom word, and he stops at "...tak boleh kena" as Puga starts talking.
- Every preview is re-transcribed (`verify_short.py`), and the words around each cut are
  checked by eye.

Graphics never reach a head:
- Head bottoms come from `heads3.json`. Only one-sample jumps of 150+ px are dropped (a hand read as skin); real
  head-down moments are kept.
- During the 8-frame zoom-blur flash the 1.12 zoom is included.
- The first story graphic waits 0.32 s after the hook cut, so it doesn't land on the hook plate as that fades out.
- `comp` refuses to run if the plan no longer matches the `plan.json` the PNG overlay was built from.

## How it is built (`shorts.py`, cuts and graphics in `specs.py`)

```
python shorts.py plan <id|all>                     # cut list, caption chunks, beat layout, overflow warnings
python shorts.py build <id> <hf_dir>               # HyperFrames project: graphics only, transparent background
cd <hf_dir> && npx --yes hyperframes@0.10.11 render --format png-sequence -o ../png
python shorts.py comp <id> <hf_dir> <png_dir> <out.mp4> [--final] [--audit]
```

- HyperFrames renders only the graphics layer, as RGBA PNGs. That is about 10x faster than rendering with the footage
  inside the page. Python then reads the mezzanine for each piece, adds the punch-in (1.08), a slow drift, a zoom-blur
  flash on story cuts and the fade to the end card, and composites the PNGs on top. The preview and the final reuse
  the same PNGs, so "Render final" is only `comp --final`.
- Layout (house TikTok safe zone): logo badge at (0.11 W, 0.125 H), and it fades out whenever a head comes within 50 px.
  All text is centred on x = 518 and stays inside 124–912 px. The topic plate and graphics sit in the band under the
  heads (from y 870). Captions sit under them (y 1176–1362), with a thin progress bar at y 1372. Nothing goes below
  0.72 H.
- Captions: the speaker's own words, word-by-word highlight, max 24 characters per line, keywords coloured. Fixes on
  top of the full episode's ones:
  - "sports therapist" (Whisper wrote sport therapy / support terapi ...), "sports science", "hands-on", "terseliuh",
    "tempoh bekerja".
  - The rapid-fire turns, which Whisper ran together, are split ("Malam. / Okay, jogging ke pergi gym?").
- Sizes: captions 52 px and chips 42 px, as in the approved stroke short. The plate and card labels went from 28 to
  34 px, and card rows from 32 to 36 px (32 px in the 2-column cards), for clearer graphics.
- Audio:
  - Voice pieces with 12 ms fades, at -16 LUFS.
  - SFX at mix level: whoosh into the story, swipe on story cuts, pop / tap / confirm / success on graphics, ping on
    the end card.
  - Music bed 13 LU under the voice, ducked a further 6 dB under speech, lifted on the end card, then faded.
  - loudnorm to -14 LUFS, true peak -1.5 dB.
- End card (3.8 s): Healing Mic logo, "Podcast oleh Urban Sports & Rehab Centre", WhatsApp 017-800 8083,
  Taman Mount Austin, "Full episod: link di bio".

## QA per short
- `--audit`: every 3rd frame, overlay alpha > 40 against the MediaPipe hair + face mask of the clean frame.
  Result: 0 frames with graphics on a head (see the table in the Preview section).
- `python video-edit/tiktok_safe.py out.mp4 sheet.png ...`: nothing readable in the red zones.

## Unsure words (asked the client)
- 04_cedera: "mereka kadang-kadang tahu saya sebagai sports therapist" (first pass heard "korang kadang tahu").
- 04_cedera: "Ada." (Whisper heard "Adik ada", which is a short blip before "Ada").
- 04_cedera hook: "Bukan kita treat orang tapi kita tak boleh kena." (two passes hear no "injury" after "kena").
- 07_massage: "memang kita suggest untuk buat self massage". Whisper heard "sangat saja" and could not settle it on
  a second pass. "suggest" is how he says it elsewhere. It could also be "sport massage".

## Music credit (put in the TikTok caption)
"<track>" Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0

## Preview (540x960, PREVIEW watermark): 20 Dec 2026
Files: `$S/out/HM_Short_<id>_PREVIEW.mp4` (scratchpad, not in git).

| id | Length | Face audit (every 3rd frame) |
|---|---|---|
| 01_bola | 51.9 s | 0 / 481 |
| 02_lifestyle | 42.0 s | 0 / 382 |
| 03_coach | 56.5 s | 0 / 527 |
| 04_cedera | 51.9 s | 0 / 480 |
| 05_student | 65.1 s | 1 / 612: 5 px on Puga's fingers, which the model read as face skin at 12.0 s. Her face is ~200 px above the caption. |
| 06_mesin | 45.2 s | 0 / 414 |
| 07_massage | 56.4 s | 0 / 526 |
| 08_acl | 52.0 s | 0 / 482 |
| 09_giveup | 53.2 s | 0 / 494 |
| 10_rapid | 23.4 s | 0 / 196 |

- tiktok_safe sheets: nothing readable in the red zones.
- Every preview was re-transcribed, and the words around each cut were checked. No clipped or repeated words remain.

Found in the full episode while doing this: its EDL keeps only 1623.83–1624.47 of the last rapid-fire answer
"Football" (spoken 1624.38–1624.75), so in the full YouTube video that answer is clipped to a blip. Offered the
client a fix.

"Render final" = `python shorts.py comp <id> $S/shorts/<id>/hf $S/shorts/<id>/png <out> --final --audit` (same PNGs).

---

# Format 2 "Studio Pop" (`shorts_v2.py`): the client asked for a re-edit of all 10 in a new style
Same cuts, hooks and audio pieces as format 1 (`V1.plan`, so the verified transcripts and cut edges carry over).
Only the graphics, transitions, grade and SFX are new, and every short uses this one format.

| Element | Format 2 |
|---|---|
| Top tag | Black pill, mic icon + "HEALING MIC · <topic>", under the heads, shown through the hook |
| Hook | 1–2 tilted sticker cards (white, then yellow) stacked under the tag, `impact` + `click_b` |
| Captions | 2–3 word groups (DP chunker, never past , . ? !), uppercase Inter Display Black, 12 px ink stroke; the spoken word turns yellow and pops up to 1.12 (less for long words, so it never touches its neighbour) |
| Chips / name | Tilted yellow/white stickers; name is a black lower-third with a growing yellow underline |
| Cards | White cards with a title bar and coloured row dots; rows 44 px (height 92+64n), compact 37 px (78+52n) when space is tight, 2-column grid only from 5 rows |
| Stat / bar / VS | White cards: big number with yellow highlight, green gradient bar, VS boxes where the winner turns green with a tick |
| Cuts | Whip pan: hook→story and story cuts slide in 0.30 W with motion blur (5 frames in, 3 out) |
| Camera | Slow push per piece + a 3.5 % bump on emphasis words (at least 1.4 s apart) |
| Grade | Contrast 1.06, saturation 1.10, slight warmth, vignette |
| End card | Footage blurs out; white card with logo, "PODCAST OLEH", WhatsApp pill, address, "Full episod: link di bio", "Follow untuk part seterusnya" |
| Progress | 6 px yellow bar under the caption zone + index badge |
| SFX (premium bank) | click, impact, click_b, gwhoosh, whoosh_c, swish, tick, scan, shimmer, twinkle; cut to 1.6 s with fades |
| Mix | Voice -16 LUFS; music 13 LU under, ducked another 6 dB under speech, lifted on the end card; loudnorm -14 / TP -1.5 |

Layout: every graphic sits at `max(row, head bottom + 34..36)` from the per-frame head boxes (zoom/bump included), and
captions stack under any visible card, then shrink (to 44 px min) so nothing passes y 1362 (0.71 H).

Captions: the words have a 0.15 em margin each side, because the 12 px stroke and the 1.12 scale otherwise
swallow the space ("MAYBENAK"). Each group is hidden 0.04 s before the next one pops in (the pop starts at
a-0.04), otherwise one frame shows both groups on top of each other ("PUKITA KENALE.").
The hook tag font is fitted (30 px down to 22 px) so long topics stay inside the safe width.
Band graphics never stack: when the next one is due, the current one takes a quick 0.1 s fade that ends 0.02 s before
the next one comes in (rapid-fire VS pairs included). A card comes in 0.6 s before its first row (whoosh moved with it),
so it is never on screen empty.

Face audit and whip pans: the first whip frame is a heavy motion blur, and MediaPipe sometimes labels blurred arms/chest
as face there (05 at 12.3 s, 07 at 5.0 s). `$S/scripts/audit_view2.py <id> out.png <frames>` rebuilds the exact frame;
checked against the real head mask (segmented before the whip, then shifted by the whip dx), both have 0 px overlap.

Batch: `$S/shorts2/render2.sh <ids>` (build + HyperFrames PNGs, one at a time) and two `$S/shorts2/comp2.sh <ids>`
lanes (comp + face audit) → `$S/out/HM2_Short_<id>_PREVIEW.mp4`.
"Render final" = `python shorts_v2.py comp <id> $S/shorts2/<id>/hf $S/shorts2/<id>/png <out> --final --audit`.

## Format 2 preview (540x960, PREVIEW watermark): 20 Dec 2026
Files: `$S/out/HM2_Short_<id>_PREVIEW.mp4` (scratchpad, not in git). Audio pieces are the same as format 1, so the
transcript checks carry over. Loudness about -14 LUFS, true peak -1.5 dBFS.

| id | Length | Face audit (every 3rd frame) |
|---|---|---|
| 01_bola | 51.9 s | 0 / 476 |
| 02_lifestyle | 42.0 s | 0 / 378 |
| 03_coach | 56.5 s | 0 / 517 |
| 04_cedera | 51.9 s | 0 / 474 |
| 05_student | 65.1 s | 2 / 601, both false positives: 12.0 s is 4 px on Puga's fingers (same as format 1); 12.3 s is the first whip frame, 0 px against the real head mask |
| 06_mesin | 45.2 s | 0 / 408 |
| 07_massage | 56.4 s | 1 / 519: first whip frame at 5.0 s, 0 px against the real head mask |
| 08_acl | 52.0 s | 0 / 467 |
| 09_giveup | 53.2 s | 2 / 484: first whip frames at 6.6 s and 12.5 s, both 0 px against the real head mask |
| 10_rapid | 23.4 s | 0 / 194 |

Whip-frame check: `$S/scripts/whip_check.py <id> <frames>` segments the unblurred frame and shifts the mask by the whip dx.
tiktok_safe sheets for all 10: nothing readable in the red zones.

## Format 2 FINAL (1080x1920, 30 fps, x264 CRF 16): 20 Dec 2026
Client said "Render final". `$S/out/HealingMic_Short_<id>_FINAL.mp4` (scratchpad), comp `--final --audit` from the
preview PNGs (`$S/shorts2/final2.sh`). Loudness -13.8 to -14.9 LUFS, true peak -1.5 dBFS (07: -1.4).
Face audits are identical to the preview table above (0 everywhere except the explained false positives in 05, 07, 09).
tiktok_safe sheets checked on the finals: nothing readable in the red zones.

## Format 2 covers (`covers_v2.py`)

20 covers (`HealingMic_Short_<id>_cover_34.jpg` 1080x1440, `_cover_916.jpg` 1080x1920), same look as the videos.

- **Frames:** picked from the 4K originals within ±1 s of each candidate. Selection used the smallest lip gap (landmarks 13/14), eyes open and face sharpness. 08 moved to 1164.217 s, a solo shot (the earlier frame was looking up mid-word).
- **3:4 crop:** puts the highest guest head near y 110. Heads = selfie-mask blobs touching a landmarker face, or large blobs (>1.2% of the frame) so a turned-away guest still counts. The photo is pre-cropped to the canvas (no second offset in the HTML).
- **Badge:** top-left, or top-right if heads are there. Dropped on 07/10 3:4, where both corners hold heads.
- **Audit:** overlay alpha vs head mask, head mask + 30 px and the raw mask is **0 px on all 20 covers**.
