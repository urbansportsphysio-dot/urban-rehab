# "4 warm up sebelum main badminton" (HyperFrames), edit notes

**Status:** FINAL rendered (14 Dec 2026) after the client said "Render final" (no changes from the preview). 36.6 s (33.4 s body + 3.2 s end card). Caption + covers (3:4, 9:16) delivered: see CAPTIONS.md, thumbnail.py.

## Source (Drive folder 1-x1Q0R9XyKKuEe-rhxddBU3_joSZu9dg)
All clips are 720x1280 30 fps with -90° rotation metadata. Proxies are 1080x1920 (lanczos + unsharp). The voice clips are
levelled to -16 LUFS (`../bangun-pagi-hf/voice_prep.sh`).

| Clip | Content | Audio |
|---|---|---|
| WA0033 | physio (blue scrubs), intro in front of the testimonial wall | speech |
| WA0030 | demo 1: diagonal pull-apart, alternating sides | room tone only (Whisper invented "Okey") |
| WA0031 | demo 2: band pull-apart, arms forward | room tone ("Terima kasih" invented) |
| WA0032 | demo 3: arms forward, forearm / wrist twist | room tone ("Terima kasih" invented) |
| WA0034 | demo 4: band from hips to overhead, down to shoulder height, overhead again, down | room tone ("Terima kasih" invented) |
| WA0035 | physio, CTA by the treadmill | speech; 0.85-1.55 s is a mumbled false start |

Transcript (faster-whisper large-v3 on the levelled, trimmed clips, `words_trim.json`):
- WA0033: "Untuk anda yang selalu main badminton, anda boleh cuba 4 warm up ni sebelum anda start main badminton. Guna
  resistance band je pun boleh."
  - Whisper heard "memadminton" / "memet vinton" for "main badminton".
  - Unsure words: "resistance" (p 0.47-0.57), "start" (0.39-0.51).
- WA0035: "So, kalau anda nak lebih banyak tips tentang exercise, anda boleh follow kita punya account. Kalau nak datang
  untuk appointment, boleh tekan dia dekat bio sekarang."
  - Unsure words: "dia" (p 0.29-0.32; one pass heard "ni") and "Kalau (anda) nak" (one pass had "anda", p 0.46).

## Edit
| Film | Seg | Clip | Source | Note |
|---|---|---|---|---|
| 0.00-5.82 | T1 hook | WA0033 | 0.68-6.50 | lead-in silence cut |
| 5.82-11.32 | X1 | WA0030 | 1.40-6.90 | 1.4 s standing still cut |
| 11.32-16.92 | X2 | WA0031 | 1.10-6.70 | |
| 16.92-21.87 | X3 | WA0032 | 1.20-6.15 | |
| 21.87-27.07 | X4 | WA0034 | 1.90-7.10 | first full rep; the second, identical rep is cut |
| 27.07-33.41 | T2 CTA | WA0035 | 1.86-8.20 | false start 0.85-1.55 and pause cut |
| 33.41-36.61 | end card | | | |

## Look: "Papan Skor Badminton" (TV badminton score bug), new
- **Scoreboard** (top band y 300-424): court-green score block and black name block. States:
  - "MAIN BADMINTON?"
  - "4 WARM UP" (on "4 warm up")
  - 1/4 to 4/4 with the move name, an English sub-line and a serve dot
  - "4/4 SIAP!", then "FOLLOW kami" (on "follow"), then "LINK DI BIO" (on "appointment")
- **Shuttle smash:** a shuttlecock flies cork-first into the board at every move; the board shakes and flashes.
- **Info panel** (lower band y 1072-1244, x 120-780):
  - "10X" reps pill
  - "BAGUS UNTUK" plus the benefit
  - a net-tape progress bar where a shuttle travels for the length of the move, then a green tick
- **Captions** (same lower band, talk clips): two lines, Manrope 800 46px, keywords in band yellow.
- **End card:** top-view court lines on court green, "WARM UP DULU, BARU SMASH!", brand pill, WhatsApp pill and
  location, all inside x 120-780 below y 840.
- Palette: court green #0B7A4B / #0B5E3C, board #0D1117, band yellow #FFD60A.
- Fonts (new): Big Shoulders Display, Manrope.

Move names and benefits are mine, to confirm with the client:

| Move | Name | Benefit |
|---|---|---|
| 1 | Tarik Serong (Diagonal pull-apart) | Smash & clear |
| 2 | Tarik ke Sisi (Band pull-apart) | Bahu lebih stabil |
| 3 | Pusing Pergelangan (Wrist twist) | Kawalan raket |
| 4 | Angkat Atas Kepala (Overhead raise) | Pukulan overhead |

"10x" is a suggested rep count, not counted from the clips.

## Audio
- **Voice:** the talk clips at -16 LUFS.
- **Music:** "Werq" by Kevin MacLeod (incompetech.com), CC BY 4.0, from 0.5 s.
  - Under the voice: 0.12, about 12 dB under it.
  - Demos: 0.5. End card: 0.6, then fade out.
- **SFX:** 42 cues, Sonniss GDC premium plus the house set (`sfx_sources.json`):
  - racket swing + woodstick swish + shuttle smash + scoreboard flip at every move
  - pop for the info panel, ping when the progress is full
  - finger whistle at move 1
  - small applause on "4/4 SIAP!" and on the end card
  - click on Follow, notif on the bio
- **Voice check:** every new SFX was pyin-checked for sustained 80-180 Hz voicing (0 %). The ball-bounce and stadium-crowd
  candidates were rejected.

## Commands
```
python3 build.py <proj> --preview && npx hyperframes@0.10.11 check
npx hyperframes@0.10.11 render -q draft -o prev_raw.mp4
python3 build.py <proj> --clean && npx hyperframes@0.10.11 render -q draft -c index_clean.html -o clean_raw.mp4   # then delete index_clean.html
bash ../bangun-pagi-hf/encode.sh prev_raw.mp4 UrbanRehab_WarmUpBadminton_PREVIEW.mp4 540 960 23
python3 ../sesi-fisio-hf/face_audit.py prev_raw.mp4 clean_raw.mp4 selfie_multiclass.tflite outdir --skip 33.41-36.7
python3 ../tiktok_safe.py prev_raw.mp4 sheet.png 0.3 1.5 3.0 ...
```

## QA (preview)
- `hyperframes check`: 0 errors.
  - The 7 remaining warnings are `line_unread` on the spoken captions. They follow the speech, which is fast; each
    two-line chunk is on screen for its own words.
- Face audit: 367 frames checked, **0 frames** with graphics on a head (end card skipped).
- Safe-zone sheet (15 samples): nothing readable in the red zones.
- Loudness: -14.4 LUFS, peak -1.7 dBFS.

## QA (final)
- `UrbanRehab_WarmUpBadminton_FINAL.mp4`: 1080x1920 30fps h264 CRF 16 + AAC, 36.65 s, -14.4 LUFS, peak -1.7 dBFS.
- `hyperframes check`: 0 errors. Only the 7 `line_unread` caption warnings remain.
- Face audit vs the clean pass (end card skipped): 367 frames checked, **0 frames** with graphics on a head.
- `tiktok_safe.py` sheet at 15 samples: nothing readable in the red zones.
