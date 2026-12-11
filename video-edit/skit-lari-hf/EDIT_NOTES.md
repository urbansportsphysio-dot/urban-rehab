# Skit: "Tak siap, tak boleh balik" (HyperFrames)

**Status:** FINAL delivered (11 Dec 2026)

**QA (preview):**
- hyperframes check: 0 errors once index_clean.html is removed after the audit render.
- Face audit: **0 frames** (237 checked, end card skipped).
- tiktok_safe sheet: all text inside.

**Source (Drive 1furq8fPnx3vAZFBOwQLM_4NYSwZ_CCn3):**
- 5 takes (VID-20261210-WA0086/88/89/90/91, 1280x720 rotated, about 4 s each).
- WA0085 is the reference reel: a screen recording of Movewell "Muscle Release di Movewell: 'Ga tuntas, ga pulang'". Its structure was followed: a fixed two-line title, and a patient escaping mid-treatment further and further while the physio keeps pulling him back.

**Speech:** none. Whisper only hallucinated ("Terima kasih kerana menonton", then "Let's go" / Korean / Spanish with VAD). The takes hold grunts, table creaks and street noise only, so every word on screen is written BM.

**Length:** 1.2 s teaser + 0.9 s freeze/rewind + 18.15 s of escapes + 3.4 s end card = **23.65 s**.

## Edit (edl.json)
| Film | Clip | Beat |
|---|---|---|
| 0-1.2 | WA0091 1.3-2.5 | **HOOK** flash-forward: already on his motorbike, physio still on his calf. "DAH NAIK MOTOR PUN KENA TARIK?!" |
| 1.2-2.1 | freeze frame (WA0091 @ 2.48) | desaturate, VHS rewind lines, "◀◀ 5 MINIT SEBELUM..." |
| 2.1-5.7 | WA0086 0-3.6 | #1 Lari atas katil -> GAGAL |
| 5.7-9.0 | WA0088 0-3.3 | #2 Turun dari katil -> GAGAL |
| 9.0-12.8 | WA0089 0-3.8 | #3 Merangkak ke pintu -> GAGAL |
| 12.8-16.4 | WA0090 0-3.6 | #4 Dah sampai pintu! -> GAGAL (alert siren) |
| 16.4-20.25 | WA0091 0-3.85 | #5 Dah naik motor! -> GAGAL, then "REHAB MESTI HABIS." |
| 20.25-23.65 | end card | "Sakit otot? Kami settle sampai habis.", WhatsApp 017-800 8083, Taman Mount Austin |

Every take's tail (the physio standing up to stop the phone) is cut.

## Look: "CCTV escape footage" (new)
- **HUD:** REC dot and a running time code (it jumps forward between cameras), plus "CAM 01-05" location labels in VT323 and white corner brackets.
- **Title:** "Muscle release di Urban:" over "“Tak siap, tak boleh balik”" in Bowlby One, on a white box with a caution-tape yellow shadow.
- **Escape chips:** yellow/black caution-tape "PERCUBAAN LARI #n". Each is struck by a red rubber-stamp **GAGAL** at the pull-back.
- **Colours:** ink #0A0A0A, tape yellow #FFD60A, REC red #FF3B30.

**Placement:**
- HUD at y 292 (below the Reels/Shorts top edge) and the title at y 344-480, above every head (head tops are 480+).
- Chips and stamps go per segment in that segment's free area (SPOT in build.py).
- Lower-band items stay at x ≤ 780, y ≤ 1248.
- #2 was moved left after the audit flagged the physio's fist, which the mask misread as a head.

## Audio
- `voice_prep.sh` lifts the takes to -20 LUFS (no dialogue, so the noise floor is kept lower than speech prep would allow).
- **Music:** the client asked for background music (overriding the house "no music on skits" default). Track: Hall of the Mountain King by Kevin MacLeod (incompetech.com, CC BY 4.0), from 66 s (the building section).
  - 0.32 on the hook
  - ducked to 0.08 on the rewind
  - 0.3 under the escapes
  - 0.5 on the end card
- **SFX:**
  - swish and boing on the hook, glitch and rewind on the freeze
  - referee whistle at #1
  - beep, or an alert siren at the door, on each chip
  - punch on each GAGAL stamp, boing on the pull-back
  - impact on the punchline
- Encode: `encode.sh`, measured gain and limiter.

## Revision 1 (11 Dec 2026): "Cut video supaya baju biru tu tak tengok camera"
Every take was reviewed in 8 fps face-crop strips, and the moments where the physio in blue scrubs looks or smiles at
the camera were cut:
- #1 table (WA0086): in 0.00 -> 0.75 (looks at camera 0-0.6 s).
- #2 table edge (WA0088): in 0.00 -> 0.42.
- #3 floor (WA0089): in 0.00 -> 0.50 (three-quarter smile at camera 0.25-0.4 s; the 3.9 s smile was already outside the cut).
- #5 motorbike (WA0091): in 0.00 -> 0.50, out 3.85 -> 3.55 (turns to the camera as he stands up at 3.75 s).
- #4 door (WA0090) and the teaser (WA0091 1.3-2.5) are unchanged; he looks down the whole time.
Total now 21.2 s (was 23.65). heads.json was recomputed for the new ranges.
The HUD bar was narrowed to 660 px and the CAM labels shortened (PARKING / RAWATAN) to clear the Shorts right edge.
QA: face audit 212 frames, 0 frames with graphics on a head. tiktok_safe sheet OK. Preview -15.3 LUFS.

## Revision 2 (11 Dec 2026): "setiap scene tu takde pause, baju biru terus tekan dekat baju hitam"
Each take is trimmed to the stretch where the physio is actively pressing (checked on 10 fps contact sheets plus a
motion-energy pass). It now starts on a frame where his hands or elbow are already on the patient and cuts before he
lets go or stands up:
- #1 WA0086 1.20-3.45 (static hold and camera look cut; he stands at 3.6 s)
- #2 WA0088 0.70-3.20 (reach-in cut; elbow already on the hamstring)
- #3 WA0089 0.90-3.70 (lean-in cut)
- #4 WA0090 0.05-3.55 (he gets up at 3.7 s)
- #5 WA0091 0.60-3.50
Body is now 16.05 s and total 19.45 s. The chip now enters at seg + 0.08 s. The new `stamp_t()` lands GAGAL 0.95 s
before the cut but keeps the chip readable for at least ~1.5 s on short takes. The punch SFX follows the stamp.
QA: no frozen frames except the end card. Face audit 195 frames, 0 frames. tiktok_safe sheet OK.

## Final (11 Dec 2026)
`UrbanRehab_Skit_TakSiapTakBolehBalik_FINAL.mp4` (scratchpad out/): 1080x1920, 30 fps, x264 CRF 16, 19.48 s, 24 MB.
HyperFrames render at `-q delivery`. Encoded with `encode.sh ... 1080 1920 16 -13.0`; the limiter costs about 1.3 dB,
so it lands at -14.3 LUFS with -2.2 dBFS peak.
QA: face audit 195 frames, 0 frames with graphics on a head; tiktok_safe sheet OK; no watermark.
Caption credit: "Music: Hall of the Mountain King – Kevin MacLeod (incompetech.com), CC BY 4.0".
