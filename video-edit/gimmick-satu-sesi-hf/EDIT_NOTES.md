# "Sakit hilang dalam 1 sesi? Itu gimmick." (Ms Yamuna 5)

**Status:** FINAL. `UrbanRehab_GimmickSatuSesi_FINAL.mp4`: 1080x1920, 30 fps, x264 CRF 16, 47.1 s, -13.8 LUFS, peak -2.2 dBFS.
The client approved the preview with "Render final". Rendered `-q delivery` with no watermark (`id="wm"` count 0).

**Source:** Drive folder `1D7Wa84qKBcTQo2pHmcqC3LJZJpTbvhj_` ("Ms yamuna 5"), two phone clips. She sits at a blue table in front
of a grey curtain.
- WA0008: 720x1280, 44.5 s
- WA0009: 1280x720 stored at -90 deg, 13.2 s (a retake of the closing lines)

## Transcript
faster-whisper large-v3 with word timestamps. She speaks **English**, with two BM runs.
- With `language=ms` alone, Whisper translated the English into BM ("Apabila pesakit datang…").
- So language was detected per 6 s window (en 0.87–0.99 on the English parts) and each run was transcribed in its own
  language.

**WA0008**
> "When a patient comes to me for consultation, assessment, they're expecting the pain or the condition to get better in
> one session or one time. Is that possible? Realistic ke? No. Actually, definitely not. If you're having pain more than six
> months or you're having pain even more than one month, there is no way of we reduce the pain in one time, actually.
> That's called gimmick, okay? So if you have pain and the pain is like… very long, so, so depend.
> *Sakit kita ni dia dalam scale berapa? 7 ke, 5 ke, atau 4 ke?* So it's depending on the severity of the condition.
> If you're very unsure, please come to us. *Saya fisioterapi(s) pengalaman dalam 17 tahun, saya…* [cut off]"

**WA0009**
> "So I'm, as a physiotherapist with experience of 17 years, ready to help you. If you're not sure, please come to us, to
> Urban Sports and Rehab Centre and we will assess you and explain to you better."

**Unsure words** (to check with the client):
- "consultation, assessment" (Whisper once heard "concentration")
- "Sakit kita ni" (Whisper: "Kasakit kita ni")

## Edit (film timeline, 43.5 s + 3.6 s end card = 47.1 s)
| Seg | Clip | Source | Line |
|---|---|---|---|
| HK | WA0008 | 21.80–22.96 | "That's called gimmick." (hook, moved to the front; "okay?" cut) |
| A | WA0008 | 0.40–7.70 | "When a patient comes to me … one session or one time." |
| B | WA0008 | 8.18–12.22 | "Is that possible? Realistic ke? No. Actually, definitely not." |
| C1 | WA0008 | 12.50–17.50 | "If you're having pain more than six months … one month," |
| C2 | WA0008 | 17.82–21.74 | "there is no way of we reduce the pain in one time, actually." |
| D1 | WA0008 | 23.84–26.62 | "So if you have pain and the pain is like" |
| D2 | WA0008 | 27.08–27.76 | "very long," |
| E1 | WA0008 | 29.30–31.80 | "Sakit kita ni dia dalam scale berapa?" |
| E2 | WA0008 | 32.22–34.86 | "7 ke, 5 ke, atau 4 ke?" |
| F | WA0008 | 34.96–36.80 | "So it's depending on the severity of the condition." |
| G1 | WA0009 | 0.28–4.18 | "So I'm, as a physiotherapist with experience of 17 years," |
| G2 | WA0009 | 4.58–5.48 | "ready to help you." |
| H | WA0009 | 5.52–12.38 | "If you're not sure, please come to us, to Urban Sports and Rehab Centre and we will assess you and explain to you better." |

**Cut:**
- "That's called gimmick" in its original place (it is the hook now, so it is not heard twice)
- "so, so depend"
- the first "If you're very unsure, please come to us" (WA0009 says it again, fuller)
- the cut-off BM close at the end of WA0008
- pauses over ~0.3 s inside D, E and G

