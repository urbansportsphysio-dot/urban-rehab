# "Kenapa betis selalu sakit / cramp bila berlari?" (HyperFrames), edit notes

**Status:** PREVIEW v2 sent (15 Dec 2026), after the client asked for "kurangkan sound effects dan kuatkan suara". FINAL rendered after the client said "Render final" (no changes from preview v2).
Caption + covers (3:4, 9:16) delivered: see CAPTIONS.md, thumbnail.py.

**v2 changes:**
- SFX cut from 49 to 20 cues (key moments only) at lower levels.
- Voice proxies +3 dB (WA0011-14 now about -13 LUFS, limiter at -1 dB).
- Music under the voice 0.075 → 0.05, on the demos 0.3 → 0.25.
- Result in the preview: voice parts -13.2..-13.6 LUFS (was -14.3), demo parts -16.8 (was -13.5), overall -14.0.

## Source (Drive folder 1P-vpbfB5MVbY5oODgnknmCD9BkiT-Nvy)
All clips are 720x1280 30 fps with -90° rotation. Proxies are 1080x1920 (lanczos + unsharp). The talk clips are levelled
to -16 LUFS (`../bangun-pagi-hf/voice_prep.sh`).

| Clip | Content | Audio |
|---|---|---|
| WA0008 | a runner runs down the corridor, grabs his calf, bends over, then stands up laughing | room tone ("Okey" / "Terima kasih" invented) |
| WA0009 | calf raise on both feet, from behind (2 reps) | room tone ("Terima kasih kerana menonton" invented) |
| WA0010 | single-leg calf raise, from behind (3 reps) | room tone (same) |
| WA0011 | physio: the question | speech |
| WA0012 | physio: causes ("sebenarnya mungkin sebabkan kita punya muscle ni" said twice) | speech |
| WA0013 | physio: "cuba 2 exercise" + "datang dapatkan rawatan" | speech |
| WA0014 | physio: follow CTA (said twice) | speech |

Transcript (faster-whisper large-v3, `words.json`; unsure words to confirm with the client):
- WA0011: "Perasan tak kenapa kita punya **betis** ni selalu sakit ataupun selalu **cramp** bila kita berlari?"
  - Whisper heard "betul" (p 0.5) and "climb" / "clamp" (p 0.1-0.2).
- WA0012: "Sebenarnya mungkin sebabkan kita punya muscle ni kurang kuat, kita punya recovery tak cukup, ataupun intensiti
  latihan tu terlalu tinggi."
- WA0013: "So, kalau anda ada sakit betis, boleh cuba dua **exercise** ni untuk kuatkan anda punya betis. Kalau ada sakit
  juga, boleh datang **dekat depan(?)** untuk dapatkan rawatan."
  - Whisper heard "aksan" / "aisa" (p 0.2-0.4); with a prompt it gave "exercise" (p 0.01).
  - "dekat depan" (p 0.55-0.76) is unclear, so the caption leaves it out: "boleh datang untuk dapatkan rawatan".
- WA0014: "So kalau nak lebih banyak tips lebih menarik tentang sakit betis boleh follow kita punya account dulu."

## Edit (36.5 s)
| Film | Seg | Clip | Source | Note |
|---|---|---|---|---|
| 0.00-4.30 | hook | WA0008 | 2.00-6.30 | runner + WA0011 0.70-4.68 as voice-over; "sakit" lands on the calf grab (1.84) |
| 4.30-10.50 | causes | WA0012 | 4.10-10.30 | first take of "sebenarnya mungkin..." cut |
| 10.50-14.26 | plan | WA0013 | 0.74-4.50 | |
| 14.26-19.06 | exercise 1 | WA0009 | 0.60-5.40 | reps counted at 14.91, 17.91 |
| 19.06-26.36 | exercise 2 | WA0010 | 1.20-8.50 | reps counted at 19.86, 22.86, 25.86 |
| 26.36-29.00 | advice | WA0013 | 4.78-7.42 | |
| 29.00-33.30 | follow | WA0014 | 0.58-4.88 | first (cleaner) take; the repeat with a pause is cut |
| 33.30-36.50 | end card | | | |

The WA0011 talking shot is not shown: its question plays over the runner as the hook. The runner laughing (WA0008
from 6.5 s) is cut.

## Look: "Jam Larian" (GPS running watch / run tracker), new
- **Hook:** a live run strip (distance ticking, pace 5'12"/km, heart 152) flips to an orange "CRAMP! BETIS ♥178" alert
  at the grab. Strip shake, red edge vignette and a frame shake.
  - The question builds word by word: "Perasan tak kenapa… / betis selalu / [SAKIT] [CRAMP?] / bila berlari?"
- **Causes:** "PUNCA BETIS SAKIT" plus three "LAP" split tiles that unlock as each is said (Otot kurang kuat / Recovery
  tak cukup / Intensiti tinggi).
- **Plan:** a workout card, "Sesi baru · 2 latihan / Kuatkan betis", with 01 / 02 rows.
- **Exercises:** a watch workout screen.
  - "LATIHAN 1/2 · Calf raise", running timer, and a rep ring that fills on each heel raise.
  - Chips: "Naik & turun perlahan" and "3 set × 15".
  - A dotted "OTOT BETIS" pointer with pulsing dots on the calf.
- **Advice:** a notification, "Masih sakit? Dapatkan rawatan fisio".
- **Follow:** a profile card whose button is tapped on "follow" and flips to FOLLOWING.
- **Captions:** Lexend 700 42px on dark glass with a volt underline, keywords in volt, in the lower band (y 1096+,
  x 120-780).
- **End card:** activity rings closing with a tick.
  - "LATIHAN SELESAI · 2/2"
  - "Kuatkan betis, / terus berlari!"
  - brand pill, WhatsApp pill, location
- Palette: watch black #0B0E14, volt #C6FF00, race orange #FF5B14, cyan #22D3EE.
- Fonts (new): Chakra Petch, Lexend.

Mine, to confirm with the client:
- "3 set × 15 ulangan" (both exercises)
- the strip numbers (2.4 km, 5'12"/km, 152 → 178 bpm)
- the advice notification text

## Audio
- Music: "Volatile Reaction" by Kevin MacLeod (incompetech.com), CC BY 4.0, from 28.0 s.
  - 0.05 under the voice
  - 0.25 on the demos
  - 0.42 on the end card
- 20 SFX cues (`sfx_sources.json`), new ones from Sonniss GDC. All were pyin-checked.

## QA (preview)
- HyperFrames check: 0 errors, 0 warnings.
- Face audit (selfie_multiclass, film 0-33.3 s): 0 of 365 frames.
- Safe-zone sheet: all text in y 288-1248, x 120-888 (x ≤ 780 below y 840).
- Preview v2: 540x960, -14.0 LUFS (voice parts -13.2..-13.6), peak -1.7 dBFS. Face audit re-run: 0 of 365 frames.

## Final
`python3 build.py <proj>` → `render -q delivery` → `../bangun-pagi-hf/encode.sh raw out 1080 1920 16 -13.7`, then the face
audit with `--skip 33.3-36.6`.
- UrbanRehab_SakitBetis_FINAL.mp4: 1080x1920 30 fps, 36.5 s, -14.0 LUFS, peak -1.7 dBFS.
- HyperFrames check 0 errors / 0 warnings; face audit 0 of 365 frames; safe-zone sheet OK.
