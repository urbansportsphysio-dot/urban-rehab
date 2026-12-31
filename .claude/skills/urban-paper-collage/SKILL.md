---
name: urban-paper-collage
description: Urban Sports & Rehab Centre house video format — the "paper collage / typewriter" edit (first used on physio-otot-tegang-v3). Was the house format until 2026-12-29; tips videos now use urban-minimal-type. Use this only when the owner asks for the paper collage look. Covers the whole job from Google Drive footage to preview and render, with a reusable kit (fonts, sounds, plates, captions, end card).
---

# Urban Rehab house format: paper collage + typewriter

The owner chose this format on 2026-12-02 ("save format macam video ni untuk video selepas ni").
Reference build: `physio-otot-tegang-v3/` (finished example of every part below) and `example/` here.
Read `/hyperframes` first for the render contract; this skill only says what the house format is.

## The format (keep these every time)

| Part | Rule |
| --- | --- |
| Canvas | 1080×1920, 30 fps, talk cut first, brand end card last (~3.9 s) |
| Ground | crumpled cream paper `#F3EBD8`/`#EEE7D8`, ink `#17140F` |
| Type (owner asked for clearer fonts, 2026-12-22) | Montserrat 800 for slips, typed lines and captions (was Special Elite — too hard to read); lowercase; typed lines still reveal with `steps(n)` in sync with the words. Shared CSS: `kit/scripts/scene_common.py` |
| Highlighter | yellow `#F7D417` bar sweeps behind the key words (`.hl` with `--hx` 0→1); orange `#FF7A1A` for the single strongest word |
| Marker words | Oswald 700 (was Permanent Marker), uppercase, white + orange, rotated −6° to −9°, 9 px ink stroke, a drawn underline or arrow |
| Paper slips | cream slips with a strip of masking tape, slapped on (scale 1.3→1, expo.out), key words highlighted |
| Cut-out scenes | 1–2 beats per video: speaker cut out (`hyperframes remove-background`) over (a) the paper ground with a hand-drawn risograph illustration above the head, (b) a torn B&W halftone collage made from the clinic's OWN footage |
| Transitions | paper only: torn sheet drops from the top, page flick across a cut, page torn in two, photo flash into the collage, white page slides up into the end card. No whip zooms, no glow, no white pill captions (those are v2) |
| Captions | Montserrat 800 on a cream paper strip, alternating −1.2°/+1° tilt, words ink from grey to black as said (`kit/compositions/captions.tpl.html`) |
| Camera | hard punch-ins 1.0 ↔ 1.2 on phrases, origin on the face; back to 1.0 while text sits above the head |
| Sound | lo-fi / boom-bap bed (MusicGen, `kit/scripts/musicgen.py`) at 0.14 under the voice, up to 0.4 on the end card; sfx = typewriter keys, typewriter bell, paper crumple, scribble, page turn, paper rip, shutter, pop (all in `kit/assets/sfx`, all CC0/Pixabay) |
| End card | `kit/compositions/endcard.html` unchanged: URBAN logo, "Sakit dah lama? Jangan tunggu lagi.", "Lagi lama tunggu, lagi lama nak pulih.", WhatsApp 017-800 8083 |

## What changes every video (so no two look the same)

The owner also wants each video to look different from the last. Keep the format; change the content:
- the hand-drawn illustration (muscle, spine, knee, shoulder… drawn for the topic),
- the collage photos (different frames of the clinic, gym, treatment room, certificates),
- which beats get a cut-out, which get a top sheet, which get slips,
- the paper seed (`plates.py paper OUT seed`), the music (new MusicGen seed/prompt),
- the orange accent word.
Record each video in `DESIGN-LOG.md` (topic, illustration, collage sources, music prompt) and check it before starting.

## Standing rules from the owner (also in /CLAUDE.md)

Face never covered; all text inside the TikTok + Reels safe zone (y 288–1248, x 120–888, x ≤ 780 below y 840);
music under the voice; cut repeats and awkward pauses; strongest hook first, on frame 0; good sound effects on
real on-screen moments; show a draft preview before the final render; reply in simple Malay, no technical questions.

