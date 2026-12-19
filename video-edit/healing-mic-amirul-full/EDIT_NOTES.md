# The Healing Mic: full episode "Kenali Sports Therapist Kami" (Puga & Amirul)

**Status:** preview (540x960, PREVIEW watermark), waiting for "Render final".
**Source:** Drive folder "podcast sports therapist": `IMG_9814.MOV` (17:28) + `IMG_9815.MOV` (10:15), iPhone 4K HLG portrait,
one handheld camera panning between the two-shot and close-ups of Puga (physio, blue scrubs) and Amirul (sports therapist, black scrubs).
**Result:** 27:43 → **26:07** (cold open 0:20 + title card 0:03 + conversation 25:38 + end card 0:05). Audio -14.0 LUFS.

## Format (same as the ACL full episode, plus the house safe zone)
- Podcast style: **subtitles + logos only**, no motion graphics.
- A new subtitle starts at every Whisper segment start, so two sentences don't share one line.
- Subtitles in the speakers' own words (BM with their English), white Inter Display Bold, black outline, 2 lines max,
  centred on x 518 with the top at y 1190. If a head reaches lower in that moment's shot (head map + punch-in), the
  subtitle moves down to 30 px under the head (1 of 839 events).
- Healing Mic badge top-left at (119, 240) with the Urban badge under it (inside the TikTok/IG safe zone). Puga's
  close-ups put her hair in that corner, so the badges fade out (6 frames) whenever the head mask (head map: 3 samples/s,
  20 px grid, after the punch-in) comes within 60 px in the next or previous 0.7 s; blocked stretches are widened by 7 frames
  in output time, so the fade is over before a cut to a shot with a head in that corner. They show for about half of
  the conversation.
- Title card: Healing Mic logo, "EPISOD / KENALI SPORTS THERAPIST KAMI / bersama Amirul (Sports Therapist) & Puga
  (Fisioterapis) / dipersembahkan oleh" + Urban logo. End card: "Terima kasih kerana menonton!", Urban logo, WhatsApp
  017-800 8083, Taman Mount Austin. Everything centred on x 518 and above y 1382.
- Subtle 1.08x punch-in on alternate jump cuts (anchored at 0.42 H, so heads move up away from the subtitles).
- Look: the shorts' light lift (`eq=contrast=1.06:saturation=1.06`) baked into the mezzanine.

## Cold open (20 s)
1. Amirul (9815 3:05): "Daripada dulu sekarang datang dengan wheelchair je, sekarang dah boleh jalan."
2. Amirul (9814 14:06): "Yang paling kita kena tahu, kita tak boleh bergantung penuh pada mesin."
3. Amirul (9814 11:50): "Kita sports therapist pun, kita still boleh kena injury juga. Bukan kita treat orang tapi kita tak boleh kena injury."
4. Amirul (9815 4:43): "Kadang orang tu macam dalam diam dia doakan kita balik, so itu yang buat kita rasa lagi happy lah."

## What was cut
| Type | Amount | Notes |
|---|---|---|
| Fillers | uh, um, eh... | automatic |
| Immediate repeats | 19 | "untuk untuk", "nak nak", "So, So,", "certain certain", "accident accident"... A repeat is kept when the first copy ends a sentence ("jatuh. Jatuh dia...", "ke malam? Malam") or a 3+ word phrase restarts a sentence. |
| Pauses | 66 s | silences ≥ 0.4 s found in the audio (-36 dB) shortened to 0.24 s |
| Manual | 3 | false start "Memang buah dia kata"; stray "Boy." in the rapid fire; the first of two "So, with that, we are signing off." |
Everything else of the conversation stays (it is the full episode).

## Transcript
- faster-whisper large-v3, per-segment language detection (`multilingual=True`) so Puga's English stays English.
  The long IMG_9814 run still translated some of Puga's questions into formal BM ("pelatih", "penyembahan"), so those
  windows were transcribed again on their own (`merge_tx.py`: 348-388, 534-580, 646-665, 718-751, 928-944 s) with a short
  vocabulary prompt. The sport massage part (995-1027 s) was also redone ("tak 100%", "muscle knot tu deep", "quads", "massage gun").
