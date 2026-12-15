# "Otot ketat & sore lepas workout? Sports massage untuk recovery": edit notes

Source: Drive folder 1HGKwDpfiRLr2OKCVIvRORYvsy4t-jIss (WA0036, WA0037, WA0039, WA0040, WA0041, WA0042).
Renderer: `build.py` (HyperFrames 0.10.11). See its docstring for the transcript, faces and layout.

## Cut (21.3 s)
| film | clip | source | note |
|---|---|---|---|
| 0.00-0.93 | WA0042 | 1.00-2.40 at 1.5x | B-roll squat throw, under the voice "Baru lepas finish" (WA0036 1.02-1.95) |
| 0.93-2.69 | WA0036 | 2.32-4.08 | "korang punya workout?" (pause before it cut) |
| 2.69-8.77 | WA0037 | 2.72-8.80 | "dah berlari, dah pushing, dah pulling, buat semua activity, ... ketat ... sore" |
| 8.77-13.63 | WA0039 | 3.22-8.08 | take 2: "kalau nak sports massage, boleh datang dekat Urban Sports Centre untuk ... recovery" |
| 13.63-18.01 | WA0041 | 0.34-4.72 | "booking, tekan link dekat bio ... follow" |
| 18.01-21.31 | end card | | battery 100%, brand, WhatsApp, location |

Cut: WA0040 (the same take as WA0037 at a lower resolution); WA0037's "Of course, after dah lepas finish semua exercise"
(repeats the hook); WA0036's "so kalau korang nak dapatkan recovery" (said again in WA0039); WA0039 take 1; pauses.

## Flags for the client
- WA0036 "workout" (Whisper: "hair out").
- WA0037 "exercise" (Whisper: "aerobics", cut anyway), "muscle" (Whisper: "masa"; on screen "otot"), "sore" (Whisper: "sonos").
- WA0039 "sports massage" (Whisper: "spa / small massage"). He says "Urban Sports Centre"; on screen "Urban".
- WA0041 "booking ...?" (Whisper: "berman"; maybe "sekarang" or "sesi"), not on screen.

## Look: "Bateri Otot"
A phone battery for the muscles. Hook: title card + LOW BATTERY draining to 12% and an "Otot ketat & sore" chip.
WA0037: the battery drains on each activity (-25% LARI, PUSH, PULL, AKTIVITI) and goes red on KETAT / SORE.
WA0039: plugs in on "sports massage", charges to 100% "RECOVERED!" on "recovery". WA0041: clinic card with TEMPAH
(link di bio) and FOLLOW buttons tapped on the words. End card: battery charges to 100%.
Palette charcoal #0F1217, green #3DDC84, red #FF3B5C, amber #FFB547. Fonts Unbounded + Sora (new).

## Audio
- Voice: voice_prep to -16 LUFS per clip (hook VO at 0.75).
- Music: "Funkorama" by Kevin MacLeod (incompetech.com), CC BY 4.0, from 0.5 s: 0.22 on the B-roll, 0.12 under speech
  (about 20 dB under the voice), 0.45 on the end card.
- SFX: 15 cues at 0.14-0.35 (see sfx_sources.json).

## QA (preview)
- `hyperframes check`: 0 errors, 0 warnings.
- Face audit: 0 of 214 frames (end card skipped, no faces there).
- `tiktok_safe.py` sheet at 0.5 / 1.8 / 4.0 / 8.4 / 10.5 / 12.9 / 15.5 / 17.5 / 19.8 s: all inside the safe zone.
- Preview -13.8 LUFS, peak -2.0 dBFS.
