# Skit "Jangan buat" (sakit betis): edit notes

Source: Drive folder 1XLZhAOaeiZJZWhjapqQBmiWD5_y8iWMU (WA0025-WA0028 plus the reference reel WA0030).
Renderer: `build.py` (HyperFrames 0.10.11). See its docstring for the transcript, faces and layout.

## Reference (WA0030, Instagram screen recording, music only)
"so what brings you in today?" / "my knee hurts" / "but only when I do this" + squat / "so don't do that" / loop.
The edit follows the same beats and pace (about 3 s a beat) and ends on the punchline so it loops on TikTok.

## Cut (14.1 s)
| film | clip | source | note |
|---|---|---|---|
| 0.00-1.65 | WA0025 | 0.45-2.10 | "Cik datang sebab sakit apa ni?" |
| 1.65-2.10 | WA0026 | 0.80-1.25 | "Calf/Betis..." |
| 2.10-4.45 | WA0026 | 1.95-4.30 | "...saya sakit" + points at the calf (jump cut over a 0.7 s pause, hidden by a punch zoom) |
| 4.45-6.23 | WA0027 | 0.62-2.40 | "Macam mana cik boleh sakit kat betis tu?" |
| 6.23-7.78 | WA0028 | 1.05-2.60 | "Bila saya buat ni je..." |
| 7.78-10.43 | WA0028 | 2.60-7.90 at 2x | hop, floor, toe-touch stretch (muted, music up, "2x LAJU" chip) |
| 10.43-11.13 | WA0027 | 2.40-3.10 | the physio's deadpan look |
| 11.13-14.13 | still | WA0027 @ 3.10 | freeze + slow zoom, stamp "JANGAN BUAT!" at 11.68 |

Cut: the click and silence at the start of WA0026, Whisper's invented "Tak / Tak payah" room tone after WA0028 2.6 s,
and the sit-up at the end of WA0028.

## Flags for the client
- WA0026: the first word sounds like "Calf" (Whisper: "Kau"). On screen it says "Betis saya sakit...".
- WA0027: "kat calf tu" (Whisper: "kau"), on screen "kat betis tu".
- WA0028: the line is unclear (Whisper: "Bilis saja, tunggu-tunggu panggil"); read as "Bila saya buat ni je".
- No clip has the "jangan buat" line, so the punchline is text (slip + stamp). If there is a recording, it can replace
  the freeze.

## Look: "Borang Penilaian Fisio"
Speech slips taped at the top (FISIO / PESAKIT typewriter tag, handwriting written on as it is spoken) and a clipboard
intake form at the bottom (ADUAN, BILA, RAWATAN rows filled in by hand; red "JANGAN BUAT!" stamp).
Fonts Patrick Hand, Courier Prime, Black Ops One. Palette paper #FBF7EC, ink #1D3FAF, stamp red #D7263D, brown #8B5A2B.

## Audio
- Voice: voice_prep to -16 LUFS per clip; WA0028 2x part muted.
- Music: "Daily Beetle" by Kevin MacLeod (incompetech.com), CC BY 4.0, from 1.0 s. 0.12 under speech (about 20 dB
  under the voice), 0.42 on the montage, 0.3 on the freeze.
- SFX: 10 cues (see sfx_sources.json).

## QA (preview)
- `hyperframes check`: 0 errors, 0 warnings.
- Face audit (`sesi-fisio-hf/face_audit.py`, selfie_multiclass): 0 of 142 frames.
- `tiktok_safe.py` sheet at 0.5 / 3.0 / 5.6 / 7.0 / 9.0 / 13.0 s: all text inside x 0.10-0.86, y 0.12-0.72.
- Preview -14.6 LUFS, peak -2.3 dBFS.

## Final (client: "Render final")
- `python build.py <proj>` (no flag), `hyperframes render -q delivery`, then
  `encode.sh raw out 1080 1920 16 -12.4` (the -2.5 dBFS limiter eats about 1.5 dB here).
- Out: UrbanRehab_JanganBuat_FINAL.mp4, 1080x1920 30 fps, 14.1 s, -13.9 LUFS, peak -2.3 dBFS.
- check 0/0; face audit 0 of 142 frames; safe sheet OK.
