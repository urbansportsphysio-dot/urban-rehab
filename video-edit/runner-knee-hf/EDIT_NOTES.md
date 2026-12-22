# "Runner's knee" (Amirul): edit notes

**Status:** FINAL rendered 22 Dec 2026: `UrbanRehab_RunnerKnee_FINAL.mp4`, 1080x1920 30 fps, x264 CRF 16, 40.3 s,
-14.2 LUFS, peak -1.8 dBFS (scratchpad). The final passed the face audit (0/367 frames), the model audit (0/307) and the safe sheet.
Earlier: PREVIEW v2 sent (22 Dec 2026), after the client's note on v1: "Graphic dan wording tu halang model lutut tu, ubah dia".
v2 file: `UrbanRehab_RunnerKnee_PREVIEW_v2.mp4`. v1 was sent the same day. File: `UrbanRehab_RunnerKnee_PREVIEW.mp4`, 540x960 with a PREVIEW watermark,
40.3 s, -14.2 LUFS, peak -1.8 dBFS. It lives in the scratchpad, not in git. Waiting for "Render final".

**Source:** Drive folder `1ZDK3c4geWcp8l1MCtxq3yyZX7XhF4MQz` ("Runner knee"), clips WA0118-WA0121.
- 720x1280 with -90 rotation. WA0118 and WA0120 are variable frame rate.
- Proxies are 1080x1920 at 30 fps (lanczos + light unsharp).
- Voice prep: `acl-rawatan-hf/voice_prep.sh`, -16 LUFS.
- The full transcript and the unsure words are in the `build.py` docstring. Per-piece word timestamps are in `words.json`.

## Cut (36.6 s + 3.6 s end card)
| Piece | Clip | Source | Line |
|---|---|---|---|
| H | WA0120 | 4.88-10.42 | Kalau anda selalu kerap running tu, tiba-tiba sakit lutut, hati-hati ... runner's knee ni. (hook) |
| D1 | WA0121 | 1.62-6.92 | Runner's knee ni ataupun ... patellofemoral pain, dia sakit kat ... patella ni. |
| D2 | WA0121 | 7.33-10.24 | Kita punya bahagian kepala lutut tu, kita akan rasa sakit dekat dalam patella tu. |
| C1 | WA0119 | 0.12-5.08 | So runner's knee ni boleh berlaku bila ... intensiti latihan tu terlalu tinggi, |
| C2 | WA0119 | 5.42-9.28 | ataupun kita punya muscle dekat area paha, hamstring, glutes tak cukup kuat, |
| C3 | WA0119 | 9.56-11.70 | ataupun kita salah guna kita punya kasut. |
| A1 | WA0118 | 2.72-9.22 | So kalau anda sakit lutut, jangan tunggu lama-lama ... Jangan biar anda lari dengan rasa sakit. |
| A2 | WA0118 | 9.86-11.84 | Boleh datang kat kita punya tempat, tekan link dekat bio. |
| A3 | WA0118 | 12.15-15.60 | Dan boleh juga follow kita punya account untuk lebih banyak tips ... tentang runners. |

**Cut out:**
- WA0120: "Dah." and the first call-out, "Untuk anda yang tengah tengok video ni yang kerap running". It repeats in the next sentence, which is the hook.
- WA0121: "So," and its pause, a 0.45 s pause, and the closing repeat "Itu kita panggil runner's knee ni".
- WA0119: two pauses (after "tinggi" and after "kuat").
- WA0118: the false start "So kalau anda ada sakit lutut, jangan-" and two pauses.

Every piece was transcribed on its own (`cutcheck_ms.py`): all words whole.

**Unsure words (flag to the client):**
- WA0119 "kita punya **glutes** tak cukup kuat" (Whisper: "hulu" / "glutesal").
- WA0121 "bahagian **kepala lutut**".
- WA0118 "dapatkan assessment dan **pergi dapatkan** rawatan" is said that way. The caption shortens it to "dan rawatan".

