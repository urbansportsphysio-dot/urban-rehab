# Fungsional: "POV: Bagitahu pesakit, senaman ni 'functional'"

Drive folder 1mf9iakgvq-dsHfkGX4VWwSLxmszL_j_X.

- **WA0079** (720x1280 rotated, 8.0 s): a patient mops the floor around cones, the "agility drill".
- **WA0080** (720x1280, 15.9 s): filmed into a wall mirror. One patient steps up onto an aerobic step and wipes the
  mirror high with two cloths, the "step-up + overhead reach". The second figure is her reflection (an earlier preview
  wrongly read it as a coach).
- **WA0081**: reference reel (Instagram screen recording, "POV: Telling my client these exercises are functional").

## Transcript
No clip has real speech. faster-whisper large-v3 only produced "Terima kasih (kerana menonton)". That text is
invented on room tone (-37 LUFS; see `words.json`). The clip audio is muted, and the video runs on music + SFX.

## Edit (14.5 s)
| Scene | Source | Rate | Film | Content |
|---|---|---|---|---|
| S1 WA0079 | 0.0-6.0 | 1.25x | 0.00-4.80 | mop slalom around the cones (hook) |
| S2 WA0080 | 2.6-11.0 | 1.25x | 4.80-11.52 | step-up 1 + overhead mirror wipe, step down, step-up 2, hand on hip + overhead wipe |
| End card | blurred step frame | | 11.52-14.52 | |

## Look: "Resit Senaman" thermal receipt (new)
- Hook, top left: "POV: Bagitahu pesakit, senaman ni 'functional'".
- The receipt prints a line on each beat (receipt-printer SFX):
  - MOP SLALOM 3 SET
  - STEP-UP 12 REP
  - OVERHEAD 2 KAIN
  - LAP CERMIN BERKILAT
  - TOTAL: KLINIK BERSIH!
  - then a red "FUNCTIONAL" rubber stamp with a cash-register ding
- End card turns the joke into the real point: "FAKTA FISIO: Senaman fungsional = gerakan harian. Kami bina program
  ikut aktiviti harian anda", then WhatsApp and brand.
- Fonts (new): Space Mono, Bricolage Grotesque.

## Faces and safe zone
Head tracks are in `track_WA00xx.json` (HeadSeg on tiles).

| Scene | Head | Placement |
|---|---|---|
| S1 | x 510-896, y 320-625 | hook on the left; receipt in the lower left (x 120-510, y 900-1150) |
| S2 | her face in the mirror x 620-880, y 283-765; her hijab (back) x 130-525, y 585-880 | receipt jumps (fade) to the top left (y 292-542) |

- A pink foam roller in S2 reads as skin to the head model, so the receipt stays off it.

## Audio
- Music: Funky Chunk (Kevin MacLeod, CC BY 4.0) at 0.8.
- 14 SFX: Sonniss whistle, receipt print, glass squeak and cash-register bell, plus house swipe, impact, whoosh and
  pop. See `sfx_sources.json`. All show 0.00 pyin 80-180 Hz voicing.

## QA (preview)
- `hyperframes check` passed.
- Face audit: 146 frames, 0 with graphics on a head.
- tiktok_safe sheet: clean.
- Preview: 540x960, -14.0 LUFS, peak -2.0 dBFS.

## Final
- `UrbanRehab_Fungsional_FINAL.mp4` (scratchpad/out): 1080x1920 30fps, x264 CRF 16, 14.55 s.
- Loudness -14.0 LUFS, peak -2.0 dBFS. No PREVIEW watermark.
- QA: check passed, face audit 0/146 frames, tiktok_safe sheet clean.

## Correction (final re-render)
WA0080 is filmed into a wall mirror, so the second figure is the patient's reflection, not a coach. The receipt line
"COACH CEKAK PINGGANG" was replaced with "LAP CERMIN BERKILAT", and the final was re-rendered. QA after the re-render:
check passed, face audit 0/146 frames, -14.0 LUFS, peak -2.0 dBFS.