**Cut check:** every piece was transcribed on its own (padded with 0.3 s silence). All words are whole.

## Framing
Her head (MediaPipe hair + face union at 4 fps, `head_union.py`) fills x 0–840, y 480–1244, so there is no free side
column.
- The footage is moved **down 260 px** (head y 740–1504).
- The top 260 px, under TikTok's top UI, is a navy dotted header strip with a yellow edge.
- This opens a full-width band inside the safe zone, y 296–726: cards at y 300–590, captions at y 610–726.
- Centre x 518 (0.48 W), widths ≤ 700.

## Look (new): "Iklan Tipu vs Realiti"
A TV-shopping infomercial, taken apart.
- **Hook:** yellow starburst "SEMBUH DALAM 1 SESI!" (cash-register ding). A red rubber stamp "GIMMICK!" slams on "gimmick"
  and the sticker goes grey.
- **Harapan pesakit:** "SAKIT HILANG DALAM [1 SESI]" price tag.
- **Realistik:** "MUNGKIN?" / "REALISTIK?" chips, then a "TIDAK!" stamp on "No" (buzzer), then "MEMANG TIDAK."
- **Tempoh:** calendar "SAKIT LEBIH 6 BULAN" flips to "1 BULAN" ("atau lebih 1 bulan pun!"), then "TAK ADA CARA" and
  "hilang dalam 1 sesi" struck out on "one time".
- **Lama:** "KALAU SAKIT DAH LAMA", which stretches to "LAMAAAA" with a growing bar on "very long".
- **Skala:** a 0–10 pain scale with a needle on 7, 5, 4 (ticks), then "Bergantung pada tahap keterukan".
- **Pakar:** "FISIOTERAPIS", a 0→17 count-up "TAHUN PENGALAMAN", then "✓ SEDIA MEMBANTU".
- **CTA:** "TAK PASTI?", then the logo plate, then "✓ KAMI ASSESS" and "✓ KAMI TERANGKAN".
- **End card (3.6 s):** "BUKAN GIMMICK", "Rawatan ikut tahap sakit anda.", brand plate, a "HUBUNGI SEKARANG! WhatsApp
  017-800 8083" infomercial pill, and the location.
- **Captions:** her own words (English, plus the BM run as spoken), with key words in yellow.
- **Transitions:** at every clip change, a CRT "channel flip" (the picture squeezes to a bright line, then opens) with a
  short glitch, into A, D1 and G1. Other jump cuts alternate a 1.00 / 1.07 punch-in.

**Palette:** navy #0E1A3A, yellow #FFD60A, red #E5232B, green #1FB97A, white.

**Fonts (not used before):** Bungee (headers, stickers, numbers) and Onest 600–900 (text, captions).

## Audio
- **Voice:** each proxy is voice-prepped to -13 LUFS (`voice_prep13.sh`).
- **Music:** "Lobby Time" by Kevin MacLeod (incompetech.com), CC BY 4.0, from 1.0 s. It sits at 0.06 under the voice and
  rises to 0.7 on the end card. The credit goes in the caption.
- **SFX:** 20 cues at 0.07–0.14 (see `sfx_sources.json`).

## Preview checks
- **HyperFrames check:** passed (no errors or warnings).
- **Face audit** (`sesi-fisio-hf/face_audit.py`, full vs clean render, every 3rd frame, end card skipped): **0 / 434 frames**
  with graphics on a head.
- **Safe-zone sheet** (`tiktok_safe.py`, 10 frames): all text, cards, captions and the logo sit inside x 0.10–0.86,
  y 0.12–0.72. Only the PREVIEW watermark is in a red zone, and it is not in the final.
- **Cut check on the clean render** (voice only, re-transcribed): every line is whole, in order, with no repeat.
- **Loudness:** -13.8 LUFS integrated, peak -2.2 dBFS.

## Final checks
- HyperFrames check: passed.
- Face audit on the final: **0 / 434 frames**.
- Safe-zone sheet on the final (10 frames): clean.
