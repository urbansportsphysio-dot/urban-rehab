# Testimoni pesakit "Suhaila" (Lala): edit notes

**Status:** PREVIEW v1 (540x960, "PREVIEW" watermark). Waiting for "Render final".
39.6 s (36.0 s of her voice plus a 3.6 s end card). HyperFrames check passed with 0 warnings. Face audit: 0 of 396 frames.
TikTok safe sheet clean. Whole-film transcript: every sentence whole. A caption never runs across a clip change (it hides at
the change, and the next one waits for the push to finish).

**Source:** Drive `1UPYieSbmOz0Zh-vFqqPnIXiDJbjWXkEf` ("Testimoni suhaila"), WhatsApp files:
- WA0059: the talk
- WA0063: B-roll, walking with a walking frame beside the physio
- WA0065: B-roll, arriving at the clinic entrance on an earlier visit

The full transcript and the framing notes are in the `build.py` docstring. Word timestamps are in `words.json`.

## Cut
Every piece ends 0.1-0.25 s after the last word dies away. Each piece was transcribed on its own and again as a joined run (concat_check), and all words were whole.

| Piece | Source (WA0059) | Line |
|---|---|---|
| P1 (hook) | 9.44-15.62 | Saya sebelum datang ke sini, saya memang tak boleh berdiri, berjalan maupun melangkah. |
| P2 | 15.98-18.54 | Kadang-kadang saya sangat-sangat |
| P3 | 20.74-33.00 | lemah lah. Tapi selepas saya datang ke Urban Sport Rehab, Alhamdulillah sekarang saya dah boleh melangkah, berdiri, berjalan, hari ini tanpa tongkat pegang, Alhamdulillah. |
| P4 | 34.32-38.98 | Kepada yang ada sakit seperti saya ataupun apa-apa kesakitan, |
| P5a | 39.30-43.40 | boleh datang ke Urban Sport Rehab dekat Taman Mount Austin. |
| P5b | 44.31-48.92 | Thank you kepada my therapist, [names] and all staff |
| P6 | 49.31-50.94 | Urban Rehab, terbaik! |
| END | 3.6 s | end card |

**B-roll** (muted, push transitions):
- WA0065 (DULU) under "sangat-sangat lemah"
- WA0063 under "dah boleh melangkah, berdiri, berjalan"
- WA0063 again (with the physio holding her arm) under "thank you my therapist"

The two jump cuts that stay on her face get a zoom-blur punch.

**Left out:**
- the greeting ("Hai, Assalamualaikum, salam sejahtera, saya Lala. Hai guys, saya nak share")
- the "Oh" and the 2.2 s pause before "lemah"
- "Okey guys"
- the first "Terbaik" (it repeats the closing one)
- "yeah"

**Flag to the client:**
- The therapist names (46.1-47.1 s; Whisper heard "Fifa, Pipa") are kept in the audio and left out of the captions.
- She introduces herself as "Lala", but the folder says Suhaila. No name is shown on screen.
- She says "tanpa tongkat pegang", but the B-roll shows a walking frame.
- The footage is WhatsApp quality (720x1280). The original files would be sharper.

## Look: same graphic format as the Ishnin testimonial ("Kad Kemajuan Pesakit")
- Preview v1 used a new "Papan Skor Harimau" look. The client asked for v2 to use the same format as Pakcik Ishnin's video.
- Cream cards with a teal header strip, coral ✗ chips for "dulu" and green ✓ chips for "sekarang", Ishnin's teal caption pills and Ishnin's cream end card.
- A battery drains on "sangat lemah" and charges again on "datang ke Urban".
- Fonts: Fredoka, Hanken Grotesk, Lora italic (as Ishnin).
- B-roll transitions as Ishnin: fade in with a soft zoom and blur, fade out. Punch-in alternates 1.00/1.07.
- Graphics:
  - hook "SEBELUM DATANG KE URBAN" with ✗ BERDIRI / ✗ BERJALAN / ✗ MELANGKAH, dim from frame 1 and stamped coral on each word
  - DULU battery
  - SELEPAS DATANG KE Urban, CAS SEMULA!
  - ✓ MELANGKAH / ✓ BERDIRI / ✓ BERJALAN with SEKARANG DAH BOLEH!
  - HARI INI JALAN TANPA TONGKAT
  - ADA SAKIT SEPERTI SAYA?
  - JOM DATANG KE Urban + Taman Mount Austin
  - THANK YOU TERAPIS & STAF URBAN
  - ★★★★★ TERBAIK!
  - end card "Langkah demi langkah, bangkit semula." with WhatsApp 017-800 8083
- Music: Upbeat Forever (Kevin MacLeod, incompetech.com, CC BY 4.0). It is about -11.4 LUFS and plays at 0.045 under her voice and 0.22 on the end card. It starts so that its own ending lands on the end card.
- SFX: 24 cues at volume 0.03-0.07, listed in `sfx_sources.json`.
- Captions and cards sit inside the TikTok safe zone and clear of the heads (measured with head_union).

## Final (19 Dec 2026)
- Client: "Render final" on preview v2 (Ishnin format).
- 1080x1920 30fps, CRF 16, 39.6 s, -13.9 LUFS, peak -2.3 dBFS. No watermark.
- Face audit: 0 of 396 frames. Safe-zone sheet clean.
- Open questions are still unanswered (therapist names, Lala/Suhaila, tongkat/walker); the final keeps the preview's choices.
