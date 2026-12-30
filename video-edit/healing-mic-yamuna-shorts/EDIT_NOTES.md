# Healing Mic: 15 TikTok / IG shorts from "Founder of Urban Sports & Rehab Centre"

Source: the full episode in `video-edit/healing-mic-yamuna-full` (Puan Yamuna with Puganesheswary). Its joined
IMG_0126..IMG_0132 timeline, word transcript (`words_fixed.json`), EDL, head boxes (`heads.json`) and the dereverbed
voice (`voice48k_v2.wav`, from the "kurangkan bunyi bergema" fix) are reused.

Client brief (30 Dec 2026): 15 short clips for TikTok and Instagram, edited with HyperFrames; transcribe first, motion
graphics and premium SFX where they fit; never block a face; TikTok / IG safe zone; background music under the voice;
cut repeats and awkward pauses; strongest hook first; **simple design, easy-to-read font**; preview before render.

## The 15 shorts

| id | Topic | Hook (played first) | Music (Kevin MacLeod) | Length |
|---|---|---|---|---|
| 01_singapura | Fresh grad in Singapore | "every day I call my father I cry, I say I really cannot take it this job" | Touching Moments Two - Higher | 49.8 s |
| 02_housecall | Started with house calls | "I terpaksa balik, I terpaksa kerjalah, kan? So, terpaksa. So, I got no choice." | Inspired | 56.8 s |
| 03_nama | Why the name Urban Sports & Rehab Centre | "Katakan ada ankle sprain. Ramai orang tak tahu fisio boleh buat ankle sprain." | Fresh Air | 42.9 s |
| 04_atoz | Doing everything yourself | "everything you have to get yourself from A to Z, you have to do yourself" | Fearless First | 50.9 s |
| 05_suami | The husband behind her | "among all them, I think my husband was a big pillar for me" | Heartwarming | 44.3 s |
| 06_why | Advice for women starting a business | "always remember why we started this" | Wallpaper | 48.5 s |
| 07_juggle | Gym at 6 am, kids and work | "gym is my stress buster, so I must go to gym" | Upbeat Forever | 59.8 s |
| 08_sesi | How many physio sessions? | "so I always tell them why you came so late" | Dreamer | 40.3 s |
| 09_google | Patients who self-diagnose | "sometimes they come with their own diagnosis" (Puga) | Easy Lemon | 37.3 s |
| 10_student | Want to be a physio? | "make sure you are ready in your mind to say okay I'm ready to help people" | Morning | 59.9 s |
| 11_gerak | The best medicine is movement | "the best medicine for our body is movement. The more you move, the better..." | Carefree | 40.3 s |
| 12_complain | The more you complain... | "the more you complain, the more negativity you attract" | Movement Proposition | 43.9 s |
| 13_amirul | Spotting potential in the team | "he is so confident on what he's doing until patients can compliment him" | Wholesome | 56.2 s |
| 14_feeldown | It's okay to feel down | "it's okay to feel down, you are human, okay, you're not a god" | Healing | 42.8 s |
| 15_tidur | The happiest moment as a physio | "when my patient comes and tell me today I can sleep, that is the most happy" | Lasting Hope | 50.1 s |

The hook is taken out of its place in the story, so nothing is heard twice. Pieces are written as phrases in
`specs.py` (`piece("first words", "last words", near)`), resolved to exact word times, cut against the full episode's
EDL (fillers, stutters and long pauses stay out), and every edge is moved onto the real silence in the voice track
(same edge logic as the Amirul shorts).

## Layout (the Amirul format 1, turned upside down)
In this episode both heads always sit low: head tops are at y 790-940 (1080x1920) in every shot. So, in the house
TikTok safe zone:
- **Progress bar** at the top of the safe zone (y 230), the Healing Mic **badge** under it at (119, 246).
  The first test had the bar at y 1372, where it crossed Puan Yamuna's long hair (the audit counts hair).