- Subtitle fixes for mishearings: `WORD_FIX`, `PHRASE_FIX`, `SUB_FIX` in `render_full.py`, e.g. SEL/day SEL → ACL,
  penyusup → pemain bola sepak, manufacture release → myofascial release, joint morph → joint mob, sport size → sport massage,
  dalam musim → dalam diam (dia doakan), virus atau Malaysia → viral satu Malaysia, commonweal → Komanwel, Ismail → Isnin,
  Raffi Fire → rapid fire, ori canai → roti canai, woke up morning → workout morning, form file → form five, support/sport terapi → sports therapist.
- Unsure (flagged to the client): "Amirul Rahmal" (surname), "kalau kita punya ASI tu high intense" (written as "activity"),
  "accident putus dengan tangan", "rasa akut dekat position".

## Audio
- Voice: joined 48 kHz track, high-pass 80 Hz, light FFT denoise, gentle compression; loudnorm -14 LUFS at the end.
- Music: "Lasting Hope" (Kevin MacLeod, CC BY 4.0), only under the cold open, title card, first 3 s of the conversation
  and the end card, ducked under the voice. No music under the conversation (same as the ACL full episode).
- SFX (premium files from the short, quiet): whoosh + ping into the title card and the end card, soft swipes between the
  cold-open lines, into the conversation and at the IMG_9814 → IMG_9815 change.

## Pipeline
```bash
# 4K HLG -> 1080x1920 30fps mezzanines (see mezz.sh in the scratchpad), then:
python tx_ml.py tx_IMG_981x.json IMG_981x.wav            # scratchpad scripts/: multilingual large-v3
python merge_tx.py WORK                                   # IMG_9814 question windows -> tx_IMG_9814_m.json
python prep.py WORK TXDIR                                 # words.json, voice48k.wav, mezz_all.mp4
ffmpeg -i voice48k.wav -af silencedetect=noise=-36dB:d=0.4 -f null - 2>&1 | grep silence_end | ... > sil.txt
python headmap.py mezz_all.mp4 selfie_multiclass.tflite heads.json
python auto_plan.py words.json cuts.json edl.json sil.txt
python render_full.py mezz_all.mp4 voice48k.wav words.json edl.json heads.json HF_ASSETS build out.mp4 [--final] [--clean]
```
QA: `tiktok_safe.py` sheet clean. Face audit: `audit_overlay.py clean.mp4 build/subs.ass model outdir`. The
generic `sesi-fisio-hf/face_audit.py` diffs the full and clean renders, and with two separate CRF 26 encodes it flags
compression noise in hair and skin (2856 false hits), so this audit draws the graphics directly: subs.ass burned on black
plus the badge alpha times each frame's badge opacity (`badge_alpha.npy`), against the head mask of every 3rd clean frame.

## Preview QA (19 Dec 2026)
- 540x960, 26:07, -14.0 LUFS, peak -1.1 dBFS, 839 subtitle events.
- Face audit (`audit_overlay.py`): 0 of 15,578 frames with a head have graphics on it. Badges visible ~45% of the time.
- TikTok safe sheet clean (badges, subtitles, title and end cards inside x 0.10-0.86, y 0.12-0.72).

## Final (19 Dec 2026)
- Client answers: the guest's name is **Amirul Akmal** (PHRASE_FIX "amirul rahmal"); the episode title is
  **"Di Sebalik Seorang Sports Therapist: Minat, Cabaran & Impian"** (title card: 2-line title + green subtitle line).
  "ASI" was not confirmed, so the subtitle keeps "activity".
- Master `HealingMic_Full_Amirul_FINAL_master.mp4`: 1080x1920 30fps, x264 CRF 17, 1567.5 s (26:07), 1.7 GB,
  -14.0 LUFS, true peak -1.3 dBTP. 839 subtitle events, cold open 20.2 s.
- Send copy `HealingMic_Full_Amirul_FINAL.mp4`: HEVC 1600k (max 2400k), AAC 160k, ~330 MB, made from the master.
- Face audit (`audit_overlay.py` on a fresh 540 clean render with build_final/subs.ass): 0 of 15,578 frames with a
  head have graphics on it (max 0 px). TikTok safe sheet clean.
- Final, clean render and audit together run past the 2 h background limit; run the HEVC encode as a separate step.
