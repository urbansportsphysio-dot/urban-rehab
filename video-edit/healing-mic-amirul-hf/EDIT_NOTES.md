# The Healing Mic short: "Dari wheelchair, sekarang dah boleh jalan" (Amirul, sports therapist), HyperFrames

**Status:** PREVIEW v1 (19 Dec 2026). 540x960 with a PREVIEW watermark. Waiting for "Render final".

## Source (Drive folder 10Cw3Vd4r8oJLa93jN74a-yIYLFUPrqk2, "podcast sports therapist")
- `IMG_9814.MOV` (17:28) and `IMG_9815.MOV` (10:15).
  - iPhone 4K HEVC, portrait (2160x3840 after the -90° rotation), HLG / Dolby Vision 8.4.
  - The HLG picture is used as is plus a light contrast/saturation lift. A tonemap made it too dark.
- One handheld camera on the podcast set (clinic banners behind).
  - Host: Puga (physiotherapist, blue scrubs).
  - Guest: Amirul (sports therapist, black scrubs).
  - Two-shot or Amirul close-up; the camera pans between them.
- Topics in the episode:
  - IMG_9814: intro; Amirul (from Kota Tinggi, 2+ years at Urban, sport science at UiTM Perlis); why sports therapy;
    coach vs therapist; injuries in his football team ("therapist pun boleh kena injury"); advice for students
    ("jangan bergantung penuh pada mesin"); sport massage (every 2 weeks to 1 month for people who train 5-7x a week).
  - IMG_9815: patients that touched him (an ACL badminton patient, 1 year of rehab, back to badminton at ~80%; a
    stroke uncle); almost giving up; the weightlifter who lost a hand; rapid-fire questions; goodbye.

## This short: the stroke uncle (IMG_9815 149.6-220.2 s)
**Hook** (moved to the front and cut out of its place in the story, so nothing repeats):
> "Daripada dulu sekarang datang dengan wheelchair je, sekarang dah boleh jalan."

**Story:**
> "Dia seorang uncle, dia kena stroke. So first time dia datang, dia pun datang dengan wheelchair. Tangan dia tak boleh
> gerak langsung. Kaki dia boleh gerak sikit je. Memang jalan memang tak boleh langsung. Memang setiap hari kena angkat
> nak mandikan semua kan. So dia dah 2 tahun kena stroke. Dia dah buat macam-macam rawatan lah. So ada perubahan tapi
> tak banyak. Dia datang hari-hari. Seminggu 5 kali, Isnin sampai Jumaat. So sekarang dah 2 bulan lebih dia datang.
> Walaupun tak boleh jalan macam normal lagi, tapi at least dah boleh berjalan, pakai tongkat. And then dia punya wife
> pun, dia punya family members pun, dia pun sendiri happy dengan progress. So itulah yang seronok lah untuk kita tengok
> patient kita punya progress. Ada banyak lagi tapi yang ni yang paling menyentuh hati lah."

**Cut:**
- "Memang buah(?) dia kata" (unclear, maybe "bini dia kata")
- "So datang sini" (too faint)
- the second "dia datang hari-hari" (a repeat)
- "So sekarang dia datang pakai wheelchair. So saya tengok dia punya progress pun masuk." (it contradicts the story;
  probably "tak pakai")
- "Especially yang daripada tak boleh jalan … sangat happy lah" (repeats the point)
- every pause over 0.45 s

**Unsure words** (to check with the client):
- "Dia seorang uncle" (Whisper also heard "Ada seorang uncle")
- "Isnin" (Whisper: "Ismail")

**Edit:** 16 pieces, 48.5 s + 3.8 s end card = 52.3 s (`build.py` EDIT).
- Every piece and every joined run was transcribed again (`concat_check.py`): all words whole.
- The film voice was transcribed as a whole too.

## Look (same family as the Healing Mic ACL shorts)
- Fonts: Inter Display Black / ExtraBold, Inter Bold.
- Kinetic captions word by word: white with a black outline; key words (wheelchair, stroke, langsung, 2 tahun, 5 kali,
  bulan, berjalan, tongkat, happy, progress, menyentuh hati) in coloured boxes.