## Thumbnail (owner's format, 2026-12-22)

Every video gets two covers, `thumbnail/cover_916.jpg` (1080×1920) and `thumbnail/cover_34.jpg` (1080×1440), made with
`kit/thumbnail/make_cover.py` + `kit/thumbnail/shoot.js` (Playwright):
face of the therapist in the upper half (frame from `assets/talk.mp4`, mouth open, eyes on camera), dark fade to
`#080A10` across the lower third, the series name `FISIO BERSAMA URBAN` centred in white caps (no episode number — the owner asked for it
to be removed; pass `""` as EP), then a two-line Oswald 700 headline — line 1 white (the question / problem),
line 2 orange `#F39A3C` (the answer / warning) — and a short white rule under it. Headlines auto-shrink to 960 px.
Write a TikTok caption to `CAPTION-TIKTOK.md` too.

```bash
python3 kit/thumbnail/make_cover.py <project>/thumbnail <frame.jpg> <faceX> <faceY> "" "FISIO BERSAMA URBAN" "LINE 1" "LINE 2"
node kit/thumbnail/shoot.js /abs/path/<project>/thumbnail
```

Every final then opens on the 9:16 cover for 0.4 s and carries it as embedded cover art (owner, 2026-12-31):
`kit/thumbnail/prepend_cover.sh <project>/renders/<name>-final.mp4 <project>/thumbnail/cover_916.jpg`.

## Workflow

1. **Get footage**: `pip install gdown` then `gdown --folder <drive url> -O .media-in-<name>`; probe with ffprobe
   (phone clips are often rotated). A folder holding someone else's finished video is a style reference, not footage.
2. **Transcribe**: `whisper <clip>.wav --model turbo --language ms --word_timestamps True --output_format json`
   on each take; find fluffs/retakes and silences (`silencedetect=n=-40dB:d=0.2`).
3. **Cut**: order takes into hook → problem → cause → fix → CTA; trim to speech (±0.08 s), drop false starts;
   concat with ffmpeg at 1080×1920/30 fps, 30 ms audio fades, voice chain `highpass=85,lowpass=14000,acompressor`
   then two-pass `loudnorm I=-16 TP=-1.5` → `assets/talk.mp4` (`-g 30`). Re-transcribe `talk.mp4` for word times.
4. **Project**: `init <name> --resolution portrait --example blank --skip-skills --skill=hyperframes --non-interactive`;
   copy `kit/assets/*` into `assets/`, `kit/compositions/endcard.html` + `seams.html` into `compositions/`.
5. **Plates & cut-outs**: `kit/scripts/plates.py paper|collage|sheet|rip`; cut-outs per beat with
   `remove-background` (if onnxruntime fails: `npm install onnxruntime-node@1.21.1 --onnxruntime-node-install-cuda=skip --prefix ~/.cache/hyperframes/optional/onnxruntime-node@1.21.1`); mask matte leaks with a `clip-path` polygon.
6. **Captions**: `kit/scripts/words_from_whisper.py` → fix spelling, mark `emph` → `kit/scripts/make_captions.py`.
7. **Scenes**: one sub-composition per beat, copied from `example/` and rewritten for the new script
   (face band measured per take; all text y 300–680 above the head). Measure face positions on a gridded frame.
8. **Sound**: place sfx one frame after the picture using `hyperframes audio <file> --json` peaks; overlapping
   sounds on separate lanes; bed from `musicgen.py`, loudnorm −16.
9. **Check + look**: `check --json` (0 errors), `snapshot --at …` across every beat, fix, re-snapshot.
10. **Preview**: `render --quality draft -o previews/<name>-draft.mp4`, measure with ebur128, send with SendUserFile,
    wait for "okay, render" → `render --quality delivery`.
11. **Save**: `REVIEW.md` in the project, a row in `DESIGN-LOG.md`, commit and push.
