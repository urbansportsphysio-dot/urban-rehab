# The Healing Mic: full episode with Puan Yamuna (founder), host Puga

**Status:** FINAL delivered 29 Dec 2026 (client: "Betulkan dan render final").
**Source:** Drive folder "podcast about Ms Yamuna": `IMG_0126`, `0127`, `0128`, `0129`, `0130`, `0132` (.MOV, 56:24 in all;
there is no IMG_0131 in the folder). iPhone 4K HLG portrait (0126-0130 59.94 fps stereo, 0132 30 fps mono), one camera
moving between the two-shot and close-ups of Ms Yamuna. Host: Puga (fisioterapis), mostly BM with English; guest: Malaysian English with some BM.
**Result:** 56:24 → 50:43 (cold open 0:17 + title card 0:04 + conversation + end card 0:05).

## Final (29 Dec 2026)
- `HealingMic_Full_Yamuna_FINAL_master.mp4`: 1080x1920 30 fps x264 CRF 17, 3042.6 s, -13.6 LUFS integrated, 3.0 GB.
  Send copy `HealingMic_Full_Yamuna_FINAL.mp4`: HEVC 1600k (max 2400k) + AAC 160k.
- Title "Founder of Urban Sports & Rehab Centre: Perjalanan, Cabaran dan Impian"; guests line
  "bersama Puan Yamuna (Pengasas) & Puganesheswary (Fisioterapis)". Names fixed in subs: Puganesheswary, Roshini, Arif, Afifah.
- 1457 subtitle events, 287 moved up above a head. Face audit (final subs on the 540 clean render): 0 of 30,319 head frames.
- tiktok_safe sheet at 5 14 19 25 120 900 1800 2400 2700 3000 3038 s: clean.
- Send copies: the 640 MB HEVC was over the upload limit, so a 353 MB copy was made (HEVC 870k, max 1400k, AAC 96k):
  `HealingMic_Full_Yamuna_FINAL_kecil2.mp4`, same 1080x1920, -13.6 LUFS.
- Caption (TikTok / IG) in `CAPTIONS.md`, YouTube title / description / chapters / tags in `YOUTUBE.md`, covers
  (3:4, 9:16, YouTube 16:9) from `thumbnail.py`.
- Still unconfirmed by ear: "pukul enam", "UAE ladies match team", "bank CEOs".

## Format (same as `healing-mic-amirul-full`, with one layout change)
- Podcast style: subtitles + logos only, no motion graphics. Subtitles in the speakers' own words.
- **Subtitles above the heads.** Both women sit low in the frame: their heads span y ~850-1400 (1080x1920), so the
  Amirul layout (under the heads) would sit outside the TikTok safe zone (y ≤ 1382). The subtitles are bottom-anchored
  at y 830, in the band between the badges and the heads, and move up when a head rises (head map + punch-in).
- Healing Mic + Urban badges top-left at (119, 240); they fade when a head comes within 60 px (never happens here: heads start at y ~850).
- Title card: Healing Mic logo, "EPISOD / FOUNDER OF / URBAN SPORTS & / REHAB CENTRE / Perjalanan, Cabaran dan Impian /
  bersama Puan Yamuna (Pengasas) & Puganesheswary (Fisioterapis)" (client's title, 29 Dec). End card as before
  (WhatsApp 017-800 8083, Taman Mount Austin).
- 1.08x punch-in on alternate jump cuts, eq look baked into the mezzanine, music only on intro and outro.

## Cold open (17 s)
1. 0126 3:52 "Every day I call my father, I cry, I say I really cannot take it, this job."
2. 0129 2:26 "The more you complain, the more negativity you attract."
3. 0132 10:03 "It's okay to feel down. You are human, you're not a god... You feel down, that's it, snap up. Come on."
4. 0128 2:45 "Always remember why we started this."

