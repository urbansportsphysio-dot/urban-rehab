# Reel: "5 rawatan fisio untuk ACL" (HyperFrames)

**Status:** FINAL delivered (10 Dec 2026): UrbanRehab_ACL_Rawatan_FINAL.mp4, 1080x1920 30fps, x264 CRF 16, 59.4 s, -14.5 LUFS, peak -2.2 dBFS. Preview approved with "Render final".
**QA (final):** face audit **0 frames** (594 checked, end card skipped) · tiktok_safe sheet: all text inside, no watermark.
**QA (preview):** hyperframes check 0 errors (only caption line_unread + file-size warnings) · face audit **0 frames** (594 checked, end card skipped; the logo hides 21.3-25.9 s while he leans into the top-left corner) · tiktok_safe sheet: all text inside.
**Source (Drive 1tM4Uj58-12XI3cqUjtfEJes7dxlG5bus):** 7 takes (VID-20261210-WA0067..0073). No reference reel this time, so the
structure is our own. WA0067-70/72/73 are stored rotated (1280x720, -90°); WA0071 is 720x1280.
**Length:** 55.8 s of speech and demo plus a 3.6 s end card = **59.4 s**. Language BM.

## Edit (edl.json -> split_pauses.py -> snap_edl.py -> edl_snapped.json, then hand fixes)
| Film | Clip | Line | Decision |
|---|---|---|---|
| 0:00-6.7 | WA0073 | "Kalau anda ada kena ACL, [mana] nak tahu cara rawatan apa yang kita buat untuk pulihkan pesakit kena ACL ni, boleh tengok video ni sampai habis." | **HOOK**. "So anda yang tengah tengok video ni" and "and then macam" cut. The first 1.2 s show the WA0071 jump (muted b-roll) under the voice as a teaser |
| 6.7-13.6 | WA0067 | FASA 1: ultrasound, kurangkan inflammation, repair soft tissue injury dalam lutut | "Okay" cut |
| 13.6-21.3 | WA0068 | FASA 2: electrical stimulation atau TENS, kurangkan sakit, improve blood circulation | 0.9 s of dead air at the start cut |
| 21.3-30.1 | WA0069 | FASA 3: manual therapy, kurangkan ketegangan otot, tekan untuk release muscle yang tight | |
| 30.1-38.9 | WA0070 | FASA 4: bila sakit dah kurang, ajar exercise untuk strengthen balik muscle; contoh angkat kaki | 1.2 s of the leg-raise demo kept; "patah/turun balik" cut |
| 38.9-48.1 | WA0071 | FASA 5: bila sakit makin kurang dan strength makin meningkat, ajar exercise lebih intense. Contohnya macam ni. | 5 s of silent walk-in cut; 3.75 s of the jump demo kept (LEVEL UP) |
| 48.1-55.8 | WA0072 | CTA: kecederaan ACL, tekan link dekat bio untuk buat appointment; follow untuk tips ACL | "kita tunjukkan" kept in the audio, not in captions |

Pauses over 0.30 s tightened. Cuts snapped to the quietest 20 ms; four cuts moved by hand after an envelope check
(WA0073 3.68 / 4.42, WA0068 0.86, WA0071 6.32).

## Captions
`film_tx.py` transcribes the **edited** audio (film time). `FIX` in build.py corrects Whisper, checked against two per-clip
passes (one with an ACL-treatment prompt):
- rasang -> **ultrasound**, eletikal -> **electrical**, test -> **TENS**, manioterapi -> **manual therapy**
- butut -> **lutut**, empat -> **tight**, fascia -> **pesakit**, functionnya -> **fungsinya**, bernarik -> **menarik**

**Flag to the client:**
- WA0070 "kita akan **ajar** exercise" (Whisper heard "ajak Aisyah"/"ajak exercise").
- WA0070 "angkat kaki lebih daripada **kon** ni" (Whisper: "pukul").
- WA0071 "strength dah makin **meningkat**" (Whisper: "meter"), "**ajar** exercise lebih intense" (Whisper: "ayat").
- WA0072 "tekan **link** dekat bio **untuk buat** appointment" (one pass heard "tekan ni dekat bio and enable appointment").
- WA0073 "[mana] nak tahu": the cut lands right after "macam"; "mana" is soft.

Captions: Barlow Condensed 800 italic caps with a navy outline; the active word gets a volt box. Keywords: treatments
and strength in volt, ACL / sakit / tight in orange, CTA words in sky.

## Look: "Recovery Roadmap" sports-broadcast HUD (new)
- Navy slanted parallelogram cards, volt lime #C8FF2E, orange #FF6A2B (pain), sky #5CC8FF (CTA).
- Barlow Condensed 900 italic (numbers, titles) and Barlow 800/600 (UI), local woff2 files from @fontsource.
- Each step is a **FASA 0x/5** card: a giant italic number, a 5-segment progress track and benefit ticks timed to the words.
- **RECOVERY METER**: SAKIT 80 -> 50 -> 15 % and KEKUATAN 20 -> 45 -> 85 %, moving on "sakit dah kurang" and
  "strength dah makin meningkat".
- Diagonal volt and white slash between steps.

| Film | Graphic |
|---|---|
| 0-1.2 | jump b-roll + KENA / ACL? slam on the free wall area |
| 1.2-6.7 | "5 RAWATAN FISIO / untuk pulihkan ACL", 5 step-icon chips, then TENGOK SAMPAI HABIS ↓ |
| 6.7-38.9 | FASA 1-5 cards (ultrasound, TENS, manual therapy, strengthening + meter, latihan intense + meter) |
| 44.3-48.1 | LEVEL UP! + "Dari sakit → kuat balik" over the jump |
| 48.1-55.8 | KECEDERAAN ACL? chip, LINK DI BIO → appointment button with a tap, follow card FOLLOW -> DONE |
| 55.8-59.4 | end card: logo, "Pulih ACL, step by step.", WhatsApp 017-800 8083, Taman Mount Austin |

**Placement:** every text block clears the HyperFrames TikTok, Reels and Shorts safe areas:
- y 240-1248.
- Below y 840, x ≤ 780: lower-band cards and captions are 652 px wide at x 124, captions centred on x 450.
- Upper band: the house zone x 0.10-0.86.

**Heads:** graphics sit outside each segment's head box (heads.json). For the jump demo, the union head mask showed the
wall between the two people (x 340-830) stays free, so KENA ACL? and LEVEL UP go there.

## Audio
- `voice_prep.sh` lifts every proxy to -16 LUFS (the takes were -31 to -36 LUFS).
- Music: Inspired by Kevin MacLeod (incompetech.com, CC BY 4.0):
  - 0.17 under the voice
  - 0.4-0.45 during the two silent demos
  - 0.7 on the end card
- SFX, sports flavour:
  - referee whistle and punch on the hook
  - punch on each FASA number, whoosh on each slash
  - scanner on ultrasound, electric glitch on TENS
  - confirm ticks on benefits, data ticks on the meters
  - riser, boom and "granted" on LEVEL UP
  - click on the bio tap, ping on follow
- `encode.sh`: measured gain to -14.2 LUFS, then alimiter.