- Round Healing Mic badge top-left; thin progress bar; name tag "AMIRUL / Sports Therapist" (white, green bar).
- Graphics:
  - hook: "♥ KISAH PALING MENYENTUH HATI" plate, chips "DULU ♿ WHEELCHAIR" ↓ "SEKARANG BOLEH JALAN ✓" stamped on the words
  - card "MASA MULA DATANG", built row by row on the words: wheelchair / tangan tak boleh gerak langsung / kaki gerak sikit je / jalan tak boleh langsung
  - chip "SETIAP HARI KENA ANGKAT"
  - card "KENA STROKE 2 TAHUN", "Macam-macam rawatan dah buat", a "Perubahan" bar that barely fills: "SIKIT JE"
  - card "DI URBAN 5X SEMINGGU": a week row I S R K J S A, Monday to Friday ticked one by one, then "SEKARANG: 2 BULAN LEBIH"
  - card "2 BULAN DI URBAN": DULU ♿ WHEELCHAIR → SEKARANG BOLEH JALAN (cane)
  - chips "♥ KELUARGA PUN HAPPY", "↗ TENGOK PROGRESS", "♥ PALING MENYENTUH HATI"
  - end card: Healing Mic logo, "Podcast oleh Urban Sports & Rehab Centre", WhatsApp 017-800 8083, Taman Mount Austin
- Palette from the Healing Mic logo: blue #104E8C, green #2E8B2C (darker so white text passes 3:1), navy #0A1C36,
  yellow #FFD23F, red #D93030.
- Transitions:
  - jump cuts alternate a 1.00/1.08 punch-in, anchored on the chin so the head moves up, not into the graphics
  - cuts that skip content get a zoom-blur flash and a swipe
  - hook → story gets a whoosh

## Layout and safety
- Head union (MediaPipe selfie_multiclass, 4 fps):
  - two-shot: heads y 315-756
  - close-ups: head x 340-990, y 30-830
- So every graphic sits in the chest band y 816-1345, x 124-776 (left of TikTok's like/share column).
- HyperFrames `check`: 0 warnings (safe zones for TikTok, Reels and Shorts; contrast; line_unread).

## Audio
- Voice: the proxy's voice prep (high-pass, light denoise, compression, loudnorm to -13 LUFS).
- Music: Lasting Hope (Kevin MacLeod, CC BY 4.0) at 0.22 (bed about -30 LUFS under the voice), up to 0.55 on the end card.
  Its own ending lands on the end card.
- SFX: house Sonniss set (whoosh, swipe, pop, tap, confirm, success, ping), 27 cues at 0.035-0.07.

## Other strong shorts in this episode (not made yet)
1. The ACL badminton patient: "tolong saya nak main badminton balik", 1 year of rehab, back to badminton (IMG_9815 25-144 s).
2. "Sports therapist pun boleh kena injury" (IMG_9814 664-727 s).
3. "Jangan bergantung penuh pada mesin": hands-on and exercise (IMG_9814 829-904 s).
4. Sport massage: who needs it and how often (IMG_9814 942-1045 s).
5. Rapid fire: nasi lemak or roti canai, jogging or gym, football or tidur, rawat pesakit or TikTok live (IMG_9815 551-583 s).

## Build
```bash
python build.py <hf_project> --preview          # preview (watermark)
python build.py <hf_project> --clean            # index_clean.html: video only, for the face audit
python build.py <hf_project>                    # final
```
Proxy: `P15.mp4` = IMG_9815 148.0-222.1 s, 1080x1920 lanczos, `eq=contrast=1.06:saturation=1.06`, CRF 15, voice prep.

## Preview QA (v1)
- `hyperframes check`: 0 warnings. TikTok safe sheet: clean.
- Face audit: 0 of 523 content frames. The one flagged frame (48.60 s) is the first frame of the opaque end card;
  the video is already cut to black there, so nothing sits on a face.
- Whole-film transcript of the preview: 18 sentences, all complete, no repeats. Whisper writes "Dari Isnin" as
  "Di Ismail" and "dia" as "L.A." (both are the speaker's own clear words; captions use "Isnin" and "dia").
- Preview: 540x960, 52.4 s, -13.8 LUFS, peak -4.3 dBTP.

## Final (19 Dec 2026)
- Client: "Render final" on preview v1. The final keeps the preview's choices; the two word questions
  ("Dia seorang uncle", "Isnin") were not answered.
- 1080x1920 30fps, CRF 16, 52.4 s, -13.8 LUFS, peak -4.3 dBFS. No watermark.
- Face audit: 0 of 523 content frames (the 48.60 s hit is the opaque end card). Safe-zone sheet clean.
