---
name: urban-minimal-type
description: Urban Sports & Rehab Centre house format for TIPS videos — the simple "minimal kinetic type" edit (first used on sakit-bahu). Use for every new Urban Rehab tips / education talking-head video unless the owner asks for another style. Real footage the whole way, bold white type with one accent colour above the head, line icons, plain captions, slow push-ins. Reusable kit (fonts, sounds, scrim, captions, index builder, end card).
---

# Urban Rehab tips format: minimal kinetic type

The owner chose this on 2026-12-29 after `sakit-bahu/` ("Simpan design ni untuk video tips seterusnya").
The brief that produced it: "design simple dan tak serabut". Reference build: `sakit-bahu/` (finished) and `example/` here
(`example/build_scenes.py` wrote every scene + captions for that video). Read `/hyperframes` first for the render contract.

Other formats stay available: paper collage (`urban-paper-collage`) when the owner asks for it, and the clean
review-card look of `testimoni-kim/` for patient testimonials.

## The format (keep these every time)

| Part | Rule |
| --- | --- |
| Canvas | 1080×1920, 30 fps; talk cut first, brand end card last (3.9 s, `kit/compositions/endcard.html`) |
| Footage | the real video the whole way — no cards, boxes, paper, cut-outs or background swaps |
| Shade | `kit/compositions/scrim.html`: soft dark gradient over the top 760 px (and a faint band behind the captions) so white type reads on a bright room |
| Type | Manrope 800 for titles and captions, Manrope 600 caps + wide tracking for small kickers (`.k`). Left-aligned at x 120, y 290–600, always above the head |
| Colour | white + ONE accent colour (`.y`, `.bar`, `.dot`, caption key words). Nothing else coloured |
| Motion | each line rises in (`up`: y 34→0, 0.42 s expo.out) on the word it matches and lifts out (`out`) before the next beat; one thing on screen at a time |
| Devices | thin accent underline that draws on (`line`), white line icons that draw themselves (`draw`, every path `pathLength="1"`), an `01 / 03` counter for lists of examples, accent dots for a list of causes/steps |
| Captions | plain white Manrope 800 54 px words with a soft shadow, no pill/box, key words in the accent colour, ≤3 words / 18 chars a group, at y 1085–1215 on the chest (`minimal.captions`) |
| Camera | every take alternates wide 1.0 / close 1.09 and drifts in +0.035 across the take, origin on the measured face (`minimal.make_index`). Hard jump cuts, no wipes, no whip zooms |
| Sound | `kit/assets/sfx`: `pop` on titles, single `tick` on icons/underlines/kickers, `impact` on the one warning line, `swell` (~0.3 s before a new section), `chime` on the CTA, `whoosh-short` into the end card; volumes 0.2–0.4. Music bed ~18 dB under the voice (bed 0.16 → 0.38 on the end card) |

## What changes every video (so no two look the same)