## Look: "Trek Larian" (running track + race bib + sports watch), new
- **Fonts and palette:** Anybody (black italic) + Albert Sans. Neither was used before. Track red #D9472B, ink, lime #C6F432.
- **Cards:** race bibs (URBAN RUN #001-#005, pin holes).
- **Hook:**
  - A sports-watch HUD counts time and BPM up.
  - It flashes red "SAKIT LUTUT!" with a heartbeat.
  - Then HATI-HATI! (whistle), and a RUNNER'S KNEE? stamp.
- **Definition:** RUNNER'S KNEE = PATELLOFEMORAL PAIN, with a knee diagram. The patella glows red with pain ripples; chips SAKIT DI PATELLA / DALAM TEMPURUNG LUTUT.
- **Causes:** PUNCA 01 INTENSITI NAIK MENDADAK (rising bars), 02 OTOT PAHA LEMAH, 03 SALAH KASUT, each lit on the word.
- **Advice:** JANGAN TUNGGU LAMA! (stopwatch), ASSESSMENT + RAWATAN SEGERA, and JANGAN LARI DENGAN SAKIT (no-entry runner).
- **CTA:** TEKAN LINK DI BIO, + FOLLOW → FOLLOWING, TIPS RUNNERS.
- **End card:** red track with lanes and a checkered finish line, "FINISH: LARI TANPA SAKIT", brand, WhatsApp, location.
- **Transitions:** at each clip change, a sprint: the frame dashes out left and the next comes in from the right, with skew and motion blur over the red track and running footsteps. Jump cuts alternate a punch-in.
- **Music:** "Brightly Fancy" (Kevin MacLeod, CC BY 4.0). Volume 0.13 under the voice (about 16 dB below it), 0.6 on the end card.
- **SFX:** 40 cues. The Sonniss GDC premium picks are in `sfx_sources.json`.

## Layout
- **Head:** the head-mask union is x 321-779, y 345-861.
- **Topic pill and logo:** y 238-302.
- **Cards:** y 905-1175, x 128-772.
- **Captions:** y 1196-1330.

## Checks (preview)
- **HyperFrames check:** 0 errors.
- It also gave a "text_over_face" hint at 33.5 s for the CTA button. The selfie_multiclass head mask in that frame ends at y 854, and the button starts at y 963, so the hint is not a real overlap.
- **Face audit** (`sesi-fisio-hf/face_audit.py`, full vs clean, every 3rd frame, end card skipped): **0 / 367 frames**.
- **TikTok safe sheet:** all text is inside the safe zone. Only the PREVIEW watermark falls in a red zone.

## v2 layout: clear of the knee model
The client asked for nothing to cover the knee model he holds. It is measured with `model3lib.mmask`, which takes the
yellow model plus its white base.
- **Model position:** x 150-690, y 700-1450 in WA0121, WA0119 and WA0118. WA0120 (the hook) has no model.
- **Captions:** moved into a top band right of the logo, x 198-926, y 236-334, 36px. All heads start at y 345 or lower.
  The topic pill was dropped to make room.
- **Section cards:** now tall bibs in the free column right of the model.
  - Position: x 692-926, y 900-1376. The WA0118 cards use x 680-926.
  - The text was re-set in short stacked lines: PATELLO- / FEMORAL / PAIN, INTENSITI MELAMPAU, and so on.
  - The knee diagram was removed, since the real model is in shot. The SAKIT DI PATELLA and DALAM TEMPURUNG LUTUT chips
    now carry a ◀ arrow that points at the model.
- **Hook card:** stays centred under the head, because there is no model in that clip.
- **Punch-ins:** at most 1.06, with the origin on the head top (550, 340). The head can't rise into the captions, and the
  model can't grow into the cards.
- **Model audit** (`model_audit.py full clean dir`, 10 fps): **0 / 307 frames** with graphics on the model. The worst
  frame is at 0.77%, which is edge noise.
- **Face audit:** 0 / 367 frames.
- **HyperFrames check:** 0 errors.
