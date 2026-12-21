# "Lutut tiba-tiba terlock? Apa nak buat?" (Amirul): edit notes

**Status:** FINAL rendered after the client said "Render final" (no changes from preview v1): `UrbanRehab_LututLock_FINAL.mp4`,
1080x1920, 30 fps, 24.0 s, HyperFrames `-q delivery` then x264 CRF 16. Loudness -14.3 LUFS, peak -1.9 dBFS. No watermark
(`id="wm"` count 0). The render is in the scratchpad, not in git.
Final QA: face audit **0 / 204 frames** (full vs clean delivery render) and a clean TikTok safe sheet.
The unsure words (below) were not corrected by the client, so the captions stay as in the preview.

**Source:** Drive folder `1BmSX6f6crEd7QSD2zK1i_Zz3Ss-MHGPq` ("Lutut lock"), clips WA0076 / 78 / 79 / 81.
- 720x1280 with -90 rotation, 30 fps.
- Proxies are 1080x1920 (lanczos + light unsharp).
- Voice prep is `acl-rawatan-hf/voice_prep.sh`: high-pass, denoise, compression, loudnorm to -16 LUFS.
- The full transcript and the unsure words are in the `build.py` docstring. Word timestamps are in `words.json`
  (pieces transcribed on their own; `_p` = with a short prompt).

## Cut (20.4 s + 3.6 s end card)
| Piece | Clip | Source | Line |
|---|---|---|---|
| B | WA0076 | 4.08-9.02 | Kalau tiba-tiba anda main bola ke ... lutut ni terlock sendiri. So apa yang anda kena buat? (hook) |
| C | WA0081 | 1.08-5.07 | So kalau tiba-tiba jadi macam ni, tolong jangan paksa lutut tu untuk bagi tegak balik. |
| E | WA0078 | 2.92-7.44 | Terus pergi periksa dengan fisioterapi segera. So, kita boleh assess, tengok ada bengkak, sakit. |
| F | WA0078 | 7.84-9.50 | Lepas tu kita boleh bantu untuk dapatkan rawatan. |
| G | WA0079 | 0.50-5.76 | So kalau ada masalah ni, boleh tekan link dekat bio ... video yang lebih menarik. |

**Cut out:**
- WA0076's first sentence, "Kalau tiba-tiba anda bersukan ke, tiba-tiba anda jatuh". The next sentence repeats the same
  "kalau tiba-tiba anda ..." frame and holds the hook.
- WA0078's false start "Kalau jadi macam ni, jangan-", and the retake's own "Kalau jadi macam ni," (WA0081 has just said it).
- A 0.4 s pause before "Lepas tu".
- All silent heads and tails.

Every piece was checked by transcribing it on its own (`cutcheck_ms.py`): all words are whole.

**Unsure words (flag to the client):**
- WA0081 "jangan paksa **lutut** tu". Whisper heard "penduduk tu", or "anda punya lutut tu" with a prompt.
- WA0078 "kita boleh **assess**". Whisper heard "excite dia" / "asal daripada Malaysia".
- WA0079 "boleh follow juga, kita **(punya account?)** untuk ada banyak **video**". Whisper heard "perkenalkan" and
  "tale". The caption skips the unclear part.

## Look: "Mangga Kunci" (padlock), new
- **Fonts:** Gabarito and Schibsted Grotesk. Neither was used before.
- **Palette:** steel, brass, red, green.
- **Graphics:**
  - Topic pill "LUTUT TERLOCK?" next to the logo. Its padlock locks on "terlock" and unlocks (green) on "rawatan".
  - Hook card: MAIN BOLA and TURUN TANGGA chips, then the padlock snaps shut and a TERLOCK! stamp lands, then "SO, APA NAK BUAT?".
  - "JANGAN PAKSA!" card: a bent-leg diagram with a padlock on the knee. The shin tries to straighten, jams, and a red X stamps over it.
  - A key, "TERUS PERIKSA DENGAN FISIO", and a SEGERA stopwatch.
  - "KITA ASSESS DULU": a magnifier and a BENGKAK? / SAKIT? checklist.
  - "KITA BANTU UNLOCK ✓ RAWATAN".
  - "TEKAN LINK DI BIO" button, + FOLLOW → FOLLOWING, and LAGI BANYAK VIDEO.
- **End card:** a green open padlock, "LUTUT TERLOCK? JANGAN PAKSA. JUMPA FISIO ✓", brand, WhatsApp, and location.
- **Transitions:** at each clip change, a combination-dial turn (±9°, blur, 0.2 s) with a latch click.
- **Music:** "Feelin Good" (Kevin MacLeod, CC BY 4.0) at 0.2 under the voice (about 16 dB below it), and 0.85 on the end card.
- **SFX:** 30 cues. The Sonniss GDC premium picks are listed in `sfx_sources.json`.

## Layout
- **Head:** the head-mask union (`head_union.py`) is x 304-750, y 413-869.
- **Logo and topic pill:** y 238-302.
- **Cards:** y 905-1175, x 128-772.
- **Captions:** y 1196-1330.
- Punch-ins are at most 1.08, centred on (545, 640).

## Checks (preview)
- **HyperFrames check:** 0 errors. The warnings are only its own safe-zone hints for the caption band, which sits inside the
  house zone y ≤ 0.72.
- **Face audit** (`sesi-fisio-hf/face_audit.py`, full render vs clean render, every 3rd frame, end card skipped):
  **0 / 204 frames**.
- **TikTok safe sheet** (`tiktok_safe.py`): all text is inside. Only the PREVIEW watermark is in the red zone.
