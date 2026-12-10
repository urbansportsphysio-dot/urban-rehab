# Reel: "3 posisi tidur" (bangun pagi sakit leher / pinggang)

**Status:** FINAL delivered (10 Dec 2026): UrbanRehab_3PosisiTidur_FINAL.mp4, 1080x1920 30fps, CRF 16, 47.1 s, -14.3 LUFS, peak -2.1 dBFS, 0 face frames (434 checked), safe-zone OK. Caption + covers (3:4, 9:16) delivered, see CAPTIONS.md.

## Source (Drive folder 1wLvQpHabCJh8Qln5zFucP_cc6i1SCjMW)

There is no reference reel in this folder. All six clips are 720x1280 portrait (stored 1280x720 with -90° rotation).

| Clip | What it is |
|---|---|
| WA0008 | Physio, talking-head intro (hook) |
| WA0009 | Demo: lying on the back, pillow under the knees (physio voice off-camera) |
| WA0010 | Demo: side-lying, pillow between the knees |
| WA0011 | Demo: close-up, neck pillow |
| WA0012 | Physio, recap and CTA ("still sakit? datang...") |
| WA0013 | Physio, book appointment / follow |

## Transcript flags (sent to the client)

| Whisper heard | Used in captions | Note |
|---|---|---|
| "tiga **portion** tidur" | posisi | |
| "akan **liatkan** pressure" | ringankan | Could also be "elakkan". |
| "tidur **barang** mengiring" | baring | |
| "letak **kaki** dekat tengah-tengah lutut" | bantal | Heard twice at p = 1.00, so he really says "kaki" (slip of the tongue). |
| "book **employment**" | appointment | |
| "**And therefore** boleh follow" | dan | |
| "urban sports **center**" | Urban Sports Centre | |

## Edit (BODY 43.4 s + end card 3.6 s = 47.0 s)

- **Cut:** the WA0012 recap ("kalau anda ada masalah sakit leher… boleh cuba 3 cara untuk tidur ni"), because it repeats the intro.
- **Also cut:** "ok," (WA0011), leading and trailing silences, and one internal pause (WA0011 5.85–6.12).
- **Kept:** a 0.44 s pre-roll on WA0008 so the alarm beeps before the first word.
- **Jump cuts:** inside one clip (WA0008 seg 2, WA0011 seg 2) they get a 1.06 punch-in.
- **Files:** `edl.json` → `snap_edl.py` → `split_pauses.py` → `edl_snapped.json`.

| Film | Source | Graphics |
|---|---|---|
| 0–5.1 | WA0008 hook | Alarm notification "ALARM 7:00 PAGI" (digital alarm beeps), then "Bangun pagi..." with pink chips SAKIT LEHER and SAKIT PINGGANG |
| 5.1–10.3 | WA0008 | Glass card "3 POSISI TIDUR / untuk tidur lebih selesa" with three line-icon tiles |
| 10.3–16.5 | WA0009 | Card "POSISI 01 Baring terlentang + bantal bawah lutut". The line figure draws itself, the knee pillow pops in, and the spine turns from pink to mint ("tekanan ↓"). A "BANTAL" pointer marks the real pillow. |
| 16.5–25.9 | WA0010 | Card "POSISI 02 Baring mengiring + bantal di celah lutut", with "✓ tulang belakang" and "✓ lutut". A "BANTAL" pointer marks the real pillow. |
| 25.9–32.4 | WA0011 | Card "POSISI 03 Bantal leher, tak tinggi, tak rendah": a pillow-height gauge where the knob goes to TINGGI ✗, then RENDAH ✗, then NGAM ✓. The mini head-on-pillow figure follows the gauge. |
| 32.4–37.5 | WA0012 | "Masih sakit? lepas cuba 3 posisi ni" (above the head), then a clinic card with ✓ Rawatan ✓ Assessment |
| 37.5–43.4 | WA0013 | "BOOK APPOINTMENT / link di bio ↗" with a tap-hand and ripple; follow card "+ FOLLOW" turns to "FOLLOWING" |
| 43.4–47.0 | end card | Night sky, moon, "Tidur lena, bangun tanpa sakit.", logo card, WhatsApp 017-800 8083, Taman Mount Austin |

- **Progress pill:** "☾ POSISI ●●●" top-right through the three positions.
- **Transitions:** a night veil with stars on each section change.
- **Captions:** kinetic, 2–5 words, with the active word in moonlight yellow. They sit below the head on the talking-head shots and between the card and the patient on the demo shots.

## Design: "night-mode sleep app" (new, unlike the earlier videos)

- Colours: indigo glass cards (#0E1033 / #1B1A55) with a lavender hairline, moon #FFD98A, pink #FF7AA2 for pain, mint #6EF2C2 for correct, lavender #B9B4FF.
- Fonts: Fraunces italic 800 (titles) and Nunito 900 (UI and captions), local woff2 files.

## Audio

- Voice: highpass, afftdn, compressor and loudnorm to -17 LUFS per clip.
- Music: "Easy Lemon" by Kevin MacLeod (incompetech.com), CC BY 4.0. **Credit it in the caption.**
  - Volume 0.5 on the pre-roll, 0.2 under the voice (about 15 dB below it), 0.7 on the end card.
  - Measured: voice alone -17.5 LUFS, full mix -17.2 LUFS over the body.
- 42 SFX cues. New premium picks are listed in `sfx_sources.json` (Sonniss GDC bundles, royalty-free):
  - Sonic Bat VHS digital clock (alarm)
  - David Dumais alarm beep
  - Cinematic Sound Design "Button Arp Twinkle"
  - Sonic Bat music boxes
  - Rescopic airy whoosh
  - Epic Stock Media shimmer
  - JSE woodstick swish
  - CB Sounddesign UI click
  - Plus the house pop / whoosh / ping / tick / notif / bubble / click set.

## QA

- Face audit: 0 frames out of 434. The clean render keeps the full-frame transition veil (`trans_fx.html`). The end card is skipped.
- The patient's head (WA0009/10) is small, so it comes from the tiled tracker. Every graphic there stays outside x 712–895, y 832–1053.
- tiktok_safe.py: all text sits inside x 0.10–0.86, y 0.12–0.72.

## Commands

```
python track.py (../skit-terserempak-hf) <clip> model track_<clip>.json 0.5
python heads_union.py <footage> edl_snapped.json model heads.json
python build.py <hf_proj> --preview   # --clean for the audit render, no flag for final
python ../sesi-fisio-hf/face_audit.py full.mp4 clean.mp4 model out --skip=43.35-48
python ../tiktok_safe.py full.mp4 sheet.png 0.3 3.6 8.6 12.8 21.5 31.6 34.8 39.3 42.4 45.8
```
