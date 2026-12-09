# Skit: "Bila Fisio & Pesakit terserempak kat luar"

**Status:** FINAL delivered (9 Dec 2026): UrbanRehab_SkitTerserempak_FINAL.mp4, 1080x1920 30fps, CRF 16, 16.9 s, -14.1 LUFS, peak -1.9 dBFS, 0 face frames, safe-zone OK. History: v2 added the client text changes ("BLANK SEKEJAP", "Single Leg Squat"); v3 muted all original clip audio to remove the man's voice.

## Source (Drive folder 1QIaMrGSzEUeECjXhzNCexQ4JcAHddJUA)

| Clip | What it is |
|---|---|
| WA0016 | Reference reel, a TikTok screen recording: "When Physio and Patient cross paths in public". Freeze-frame with labels "Physio: trying to recall their name" / "Patient: trying to recall their exercises". |
| WA0030 | Street scene, 7.4 s. No speech; Whisper invented "Terima kasih" on room tone. |
| WA0029 | Clinic scene, 8.8 s. Faint speech, roughly "Okay… macam ni buat… Bagus… [Dek/Sila] tengok sini". "Bagus" and "tengok sini" are fairly confident; the rest is unclear and was flagged to the client. |

## Edit (film timeline, TOTAL 16.8 s)

| Seg | Source | Film time | Content |
|---|---|---|---|
| A | WA0030 0.9–2.9 | 0.0–2.0 | Hook: patient walks up, physio steps in, title "Bila Fisio & Pesakit terserempak kat luar..." |
| F | freeze of WA0030 @ 3.0 | 2.0–4.4 | Flash plus "BLANK SEKEJAP" and "*awkward*". FISIO note "Cuba ingat nama dia..." with a loading bar stuck at 12%; PESAKIT note "Cuba ingat senaman dia..." with "???" |
| B | WA0030 3.0–5.6 | 4.4–7.0 | They pass each other, "*senyum je la*", whistle walk-off |
| C | WA0029 0.3–3.9 | 7.0–10.6 | VHS rewind, "FLASHBACK: minggu lepas di klinik", patient "Belajar senaman Single Leg Squat", bar loads, "Bagus!" bubble |
| D | WA0029 5.95–8.75 | 10.6–13.4 | "Tengok sini" bubble, bar reaches 100%, payoff "✓ NAMA DIJUMPAI — Cik Single Leg Squat!" |
| End | card | 13.4–16.8 | "Jumpa fisio kat luar? TEGUR JE! (dan jangan lupa buat senaman tu)", logo, WhatsApp, location |

## Design: "sticker comic" (new, unlike the earlier videos)

- Colours: ink #17151C, cream #FFF6E5, blue #2E6BFF (Fisio), coral #FF5A5F (Pesakit), sun #FFD23F, mint #22C58B.
- Stickers: white, with a 5 px ink border and a hard offset shadow.
- Fonts: Baloo 2 800 (display), Caveat 700 (handwriting), Inter (UI).
- Labels follow the heads, using track.py (HeadSeg on tiles every 0.1 s).

## Audio

- **Original clip audio is muted (client, 9 Dec: "buang suara lelaki dekat background").** Pitch analysis of WA0029 found only low voices (110–180 Hz) and no visible physio lip movement, so the whole clip track was dropped rather than cut word by word. The "Bagus!" and "Tengok sini" bubbles stay as text.

- Music: "Sneaky Snitch" by Kevin MacLeod (incompetech.com), CC BY 4.0. **Credit it in the caption.**
  - Volume 0.55 normally, 0.3 during the freeze, 0.5 in the flashback (no voice now), 0.6 on the end card.
- 43 SFX cues from the Sonniss GDC bundles (royalty-free): SmartSoundFX Cartoon, Sonic Bat VHS, Cinematic Sound Design Bloopers, SmartSoundFX Mavic, plus the house pop/whoosh/ping set.
- Mix: -14 LUFS, true peak about -1.9 dBFS (preview limiter at 0.76).

## QA

- Face audit: 0 frames.
  - The clean render (`--clean`) keeps the full-frame flash and VHS tint (`*_fx.html`) so that only text and graphics are measured. The end card is skipped.
- tiktok_safe.py: all text sits inside x 0.10–0.86, y 0.12–0.72. "● REC" was moved to x 752.

## Commands

```
python track.py WA0030.mp4 selfie_multiclass.tflite track_WA0030.json
python build.py <hf_proj> --preview     # or no flag for final; --clean for the audit render
npx hyperframes@0.10.11 render -q draft -o full.mp4 ; ... -c index_clean.html -o clean.mp4
python ../sesi-fisio-hf/face_audit.py full.mp4 clean.mp4 model out --skip=13.3-17
python ../tiktok_safe.py full.mp4 sheet.png 3.9 5.2 9.8 12.6 16.5
```
