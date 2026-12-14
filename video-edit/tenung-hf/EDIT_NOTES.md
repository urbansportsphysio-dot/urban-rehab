# Skit: "POV: Bila patient tengah tunggu tapi suka tenung orang" (HyperFrames)

**Status:** FINAL rendered (14 Dec 2026) after client said "Render final". 14.3 s (11.1 s skit + 3.2 s end card). Caption + covers (3:4, 9:16) delivered: see CAPTIONS.md, thumbnail.py.

## Source (Drive folder 1bD4CNmm_sPMtuanQzgczRQpuBiiypi5k)
- **One clip,** `VID-20261214-WA0021.mp4`: 11.6 s, 720x1280, 60 fps.
- **No speech.** The audio track is digital silence (RMS 0 throughout). Whisper invents "Terima kasih kerana menonton"
  on it. The story is carried by the client's POV line, on-screen text, SFX and music.
- **Shots** (cuts found by frame difference):

| Shot | Source (s) | What happens |
|---|---|---|
| A | 0.00–3.00 | Physio (blue scrubs) typing at the counter. Eyes on the monitor until ~0.9 s, then facing camera. |
| B | 3.00–4.55 | Patient (maroon polo) on the far waiting chair, arms crossed, staring. |
| C | 4.55–6.02 | Patient one chair closer. |
| D | 6.02–7.52 | Patient closer again. |
| E | 7.52–8.97 | Patient right at the counter, hand on chin, staring. |
| F | 8.97–11.58 | Physio notices and jumps (~9.3 s), hand on chest, then an awkward smile (~9.9 s). |

## Edit
"Every time he looks back, the patient is closer": slices of A are cut between the patient shots.

| Seg | Source (s) | Film (s) | Graphics |
|---|---|---|---|
| B | 3.02–4.53 | 0.00–1.51 | Hook: POV title (bottom). Binoculars; rangefinder "JARAK 5.0 m". |
| A1 | 0.00–1.00 | 1.51–2.51 | Note "MANGSA: Fisio" (right column). |
| C | 4.57–6.00 | 2.51–3.94 | Species card "Pesakit Penenung / Patientus tenungensis". Rangefinder 3.0 m. |
| A2 | 1.00–1.90 | 3.94–4.84 | Note "Eh...?" (POV title leaves at the end). |
| D | 6.04–7.50 | 4.84–6.30 | Field note "Tak berkelip langsung!". Rangefinder 1.2 m, amber. |
| A3 | 2.15–2.95 | 6.30–7.10 | Note "Jangan toleh...". |
| E | 7.54–8.95 | 7.10–8.51 | Rangefinder 0.3 m, red. "⚠ TERLALU DEKAT!" blinks, red pulse, shake. Braam, heartbeat, fast beeps. |
| F | 8.99–11.55 | 8.51–11.07 | Zoom punch and "TERKEJUT!" stamp at the jump. Bubble: FISIO "Encik... giliran lambat lagi ye". |
| End | card | 11.07–14.27 | Field-guide page: "NOTA LAPANGAN / Tunggu giliran? / Relaks je, tak payah tenung / Fisio kami layan dengan senyuman", logo, WhatsApp, location. |

## Look: "Dokumentari Hidupan Liar" (wildlife documentary), new
- **Binoculars:** the patient shots are seen through a double-circle mask with a khaki ring and orange reticle ticks.
  Every circle pair encloses the head box from `track_WA0021.json`.
- **Rangefinder HUD:** at the top, y 294–430: "TEROPONG · ZOOM", then JARAK in IBM Plex Mono, then a 10-segment bar
  that goes green → amber → red.
- **Notes:** paper sticky notes in Kalam with an orange edge.
- **Titles:** DM Serif Display on jungle-green panels with a khaki border.
- **Palette:** jungle #0E2418, moss #2F5D3A, khaki #D8C79E, paper #F4ECD6, safari orange #F07F2B, alert red #E5383B.
- **Fonts:** DM Serif Display, IBM Plex Mono, Kalam (none used before).
- **Safe zone:** the HyperFrames TikTok/IG/Shorts zone. Top text starts at y >= 294. Anything below y 840 is kept within
  x <= 780 (the TikTok rail), and nothing goes below y 1248.

## Audio
- **Music:** "Investigations" by Kevin MacLeod (incompetech.com), CC BY 4.0. **Credit it in the caption.**
  - 0.5 normally.
  - 0.18 under the E braam and heartbeat.
  - 0.62 on the end card.
- **Original audio:** silent, so the video tracks are muted.
- **SFX:** premium Sonniss GDC picks (`sfx_sources.json`), trimmed and normalised to -3 dBFS.

  | SFX | Source | Where |
  |---|---|---|
  | UI zoom + phoropter lens clicks | CB Sounddesign; SHhh! Listen | binocular focus |
  | Keyboard typing | Wav Junction Office | A slices |
  | Ballpoint pen | CB Sound Design Pencils | species card / end card |
  | Braam + horror stinger | Federico Soler; Marek Klemczak | E |
  | Heartbeat | Sound Spark Forge | E |
  | toon hit + whistle down | 3maze; SmartSoundFX | the jump |

  - Rangefinder beeps speed up: 1 → 2 → 4 → 10.
  - pyin check: none of the new SFX carries a sustained voiced tone in the 80–180 Hz speech range (the boing lesson
    from bangun-pagi).

## Commands
```
python ../skit-terserempak-hf/track.py WA0021.mp4 selfie_multiclass.tflite track_WA0021.json 0.1
python build.py <hf_proj> --preview     # no flag for final; --clean for the audit render
npx hyperframes@0.10.11 render -q draft -o prev.mp4 ; ... -c index_clean.html -o clean.mp4 ; rm index_clean.html
python ../sesi-fisio-hf/face_audit.py prev.mp4 clean.mp4 selfie_multiclass.tflite out --skip 11.07-14.3
python ../tiktok_safe.py prev.mp4 sheet.png 0.8 2.0 3.0 4.3 5.6 6.7 7.6 8.95 10.3 12.5
```

## QA (preview)
- `hyperframes check`: 0 errors. What is left:
  - container_overflow from the end-card topo lines and the binocular reticle
  - a text_over_face note at 0.8 s, which is a printed face on the clinic banner, not a person
- Face audit: **0 frames** (143 checked, end card skipped).
- Safe-zone sheet: clean.
- Loudness: -14.6 LUFS, peak -2.2 dBFS.

## QA (final)
- `UrbanRehab_TenungOrang_FINAL.mp4`: 1080x1920 30fps h264 CRF 16 + AAC, 14.31 s, -14.6 LUFS, peak -2.2 dBFS.
- `hyperframes check`: 0 errors, 0 warnings.
- Face audit vs clean pass (end card 11.07-14.4 skipped): 143 frames checked, **0 frames** with graphics on a head.
- `tiktok_safe.py` sheet at 0.6/2.0/3.0/4.3/5.5/6.6/7.8/9.0/10.2/12.0/13.5 s: nothing readable in the red zones.
