# Skit "POV: Bila frontdesk book 2 patient dalam 1 masa" (HyperFrames), edit notes

**Status:** FINAL rendered (14 Dec 2026) after the client said "Render final" (no changes from the preview).
Caption + covers (3:4, 9:16) delivered: see CAPTIONS.md, thumbnail.py.

## Source (Drive folder 1YjIrZkOnVVYF2wONOHlGwYPuzb3Nl4eT)
One clip, WA0048: 9.93 s, 576x1024 30 fps, -90° rotation. Proxy 1080x1920 (lanczos + unsharp), audio levelled to -16 LUFS.
The physio treats two patients at once: one hand on the seated patient's shoulder (maroon), the other holding a device on
the lying patient (grey). At 5.0-7.5 s he turns to the lying patient and that patient laughs; from 8 s he smiles awkwardly.

**Audio: no dialogue.** A murmur at 1.4-2.1 s (Whisper: "Okey, tak apa", p 0.4-0.8, unreliable) and laughter at 5.0-7.5 s.
"Terima kasih kerana menonton" is Whisper inventing words on room tone. The clip audio is kept for the laugh.

## Edit (13.73 s)
| Film | Source | Note |
|---|---|---|
| 0.00-2.60 | 0.00-2.60 | hook: POV title + two bookings in the same slot |
| 2.60-8.93 | 3.60-9.93 | 2.6-3.6 (identical static second) cut, hidden by a booking-system glitch |
| 8.93-10.33 | last frame | freeze 1.4 s, zoom 1.03→1.08, desaturated, "TRIPLE BOOKING?!" alarm |
| 10.33-13.73 | | end card |

## Look: "Sistem Tempahan" (booking / calendar app), new
- **POV title** (top band, 0-3.75 s) as a calendar header: "POV · ISNIN · 10:00 PG" / "Bila **frontdesk** book *2 patient* dalam 1 masa".
- **Day-view card** (left column x 120-366, y 556-906): the 10:00 slot holds booking A (maroon, Bahu) and B (slate, Bahu)
  side by side, a blinking red "BERTINDIH" badge; an amber "C ???" booking drops in at 7.05 s.
- **Phone notifications** (top band, my own lines, to confirm with the client):
  - 3.75 s Pesakit B: "Bang, sini pun sakit!"
  - 5.25 s Fisio: "Sabar, tangan 2 je!"
  - 6.60 s Frontdesk: "Bang, ada sorang lagi baru sampai!"
- **Alarm stamp** on the freeze: "⚠ AMARAN SISTEM / TRIPLE BOOKING?!".
- **End card:** "Tempahan disahkan" confirmation screen: "1 slot, 1 pesakit.", "Fisio fokus pada anda je", "Tak payah
  tunggu giliran", brand pill, "Tempah: 017-800 8083", "TAMAN MOUNT AUSTIN, JB".
- Palette: indigo #4F46E5, ink #1E1B4B, lavender #EEF0FF, red #FF4D4F, amber #FFB020, mint #22C55E.
- Fonts (new): Plus Jakarta Sans, DM Mono.

## Audio
- Music: "Hyperfun" by Kevin MacLeod (incompetech.com), CC BY 4.0. 0.3, ducked to 0.2 under the notifications and 0.06
  under the alarm, 0.6 on the end card.
- 22 SFX cues (see `sfx_sources.json`), all pyin-checked for 80-180 Hz voicing.

## QA (preview)
- HyperFrames check: 0 errors, 0 warnings.
- Face audit (selfie_multiclass, film 0-10.33 s): 0 of 138 frames. The day card was shortened from 420 to 350 px because
  its bottom edge and shadow touched the seated patient's hair (y ≈ 980) at 1.0-1.4 s and 8.3-8.9 s.
- Safe-zone sheet: all text inside y 288-1248 / x 120-888.
- Preview: 540x960, -15.1 LUFS, peak -2.2 dBFS.

## Final
`python3 build.py <proj>` → `render -q delivery` → `../bangun-pagi-hf/encode.sh raw out 1080 1920 16 -13.2` (the limiter
takes ~1 dB, so the target before the limiter is -13.2); face audit with `--skip 10.33-13.8`.
- UrbanRehab_DoubleBooking_FINAL.mp4: 1080x1920 30 fps, 13.74 s, -14.4 LUFS, peak -2.2 dBFS.
- HyperFrames check 0 errors / 0 warnings; face audit 0 of 138 frames; safe-zone sheet OK.