- **Topic plate** at y 338 during the hook, with the hook chip under it (y 408).
- **Chips, name tags, cards, stat and VS** from y 338. Each must end 36 px above the highest head while it is on
  screen (head top after the punch-in and the flash zoom); `plan` warns if not.
- **Captions** bottom-anchored at y 770, or 30 px above the highest head, and under any visible graphic. If they don't
  fit, they shrink 52 → 48 → 44 → 42 px.
- A soft navy **scrim** over the top 780 px (alpha 0.5 → 0, transparent from about y 700) calms the busy banners
  behind the text.
- Simple and readable: one font family (Inter Display Black / ExtraBold, Inter Bold). Captions are in sentence case,
  white with a black stroke, word by word, with keywords on a coloured pill. Max 24 characters per line, 1–2 short
  graphics per idea.
- Speech is the speakers' own words (mostly English, some BM). All graphics are in BM.

## Audio
- Voice pieces with 12 ms fades, at -16 LUFS. Music bed 13 LU under the voice, ducked a further 6 dB under speech,
  lifted on the end card, then faded. loudnorm -14 LUFS, true peak -1.5 dB.
- Premium SFX bank (`$S/hf/acl-rawatan/assets/sfx`), cut to 1.6 s with a fade, at mix level:
  - click at the start, impact on the hook chip;
  - gwhoosh into the story, whoosh_c on story cuts;
  - click on chips, swish on name tags, whoosh_c + tick per row on cards, impact on stat, tick on the VS winner;
  - gwhoosh / shimmer / twinkle on the end card.

## Build
```
python shorts.py plan  <id|all>
python shorts.py build <id> <hf_dir>   # then: cd <hf_dir> && npx --yes hyperframes@0.10.11 render --format png-sequence -o ../png
python shorts.py comp  <id> <hf_dir> <png_dir> <out.mp4> [--final] [--audit]
python verify_short.py plan.json preview.mp4 out.txt [en|ms]   # re-transcribe, words around each cut
```
Batch: `$S/yshorts/render.sh <ids>` (build + HyperFrames PNGs, one at a time) and two `$S/yshorts/comp.sh <ids>` lanes
(comp + face audit) → `$S/out/HMY_Short_<id>_PREVIEW.mp4`.
"Render final" = `comp --final --audit` from the same PNGs.

`verify_short.py` now takes a language (default `en`): with `ms`, Whisper translated the English speech into BM.

## Music credit (put in the TikTok / IG caption)
"<track>" Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0

## Preview QA (30 Dec 2026)
- Face audit (MediaPipe head mask, every 3rd frame): **0 frames** with graphics on a head, in all 15.
- `tiktok_safe.py` sheets (7 frames each, end card included): all text inside x 0.10–0.86, y 0.12–0.72.
- `verify_short.py` (en) over every cut: no clipped words. In 01 the hook ends on "this job", which lands on the
  silence before "like".
- Loudness: -13.9 to -14.6 LUFS, true peak ≤ -1.4 dB.
- Caption fixes after the first pass:
  - Whisper's "..." and the "Grab it.." double stop are collapsed to one full stop.
  - "air" → "ha," in 10_student (SRC_FIX at 1778.317 / 1779.177 / 1788.237).
- Still to confirm with the client:
  - 13_amirul "carry out the senior for this sports therapist" (maybe "session");
  - 12_complain "grab it" (Whisper heard "craft it");
  - 10_student "ha, boleh tidur tau, ha, tak sakit".

## Round 2 (31 Dec 2026): "biar habis cakap dahulu" + simple, elegant design
Client: many hooks cut the sentence before the next clip; make the design simple and elegant with clear wording.
- **Why the hooks clipped:** this voice track's room tone sits around -38 dB, so `edge_end` (silence < -42 dB) never
  found silence and kept Whisper's word end. Whisper runs ~0.2-0.3 s early here, so the tail of the last hook word was
  cut, and in most hooks she carries straight on into the next sentence.
