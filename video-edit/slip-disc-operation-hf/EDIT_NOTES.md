# "Slip disc tak semestinya operation" (HyperFrames), edit notes

**Status:** PREVIEW sent (16 Dec 2026). FINAL rendered after the client said "Render final" (no changes from the preview).

## Source (Drive folder 1SKXck4SDFpj2UnvYZ-w1CPSKEXSVwTCj)
Three clips of the physio (blue scrubs, hijab) in the clinic gym. WA0021 and WA0023 are 720x1280 with -90° rotation;
WA0022 is 720x1280 upright. Proxies are 1080x1920 (lanczos + unsharp), voice levelled to -13 LUFS.

Transcript (faster-whisper large-v3; to confirm with the client):
- WA0021: "[Bila… false start, cut] Bila dengar **slip disc**, terus terbayang bilik operation."
  - Without a prompt Whisper heard "sound like this" (p 0.05-0.6). With a "slip disc" prompt it heard "slip disc"
    (p 0.03-0.5). The topic of the other two clips makes "slip disc" almost certain.
- WA0022: "Ramai yang cakap slip disc (Whisper 'selixis') perlukan operation, tapi tak semestinya. Kita akan check you
  guys punya condition. Kalau tak ada simptom yang red flag perlukan operation, then kita tak akan buat operation lah. So
  kita akan buat rawatan. Tapi kalau ada simptom yang red flag, kita akan refer kepada doktor."
- WA0023: "[Okay?] Kalau you guys ada tahu siapa-siapa yang perlukan rawatan untuk slip disc ataupun spine punya
  problem, boleh sahaja datang dekat kita punya center, and then contact kita, boleh tekan link dekat bio."

## Edit (30.8 s)
| Film | Piece | Clip | Source | Note |
|---|---|---|---|---|
| 0.00-2.85 | HK | WA0021 | 3.30-6.15 | false start "Bila" (1.55 s) + 1.5 s pause cut |
| 2.85-5.15 | A | WA0022 | 1.00-3.30 | |
| 5.15-7.91 | B | WA0022 | 3.60-6.36 | jump cut, 0.4 s pause |
| 7.91-12.06 | C | WA0022 | 6.62-10.77 | jump cut |
| 12.06-16.82 | D | WA0022 | 11.12-15.88 | jump cut |
| 16.82-22.14 | E | WA0023 | 0.90-6.22 | |
| 22.14-24.78 | F | WA0023 | 6.53-9.17 | jump cut |
| 24.78-27.20 | G | WA0023 | 9.43-11.85 | jump cut |
| 27.20-30.80 | end card | | | |

- Jump cuts alternate a 1.0 / 1.08 punch-in with a slow drift, with the origin on the top of the head.
- Between clips: a zoom-blur transition on the video layer.

## Look: "Papan Neon" (neon signs), new
- **Hook:**
  - "Bila dengar…" on a plate
  - a "SLIP DISC" pink neon board with a spine whose middle disc slips out
  - the red "BILIK OPERATION" sign flickers on at "bilik operation"
- **WA0022: decision board.**
  - "MITOS | OPERATION?" (red neon), stamped "TAK SEMESTINYA!" (green) as the red sign switches off
  - "1 Check kondisi dulu"
  - left box "Tiada 🚩 red flag": "✕ operation" (struck), then "✓ RAWATAN FISIO" (green neon)
  - right box "Ada 🚩 red flag": "→ REFER DOKTOR" (red neon)
- **WA0023:** "Kenal sesiapa ada SLIP DISC atau masalah spine?" plus three neon buttons that light as each is said:
  DATANG ke center / CONTACT kita / LINK di bio.
- **Captions:** Outfit 700 38px on a dark plate with a pink underline.
  - WA0022: above the head (y 684)
  - WA0023: under the chin (y 1100)
- **End card:** "SLIP DISC / ≠ OPERATION" neon, "Check dulu dengan fisio.", brand pill, WhatsApp pill, location.
- Palette: wall #101114, pink #FF2E88, red #FF3B3B, green #3DFF9A. Fonts (new): Monoton, Outfit.

Mine, to confirm with the client: "MITOS" tag, "Check kondisi dulu", "Check dulu dengan fisio." and the end-card line
"SLIP DISC ≠ OPERATION".

## Audio
- Music: "Bright Wish" by Kevin MacLeod (incompetech.com), CC BY 4.0, from 0 s.
  - 0.06 under the voice
  - 0.8 on the end card
- 21 SFX cues, quiet (0.10-0.30). See `sfx_sources.json` (new Sonniss: light switch, monitor beep, scalpel).

## QA (preview)
- HyperFrames check: passed, 0 errors, 0 warnings.
- Face audit (selfie_multiclass, full film): 0 of 308 frames.
- Safe-zone sheet: all text in y 288-1248, x 120-888 (x ≤ 780 below y 840).
- Loudness -14.0 LUFS, peak -2.4 dBFS (voice part -13.6, end card -19.6).

## QA (final)
- `UrbanRehab_SlipDisc_FINAL.mp4`: 1080x1920 30 fps, 30.8 s, x264 CRF 16 (render -q delivery, then encode.sh).
- HyperFrames check: passed.
- Loudness -14.0 LUFS, peak -2.4 dBFS.
- Face audit: 0 of 308 frames.
- Safe-zone sheet: clean.
