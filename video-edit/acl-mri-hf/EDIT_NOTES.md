# Reel: "Suspek ACL? Perlu MRI / X-ray dulu?" (HyperFrames)

**Status:** FINAL delivered (10 Dec 2026): UrbanRehab_ACL_MRI_XRay_FINAL.mp4, 1080x1920 30fps, x264 CRF 16, 57.2 s, -14.6 LUFS, peak -1.8 dBFS. Preview approved with "Render final" (lower-third kept as "Fisioterapis", no name given).
**Caption + covers delivered** (10 Dec 2026): see `CAPTIONS.md`. Covers 1080x1440 and 1080x1920 from `thumbnail.py` (WA0043 @ 0.533 s, smiling frame), head overlap 0 px.
**QA (final):** hyperframes check 0 errors · face audit **0 frames** (573 checked, end card skipped) · tiktok_safe sheet: all text inside · voice -16 LUFS in the mix.
**Source (Drive 1AuW418OruD6TE3Ju4OBQIlUcUtyK8O-_):** 6 takes of the physio (VID-20261210-WA0039..0044) and 1 reference reel
(WA0045, an orthopaedic surgeon's "X-ray vs CT scan vs MRI" explainer, screen recording, used only for structure).
**Length:** 53.6 s of speech plus a 3.6 s end card = **57.2 s**. Language BM.

## Edit (edl.json -> split_pauses.py -> snap_edl.py -> edl_snapped.json)
| Film | Clip | Line | Decision |
|---|---|---|---|
| 0:00-6.3 | WA0039 | "Kalau anda suspek kena ACL, so perlukah anda buat MRI ataupun X-ray sebelum start untuk buat rehab dulu?" | **HOOK** |
| 6.3-18.8 | WA0040 | "Tak semestinya, sebenarnya kita boleh assess... teruk mana kecederaan ACL tu, grade 1 ke grade 2 ke ataupun grade 3. Kena check muscle strength, kena check pain scale ataupun ada swelling ataupun tidak." | 3rd take used (two false starts dropped), "macam tu" dropped |
| 18.8-27.8 | WA0043 | "Tapi bila kita dah assess... ACL tu dah full tear, barulah kita akan refer anda pergi jumpa doktor untuk buat MRI ataupun X-ray." | clearer than WA0042 (formal retake) |
| 27.8-38.8 | WA0041 | "Kalau MRI ni kita boleh tengok anda punya ligament tu koyak banyak mana, and then teruk mana ACL tu koyak, ataupun ada meniscus sekali ke. Tapi untuk X-ray kita just boleh tengok anda punya tulang, sama ada ada fracture ataupun tak ada." | 3 false starts dropped, repeated "untuk MRI atau X-ray" dropped |
| 38.8-53.6 | WA0044 | CTA: "...boleh datang dulu untuk booking appointment. So tak perlu ke MRI... Kita boleh assess... tekan dekat bio... follow..." | "dekat tepi tempat" cut (unclear, flagged) |

Pauses over 0.30 s tightened. Cuts snapped to the quietest 20 ms. Two micro-splits inside phrases were merged back, plus one
in WA0041 15.8-16.1 (soft "pun-" of "punya").

## Captions
`film_tx.py` transcribes the **edited** audio (film time), so words never fall into removed pauses. `FIX` in build.py
corrects the remaining Whisper errors, checked against the per-clip passes:
- access -> **assess**
- "ke" / "grade 3 ke" -> **kena check**
- dapat -> **datang**
- perlukan -> **perlu ke**
- anda -> **nak** (booking)
- dropped extras "lah", "ni"

Per-clip Whisper also misheard NCL/SCL/SEL as **ACL**, NIS as **meniscus**, and "full tech" as **full tear**.

**Flag to the client:**
- WA0044 4.2 s "dekat tepi tempat" (cut).
- WA0043 "anda punya condition" (could be "kondisi").
- The physio's name for the lower-third (now just "Fisioterapis").

Captions: dark pill, Outfit 800 54 px, keyword colours like the reference:
- ACL / koyak / full tear: coral
- MRI / ligament / meniscus: teal
- X-ray / tulang / fracture / grade: amber
- assess / muscle / pain / swelling: blue

## Look: "radiology viewer" (new)
- Graphite panels with teal corner brackets (PACS screen), Outfit 800/900 and Space Mono labels.
- Stylised SVG knee scans in `knees.py`: an X-ray AP view and an MRI sagittal view with ACL, tear and meniscus highlights.
- Scan-line sweeps on the images and at each section change.

| Film | Graphic (reference equivalent) |
|---|---|
| 0-6.3 | chip SUSPEK KECEDERAAN ACL? · title MRI / X-RAY · MRI and X-RAY scan tiles beside the head · lower-third "Fisioterapis / Urban Sports & Rehab Centre" · "perlu buat dulu sebelum rehab?" |
| 6.3-14.4 | "perlu MRI / X-ray dulu?" struck out -> TAK SEMESTINYA -> FISIO · ASSESS panel: GRED 1 regang / 2 koyak separa / 3 putus, lit on each word, severity bar |
| 14.4-18.8 | "3 PERKARA FISIO CHECK" numbered card (01 kekuatan otot, 02 skala sakit, 03 bengkak), ticks on each word |
| 18.8-27.8 | BILA PERLU RUJUK? flow: Assessment fisio -> ACL full tear? (alarm) -> Rujuk doktor -> MRI / X-RAY chips |
| 27.8-34.6 | **01 · MRI** panel: knee MRI + TISU LEMBUT checklist (ligamen koyak, teruk mana ACL koyak + tear highlight, meniskus) · SANGAT JELAS DI MRI |
| 34.6-38.8 | **02 · X-RAY** panel: knee X-ray + TULANG · tulang patah? ✓ · ligamen & meniskus ✗ TAK NAMPAK DI X-RAY |
| 38.8-44.3 | LANGKAH PERTAMA: Suspek ACL? / Datang assessment fisio dulu / BOOKING APPOINTMENT |
| 44.3-48.2 | RINGKASAN + SCREENSHOT NI table (FISIO / MRI / X-RAY), camera flash, MRI and X-ray columns stamped TAK PERLU DULU, FISIO glows on "assess" |
| 48.2-53.6 | BOOKING -> LINK DI BIO button + tap, follow card FOLLOW -> FOLLOWING |
| 53.6-57.2 | end card: logo, "Sakit lutut? Assess dulu, scan bila perlu.", WhatsApp 017-800 8083, Taman Mount Austin |

Placement:
- Panels sit at y 318+ under the logo, above each segment's head box (heads.json).
- Captions sit at y 1160 with centre x 450, inside the HyperFrames TikTok/Reels/Shorts clear bands (bottom 1248; x ≤ 780 below y 840) and the house zone.

## Audio
- The phone takes are recorded very quiet (-37 to -39 LUFS), so the first mix buried the voice. `voice_prep.sh` lifts each
  proxy's voice to -16 LUFS before the render: high-pass 80 Hz, light FFT denoise, gentle compression, 2-pass loudnorm.
  This also balances the takes.
- Music: Dreamer by Kevin MacLeod (incompetech.com, CC BY 4.0) at 0.2 under the voice, 0.7 on the end card.
- SFX: Sonniss GDC bundles (sfx_sources.json), plus the house set:
  - scanner sweep on the scan images
  - high-tech beeps
  - hologram ping
  - data counter
  - confirm ticks
  - retro alarm on "full tear"
  - camera shutter on "SCREENSHOT NI"
  - glitch whoosh on the panel swap
  - pops, swipes, click and whooshes

## Files
build.py, knees.py, film_tx.py, head_track.py, split_pauses.py, snap_edl.py, edl*.json, heads*.json, words.json, film_words.json, sfx_sources.json.