- **Fix:**
  - Every hook now ends on a full sentence.
  - The cut sits at the measured breath after it (`HOOK_END`, source time, found from the voice envelope).
  - The voice fades over 40 ms, then the last frame **holds 0.4 s** (`HOLD = 12`, slow 1.5% push) before the gwhoosh
    and the flash into the story.
  - Hooks extended to the end of the sentence:
    - 01 "...this job, like it's so hard for me."
    - 04 "...so nothing that people is going to help you."
    - 06 "...why we started this, okay."
    - 07 "...so I try to go five times but I get injured."
    - 08 "...why you came so late, if it's very severe, correct."
    - 12 "...negativity you attract, this is me lah, okay."
  - Pieces the story already used are trimmed automatically, so nothing plays twice.
- **Design:**
  - Graphics are white cards (`PAPER`) with navy text (`INK`) and one accent per graphic, shown as a thin side stripe
    (`ACC`). Icons are small and in one colour.
  - Topic plate is a small uppercase eyebrow on navy. Card labels are small uppercase green. Cards grow row by row.
  - Captions are Inter Display ExtraBold, white on a soft dark box per line. The whole line shows at once and each
    word brightens (0.62 → 1) as it is spoken. Keywords are gold.
  - The top scrim is gone. The progress bar is white.

- Re-check after round 2 (`verify_short.py`): hook ends are clean. Two more fixes:
  - **09:** "diagnosis" ran straight into "so…" with no breath. The hook is now Puga's whole question
    ("...how you will actually handle it?", cut at the breath at 1353.66), and her name tag is dropped (the plate and
    hook chip hold the top band during the hook).
  - **06:** the retranscription doesn't hear "okay" after "started this", so that caption word is dropped
    (`SRC_FIX` 909.43).
- Graphic handoffs: `fade_out` now ends at `t_end` (0.12 s), so two graphics in the same band never overlap mid-switch.

## Final (31 Dec 2026)
Client: "Render final, dan masukkan sekali thumbnail dekat setiap video. Lepastu beri caption untuk tiktok sekali".
- 15 finals `$S/out/final/HMY_Short_<id>_FINAL.mp4`:
  - 1080x1920, 30 fps, x264 CRF 16, AAC 192k;
  - -13.6 to -14.7 LUFS, true peak ≤ -1.4 dB;
  - 38–61 s, 38–61 MB each.
- QA:
  - Face audit 0 frames in all 15.
  - `tiktok_safe.py` on the finals (cover frame included) is clean.
- **Thumbnail in the video:** `comp --cover <png>` writes the 9:16 cover as the first `COVER_F = 9` frames (0.3 s)
  straight into the encoder, so there's no second encode. The audio gets `adelay` 300 ms after loudnorm; measured voice
  onset 0.302 s vs 0.002 s in the preview.
- **Covers:** `cover.py` (Node Playwright via `shot.js`), `$S/out/covers/HMY_Short_<id>_cover_916.png` and
  `_cover_34.jpg` (1080x1440, crop from y 180–200).
  - Logo, "THE HEALING MIC · PUAN YAMUNA" eyebrow, navy title card with one gold word, and the line "Pengasas Urban
    Sports & Rehab Centre".
  - The title is fitted (100 → 76 px) to end ≥ 74 px above the head top (30 px margin + 44 px card shadow).
  - Audit: 0 px on the head and 0 px within 30 px of it, for all 15.
- **Cover frames:** `$S/yshorts/cov/pick.py` scores the 1 fps face scan (smile, blink, jaw, yaw, size), then refines
  at 0.1 s on sharpness.
  - 01–07, 09 and 15 come from their own clips.
  - 08, 10, 11, 12 and 14 use smiling face-on frames from elsewhere in the episode (191.4, 86.5, 482.7, 2012.4 and
    380.1 s).
  - 13 uses 593.4 s, because she faces Puga throughout that clip.
- **Captions:** `CAPTIONS.md` (TikTok / IG, BM, each with its Kevin MacLeod CC BY 4.0 credit and a posting order).
  - In 13 the caption avoids "senior", because that word is still unconfirmed (the chip in the video reads
    "KINI: SENIOR SPORTS THERAPIST").