## What was cut
| Type | Notes |
|---|---|
| Fillers | uh, um, eh... (62 words) |
| Immediate repeats | 107 words ("I I", "the the the", "my my"...), same rules as the Amirul episode |
| Pauses | gaps between words > 0.35 s cut; silences ≥ 0.4 s at -30 dB (this room's floor is ~-31 dB) shortened to 0.24 s |
| Take restarts | 0126 5:46 to the end ("Cut"): the house-call question is asked again at the start of 0127. 0127 5:22 to the end: the husband question is asked again at the start of 0128. 0129 4:58 to the end: the Amirul story starts again in 0130 (name slip "Amirudh, sorry"). 0130 2:27 to the end: the "which is you" example starts again in 0132. |
| Other | "Terima kasih" Whisper invented on room tone before the intro; "See you in a bit" at the end of 0128 |

## Transcript
- Neither Whisper mode was usable on its own here: language "ms" turns Ms Yamuna's English into formal BM ("Kemudian
  ayah saya sangat gembira"), language "en" turns Puga's BM into English, and the long multilingual run does both.
  `tx17d/tx17e.py`: VAD utterance chunks (≤ 18 s), each decoded in **both** ms and en (cached encoder);
  `choose_tx.py` keeps the decode that is verbatim (a decoder only keeps words of the other language when they were
  really spoken; formal translationese words vs colloquial BM words decide single-language chunks).
  `tx_refine.py` splits chunks that mix both speakers into ≤ 7 s pieces and decodes them again.
- Remaining translations / mishearings fixed with `retext` in cuts.json (Puga's intro, "He said okay fine, but still
  cry", "people ask me how I'm so active") and `WORD_FIX` / `PHRASE_FIX` in render_full.py (fizio → fisio, penasas →
  pengasas, Urban Sports and Rehearsal Centre → Urban Sports & Rehab Centre, army role / Amirudh / Amira → Amirul,
  care → KL, craft it → grab it, physio feel/fee → field, the trapeze → sports therapist, ...).
- Client answers (29 Dec): the host is **Puganesheswary**, staff **Roshini**, **Arif**, **Afifah**; there is no IMG_0131.
  Not answered (kept as written): "pukul nang I go gym" (written "pukul enam"), "United Arab Emirates ladies match team", "bank CEOs".

## Audio (final)
- Client (29 Dec): "Kurangkan bunyi bergema dan make sure suara lebih jelas". The iPhone-mic takes (0126-0130) are
  roomy; 0132 (mono, other mic) is much drier. `clean_voice.py` rebuilds the voice track from the originals:
  WPE dereverberation (nara_wpe) + late-reverb spectral suppression (`late_reverb.py`, RT60 0.8 s, floor -12 dB;
  0132 lighter), level matched per take, then high-pass, light denoise, EQ (-3 dB 300 Hz, +3 dB 3.2 kHz, +1.5 dB air) and the same compression.
  Tail-drop proxy (level 60-200 ms after a word ends, 30 s excerpt from 0128, full chain): 6.3 dB → 9.0 dB.
- Tried DeepFilterNet: needs torchaudio and pins numpy < 2 (it downgraded numpy); removed, numpy back to 2.5.5.

## Pipeline
```bash
mezz.sh                                   # scratchpad full17/: 4K HLG -> 1080x1920 30fps crf17 + eq look, joined to mezz_all.mp4
python tx17e.py txe_X.json X.wav          # per clip, 16 kHz mono
python tx_refine.py txe_X.json X.wav txr_X.json && python choose_tx.py txr_X.json tx_X.json
python prep.py WORK ORIGINALS             # words.json, voice48k.wav, offsets.json
ffmpeg -i voice48k.wav -af silencedetect=noise=-30dB:d=0.4 -f null - 2>&1 | grep -o "silence_end.*" | awk '{print $2, $5}' > sil.txt
python headmap.py mezz_all.mp4 selfie_multiclass.tflite heads.json
python auto_plan.py words.json cuts.json edl.json sil.txt      # also writes words_fixed.json (retext)
python clean_voice.py WORK ORIGINALS voice48k_v2.wav             # final voice (dereverb + EQ)
python render_full.py mezz_all.mp4 voice48k_v2.wav words_fixed.json edl.json heads.json HF_ASSETS build out.mp4 [--final] [--clean]
python audit_overlay.py clean.mp4 build/subs.ass selfie_multiclass.tflite outdir
```
