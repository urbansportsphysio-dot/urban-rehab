# Testimoni pesakit "Abah" (Ishnin): edit notes

**Status:** FINAL delivered. `UrbanRehab_TestimoniIshnin_FINAL.mp4`: 1080x1920, 30 fps, x264 CRF 16, 51.67 s, -13.8 LUFS,
peak -4.6 dBFS. HyperFrames check passed with 0 warnings. Face audit: 0 of 517 frames. TikTok safe sheet clean. Whole-film
transcript: every sentence whole. (The preview v1 cut is unchanged; the final adds "Mac" to the caption and his name to the card headers; "fizio" is spelled "fisio" on screen, as the client asked.)

**Source:**
- Drive `13cBTAsoJzgXRVK56JWsE6aF9Dv0iviIs`: `IMG_9941.MOV`, a 4K HEVC portrait clip, 153 s. His daughter speaks; Abah sits beside her in his wheelchair.
- Drive `1f0IXgwF1f1kCLF_FmfGcIYlxA7e50Qxu` ("Testimoni ishnin"): WhatsApp B-roll WA0066-WA0069, 464x832. It has no usable speech.
- The full transcript and the framing notes are in the `build.py` docstring. Word timestamps are in `words.json` (key `IMG9941_ms`).

## Cut
Every piece ends 0.15-0.25 s after the last word dies away (40 ms RMS < -55 dB). Each piece was transcribed on its own and again as a joined run (concat_check), and all words were whole.

| Piece | Source (IMG_9941) | Line |
|---|---|---|
| h1-h3 (hook) | 66.68-71.80, 77.48-79.06, 79.74-83.86 | Sebelum ni nak berdiri dia macam memang tak boleh berdiri langsung. So sekarang dia boleh. Kalau kita kira sampai 10, dia boleh berdiri tanpa tumbang lah. |
| s1 | 11.14-19.06 | Sebelum ni Abah boleh jalan dengan tongkat. Tapi lepas Mac dia jatuh tu, terus dia tak boleh jalan. |
| s2 | 39.46-45.66 | Tak ada confidence untuk dia, takut dia jatuh semula. |
| s3-s6 | 45.96-47.38, 50.72-52.40, 52.74-53.68, 54.22-56.36 | So bila dia kat sini, staf fisio buat semua exercise yang sesuai untuk Abah saya. (The long pauses inside the sentence are removed.) |
| t1-t4 | 89.88-92.62, 94.40-96.12, 96.76-98.24, 100.00-101.04 | Tangan kanan dia sebelum ni memang sangat ketat. Tapi sekarang ni dia dah boleh angkat tinggi lah. Dah kurang ketat. |
| c1-c3 | 110.62-112.60, 130.58-134.04, 134.48-139.00 | Saya sangat recommend. Penuh skill, dengan profesional dan efektif. Saya tengok sangat berkesan apa yang dia ajarkan. |
| END | 3.6 s | end card |

**B-roll** (muted, covers the jump cuts):
- WA0066 (parallel bars) under "kira sampai 10", with the 10 SAAT counter
- WA0067 (ball work) under "staf fisio"
- WA0069 (arm on board) under "tangan kanan ... ketat"
- WA0068 (yellow band arm raise) under "angkat tinggi"

**Left out:**
- the intro
- "Selepas ni saya cuba usahakan..."
- the doubt about "brain ataupun confidence level"
- "Maksudnya dia tak boleh"
- "walaupun dia pegang support"
- "So apa lagi"
- "sekiranya sesiapa ... banyak masalah"
- the home-exercise closing

**Client answers and notes:**
- Client confirmed: the word after "Tapi lepas" is "Mac", and the patient is Pakcik Ishnin (every B-roll clip shows him).
  Card headers: TESTIMONI / KISAH / KATA ANAK PAKCIK ISHNIN. Captions keep her word "Abah".
- The B-roll is WhatsApp quality (464x832). The original files would be sharper.

## Look: "Kad Kemajuan Pesakit" (patient progress card)
- Cards are cream with a teal header strip. Coral marks before (sebelum/dulu) and green marks now (sekarang).
- Fonts are new to the repo: Fredoka (headings), Hanken Grotesk (captions and chips), and Lora Italic (the quote and the end-card line).
- Graphics:
  - hook card "DULU: TAK BOLEH BERDIRI LANGSUNG -> SEKARANG? BOLEH!"
  - 10 SAAT ring counter
  - "KISAH PAKCIK ISHNIN" timeline (tongkat -> tak boleh jalan -> takut jatuh)
  - "DI URBAN" card
  - "TANGAN KANAN" stiffness bar (coral -> green)
  - "KATA ANAK PAKCIK ISHNIN" 5-star card with SKILL / PROFESIONAL / EFEKTIF chips
  - end card with WhatsApp 017-800 8083
- Music: Heartwarming (Kevin MacLeod, incompetech.com, CC BY 4.0). It plays at 0.10 under her voice and rises to 0.45 on the end card. It starts at 11.34 s into the track, so its natural ending lands on the end card.
- SFX: 17 cues at volume 0.04-0.10, listed in `sfx_sources.json`. The Sonniss page turn and chime both scored pyin 0 (no voicing in 80-180 Hz).
- Captions and cards sit inside the TikTok safe zone and clear of the heads (measured with head_union).
