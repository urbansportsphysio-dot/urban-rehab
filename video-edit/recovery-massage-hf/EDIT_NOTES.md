# "Baru lepas finish Hyrox? Sports massage untuk recovery": edit notes

Source: Drive folder 1HGKwDpfiRLr2OKCVIvRORYvsy4t-jIss (WA0036, WA0037, WA0039, WA0040, WA0041, WA0042).
Renderer: `build.py` (HyperFrames 0.10.11). See its docstring for the transcript, faces and layout.

## Cut (20.3 s, v2)
| film | clip | source | note |
|---|---|---|---|
| 0.00-0.74 | WA0042 | 1.00-2.11 at 1.5x | B-roll squat throw, under the voice "Baru lepas finish" (WA0036 2.38-3.12) |
| 0.74-1.70 | WA0036 | 3.12-4.08 | "korang punya Hyrox?" |
| 1.70-7.78 | WA0037 | 2.72-8.80 | "dah berlari, dah pushing, dah pulling, buat semua activity, ... ketat ... sore" |
| 7.78-12.64 | WA0039 | 3.22-8.08 | take 2: "kalau nak sports massage, boleh datang dekat Urban Sports Centre untuk ... recovery" |
| 12.64-17.02 | WA0041 | 0.34-4.72 | "booking, tekan link dekat bio ... follow" |
| 17.02-20.32 | end card | | battery 100%, "Lepas Hyrox? Sports massage!", brand, WhatsApp, location |

Cut: WA0036's false start "Baru lepas fi-" (1.1-1.9 s; v1 used it, so the client heard "baru lepas" twice); WA0040 (the
same take as WA0037 at a lower resolution); WA0037's "Of course, after dah lepas finish semua Hyrox" (repeats the hook);
WA0036's "so kalau korang nak dapatkan recovery" (said again in WA0039); WA0039 take 1; pauses.

## Client feedback
- v1 -> v2 (15 Dec): "Baru lepas tu dah ulang 2 kali. Dan ini video untuk Hyrox." The hook now uses only the full
  second attempt. "hair out" / "aerobics" in Whisper were "Hyrox": title HYROX?, battery chips LARI / SLED PUSH /
  SLED PULL / AKTIVITI, CTA "Hyrox recovery", end card "Lepas Hyrox? Sports massage!".

## Flags for the client
- WA0037 "muscle" (Whisper: "masa"; on screen "otot"), "sore" (Whisper: "sonos").
- WA0039 "sports massage" (Whisper: "spa / small massage"). He says "Urban Sports Centre"; on screen "Urban".
- WA0041 "booking ...?" (Whisper: "berman"; maybe "sekarang" or "sesi"), not on screen.

## Look: "Bateri Otot"
A phone battery for the muscles. Hook: title card HYROX? + LOW BATTERY draining to 12%.
WA0037: the battery drains on each activity (-25% LARI, SLED PUSH, SLED PULL, AKTIVITI) and goes red on KETAT / SORE.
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
- Face audit: 0 of 204 frames (end card skipped, no faces there).
- `tiktok_safe.py` sheet at 0.3 / 1.2 / 3.0 / 7.3 / 9.5 / 11.9 / 14.5 / 16.5 / 19.0 s: all inside the safe zone.
- Preview -13.7 LUFS, peak -2.1 dBFS.

## Final (client: "Render final")
- `python build.py <proj>` (no flag), `hyperframes render -q delivery`, then `encode.sh raw out 1080 1920 16 -13.7`.
- Out: UrbanRehab_HyroxRecovery_FINAL.mp4, 1080x1920 30 fps, 20.3 s, -14.0 LUFS, peak -2.2 dBFS.
- check 0/0; face audit 0 of 204 frames (end card skipped); safe sheet OK.
