# Mata Bos: "POV: 24 jam kena pantau dengan bos"

Drive folder 1QgfU9oAdqgLBMrQemDwGIXcMKHF8LpJG.

| Clip | Shot | Slacking | Glance at the boss (camera) | Then |
|---|---|---|---|---|
| WA0071 | treating a patient (electrotherapy) | phone in the other hand | 4.2 s | hides the phone, both hands on the patient |
| WA0072 | reception computer | phone while typing | 3.35 s | puts the phone down, types fast |
| WA0070 | resistance-band rack | phone in one hand | 3.3 s | hangs bands with both hands |
| WA0069 | water dispenser | phone + drinking | 6.45 s | bends, rushes off into the gym |

- All four clips are 720x1280 (rotated), scaled to 1080x1920 proxies.
- WA0064: reference reel (TikTok screen recording, "POV: 24 kau kene pantau dengan bos").

## Transcript
No clip has real speech. faster-whisper large-v3 only produced "Terima kasih (kerana menonton)" on each one. That
text is invented on room tone (-40 to -53 LUFS; see `words.json`). The clip audio is muted, and the video runs on
music + SFX.

## Edit (21.4 s)
| Scene | Source | Film | Glance |
|---|---|---|---|
| S1 WA0071 | 1.4-6.6 | 0.0-5.2 | 2.8 |
| S2 WA0072 | 1.7-5.3 | 5.2-8.8 | 6.85 |
| S3 WA0070 | 1.9-6.1 | 8.8-13.0 | 10.2 |
| S4 WA0069 | 4.3-9.7 | 13.0-18.4 | 15.15 |
| End card | blurred gym frame | 18.4-21.4 | |

- The hook is the most outrageous take: phone during treatment.
- The build-up follows the reference: the same gag, repeated.
- The run-off is the punchline, then the end card.

## Look: "Mata Bos" iOS-style focus widget (new)
- Notification-style hook card: MATA BOS · sekarang / "POV: 24 jam kena pantau dengan bos". The eye pupil looks
  around.
- Per scene, a frosted widget: eye icon + MATA BOS, a KANTOI n/4 counter, a toggle MOD SANTAI -> MOD RAJIN, and a
  caption.
  - Before: "Admin... sambil scroll", "Susun band sebelah tangan", "Rehat minum air... lama".
  - After: "Terus fokus 200%!", "Tiba-tiba laju menaip!", "Dua tangan terus!", "Lari cari kerja!".
- At each glance:
  - camera-shutter SFX and a 1.1x punch-in on the head
  - "BOS NAMPAK!", a red border and a shake
  - the counter ticks, the toggle flips with a marimba tone
- End card: "Tenang... depan pesakit, kami 100% FOKUS!", WhatsApp and brand.
- Fonts (new): Figtree, Archivo Black.

## Faces and safe zone
Head tracks are in `track_WA00xx.json` (HeadSeg on tiles, made with `track.py`).

| Scene | Head | Widget placement |
|---|---|---|
| S1, S2 | y >= 650 | top band y 300-600 |
| S3 | y 480-930 | lower band y 960-1220, x 120-780 |
| S4 drinking | y 180-707 | lower band |
| S4 bending | sweeps the frame | no widget |
| S4 walking | small, high | lower band again |

- The logo badge fades out while his head passes the top-left corner (film 16.05-16.65).
- HF check: its only remaining note is "text_over_face" at 8.3 s. That is the anatomy poster figure in the
  reception window, not a person.

## Audio
- Music: Spy Glass (Kevin MacLeod, CC BY 4.0) at 0.85.
- 16 SFX: Sonniss shutter, notification, marimba, swipe and cartoon "wee", plus house whoosh and pop. See
  `sfx_sources.json`. All show 0.00 pyin 80-180 Hz voicing.

## QA (preview)
- `hyperframes check` passed.
- Face audit: 214 frames, 0 with graphics on a head.
- tiktok_safe sheet: clean.
- Preview: 540x960, -14.0 LUFS, peak -2.2 dBFS.

## Final
- `UrbanRehab_MataBos_FINAL.mp4` (scratchpad/out): 1080x1920 30fps, x264 CRF 16, 21.4 s.
- Loudness -14.0 LUFS, peak -2.2 dBFS. No PREVIEW watermark.
- QA: check passed, face audit 0/214 frames, tiktok_safe sheet clean.