Keep the format; change the content, and check `DESIGN-LOG.md` first:
- the accent colour (used so far: yellow `#ffc83d` sakit-bahu, coral `#ff6b5b` warm-up; next ideas: mint `#3ee0a1`, sky `#4cc3ff`, orange `#ff9a3c`, lilac `#b98cff`),
- the line icons (drawn for the topic: objects, body part, movement arrows),
- the beat layout (counter list, dot list, big single statement, two-line question, number/stat, do vs don't),
- which line gets the `impact` and the underline,
- the music (new MusicGen prompt + seed every time, instrumental, calm under the voice),
- the hook title (his strongest line, on frame 0).

## Wide shots (face high in the frame)

When he stands far back and the face sits at y ≈ 400–650 there is no room above the head. Do what `warm-up/` did:
`make_index(..., wide=1.12, close=1.2, push=0.03, origin=(0, 0))` zooms every take about the top-left corner, which makes him
bigger and pushes the face right/down; put the text in a left column (x 120 to ~40 px short of the face's left edge after zoom,
y 330–720) and swap `scrim.html` for a left-side shade with a masked bottom fade (see `warm-up/compositions/scrim.html`).

## Standing rules from the owner (also in /CLAUDE.md)

Face never covered (measure the face per take with YuNet — see Workflow — and keep text above its top edge, ≥30 px clear);
all text inside the TikTok + Reels safe zone (y 288–1240, x 120–900, x ≤ 780 below y 840; `check` reports YouTube Shorts too — ignore those);
music under the voice; cut repeats and awkward pauses; strongest hook first; sound effects only on real on-screen moments;
show a draft preview before the final render; reply in simple Malay, no technical questions.

## Thumbnail and caption

Same as the other formats: the "FISIO BERSAMA URBAN" cover from `../urban-paper-collage/kit/thumbnail/` (face on top, dark fade,
series name, two-line headline white + orange, no episode number), plus `CAPTION-TIKTOK.md`:

```bash
K=.claude/skills/urban-paper-collage/kit/thumbnail
python3 $K/make_cover.py <project>/thumbnail <frame.jpg> <faceX> <faceY> "" "FISIO BERSAMA URBAN" "LINE 1" "LINE 2" 1.3
node $K/shoot.js /abs/path/<project>/thumbnail
```

## Workflow

1. **Footage**: `gdown --folder <drive url> -O .media-in<N>` (add `.media-in<N>/`, `<project>/.hyperframes/`, `<project>/renders/`,
   `<project>/.media/` and `!<project>/assets/**` to `.gitignore`); ffprobe each clip (phone clips are often rotated).
2. **Transcribe** each clip: `whisper <clip>.wav --model turbo --language ms --word_timestamps True --output_format json`;
   silences with `silencedetect=n=-40dB:d=0.2`; re-run whisper on short slices where a word is unclear.
3. **Cut**: hook → problem/examples → cause → fix/CTA; trim lead-in silence, pauses ≥0.3 s and false starts; concat at
   1080×1920/30 fps with 30–40 ms audio fades; voice chain `highpass=f=85,lowpass=f=14000,acompressor=threshold=-24dB:ratio=3:attack=8:release=120:makeup=4dB`
   then two-pass `loudnorm I=-13:TP=-1:LRA=8` (linear) → `assets/talk.mp4`; last frame → `assets/end-still.jpg`.
   Re-transcribe `talk.mp4` (with an `--initial_prompt` of the medical terms) for word times.
4. **Project**: `init <name> --resolution portrait --example blank --skip-skills --skill=hyperframes --non-interactive`;
   copy `kit/assets/*` → `assets/` and `kit/compositions/*` → `compositions/`.
5. **Face**: YuNet (`face_detection_yunet_2023mar.onnx` from huggingface.co/opencv/face_detection_yunet, `cv2.FaceDetectorYN`,
   opencv-python-headless 4.10) on every 3rd frame → median box and min top per take. Text bottom must stay above that top.
6. **Scenes + captions + index**: write a `build_scenes.py` for the video (copy `example/build_scenes.py`) using
   `kit/scripts/minimal.py` — `scene()` per beat, `captions()` from the whisper words (fix spelling, set `emph`),
   `make_index()` with the beats, takes (cut time + face centre) and sfx list.
7. **Music**: `python3 .claude/skills/urban-paper-collage/kit/scripts/musicgen.py "<prompt>" out.wav <seed>` (MusicGen, takes a few minutes on CPU — start it early in the background), extend with `acrossfade` of itself from 4 s,
   `loudnorm I=-16` → `assets/bgm.mp3`.
8. **Check + look**: `check --json` (0 errors; fix any TikTok/IG `outside_safe_zone`), `snapshot --at …` on every beat, read the frames.
9. **Preview**: `render --quality draft -o previews/<name>-draft.mp4`, ebur128 (voice ≈ −13 LUFS, peak ≤ −1), SendUserFile, wait for "render".
10. **Final**: `render --quality delivery -o <project>/renders/<name>-final.mp4`, thumbnail, then put the cover in the video
    (`../urban-paper-collage/kit/thumbnail/prepend_cover.sh <final.mp4> <project>/thumbnail/cover_916.jpg`, owner's rule 2026-12-31), caption, `REVIEW.md`, a row in `DESIGN-LOG.md`,
    `git add -f` the final, commit, push.

`kit/scripts/face_blur.py` (from testimoni-kim) blurs a tracked face in `talk.mp4` when a patient asks to stay anonymous.
