# Jangan abaikan sakit (Ms Yamuna, set 3), HyperFrames

**Status:** FINAL v3 (17 Dec 2026): `UrbanRehab_JanganAbaikanSakit_FINAL.mp4`, 1080x1920 30fps, x264 CRF 16, 25.5 s, -13.8 LUFS, peak -2.5 dBFS.
QA: check passed, no watermark, face audit 219 frames **0 frames**, safe-zone sheet clean. A Whisper pass over the clean render reads:
"Kena ingat, sakit ni tidak boleh di-ignore. Jangan tunggu. Untuk rawat sakit ni, kita mesti kena cari profesional. Kita periksa dulu ...
ke gym. So remember, not just train hard but train smart. Kalau anda berada di Johor Bahru ... Kami sedia membantu anda."

## v3 (client: "Berada dalam kesakitan tu tak habis ayat tu")
- The source WA0017 itself stops mid-sentence: "...jangan berada dalam kesakitan sepanjang-" and the recording ends at 13.63 s.
  So segment A now ends after "Jangan tunggu." (9.82-11.22; "tunggu" fades out by 11.14, "atau" starts at 11.28).
  Caption A: "Jangan tunggu." The no-stopping sign pulse moved to 10.80.
- B now starts at 4.62 (was 3.92). 3.86-4.06 was a leftover "So" (Whisper on that slice alone: "So..."), followed by a 0.6 s pause
  before "untuk" at 4.68.
- Edit: HK 0.60-3.66, A 9.82-11.22, B 4.62-7.52, C 0.00-4.96, D 0.36-4.50, E 4.00-9.40; end card 3.6 s.

## v2 (client: "Ada ayat yg terpotong, check balik")
- B ended at 7.30 and clipped "profesional" (Whisper on the render heard "profession", p 0.37). The waveform shows "-nal" runs to ~7.46
  and "So" starts at 7.66, so B now ends at 7.52.
- C ended at 4.84, inside the tail of "gym" (energy to ~4.90; "Thank" starts at 5.30), so it now ends at 4.96.
- A now ends at 13.28 so the tail of "sakit" is kept. 13.32 already caught the "s" of "sepanjang" (heard as "sakit itu").
- HK now ends at 3.66 (was 3.62) so "-ignore" has room.
- Edit table below lists the v1 source ranges.

Earlier: PREVIEW v1 (17 Dec 2026): `UrbanRehab_JanganAbaikanSakit_PREVIEW.mp4`, 540x960, 27.8 s, -13.9 LUFS.
QA: hyperframes check passed (0 errors, 0 warnings); face audit 242 frames, **0 frames** (end card skipped); tiktok_safe sheet clean.

Drive folder 1ImYlf9zD4ppmtC8THbaKDmqlawvhkYF1 ("Ms yamuna 3"): WA0016-WA0019, all portrait 720x1280 (three stored 1280x720
with -90 deg rotation). The physio is seated in front of the clinic sign and a spine model. Each clip is a separate closing line.

## Transcript (faster-whisper large-v3, `words.json`)
- WA0016: "Tapi kena ingat, sakit ni tidak boleh di-ignore. So, untuk rawat sakit ni, kita mesti kena cari profesional. So, untuk sakit ni, tolong datang ke kita."
- WA0017: "So, remember, always you have to seek for a professional advice. Kalau anda berada di Johor Bahru, datang ke Urban Sports & Rehab Centre. Kami sedia membantu anda. So, jangan tunggu atau jangan berada dalam sakit sepanjang[...]"
- WA0018: **English**: "So remember, not just train hard but train smart. Thank you." With language=ms, Whisper translated it to
  "bukan hanya belajar keras tetapi belajar bijak"; language=en and auto both give "train hard / train smart" (p 0.98-1.0).
- WA0019: "Kita periksa dulu dan akan bantu anda untuk return to sport atau ke gym. Thank you."
- The clip ends mid-word on "sepanjang" (WA0017), so the edit stops at "dalam sakit".

## Edit (27.8 s = 24.2 s body + 3.6 s end card)
| Seg | Clip | Source | Line |
|---|---|---|---|
| HK | WA0016 | 0.60-3.62 | Kena ingat, sakit ni tidak boleh di-ignore. |
| A | WA0017 | 9.82-13.22 | Jangan tunggu, atau jangan berada dalam sakit. |
| B | WA0016 | 3.92-7.30 | Untuk rawat sakit ni, kita mesti kena cari profesional. |
| C | WA0019 | 0.00-4.84 | Kita periksa dulu dan akan bantu anda untuk return to sport atau ke gym. |
| D | WA0018 | 0.36-4.50 | So remember, not just train hard but train smart. |
| E | WA0017 | 4.00-9.40 | Kalau anda berada di Johor Bahru, datang ke Urban Sports & Rehab Centre. Kami sedia membantu anda. |

Cut as repeats: "seek for a professional advice" (= "cari profesional"), "untuk sakit ni, tolong datang ke kita" (= the CTA),
"Thank you" / "Terima kasih", the cut-off "sepanjang", and the leading "Tapi" / "So".
Every cut changes clip, so every cut has a whip-pan transition (x ±110, scale 1.22, blur 22 px, 0.18 s), with a car pass-by
or whoosh. Each segment pushes in 1.00 -> 1.04 on an inner layer (origin on the head top).

## Look: "Papan Tanda Jalan" (Malaysian road signs), new
- Hook: "Kena ingat," + yellow diamond warning sign "! SAKIT" (drops on "sakit") + "tak boleh" + red prohibitory sign "IGNORE" struck through (on "di-ignore"). No caption: the signs say the line.
- A: no-stopping sign (blue disc, red ring, red X) + white plate "JANGAN TUNGGU".
- B: green direction sign "[RAWAT] SAKIT", the arrow blinks like an indicator on "cari", then "PROFESIONAL" plate.
- C: green gantry "1 PERIKSA DULU" with exit tabs "KELUAR 2 RETURN TO SPORT" and "KELUAR 3 GYM".
- D: white plate "Bukan sekadar / LATIH KERAS" (dims) + green plate "tapi / LATIH BIJAK" with a yellow check.
- E: blue town sign "JOHOR BAHRU" + "SEDIA BANTU ✓" tab, white plate with the logo "Urban Sports & Rehab Centre ↑".
- End card: asphalt with a moving yellow lane line; green sign "Sakit? Jangan abaikan. / URBAN SPORTS & REHAB CENTRE",
  WhatsApp plate, location, "Link di bio".
- Captions: dark plate with a yellow dashed road-marking underline; y 548 on WA0016/17, y 670 on WA0018/19. D keeps her
  English words ("train hard / train smart"); the signs carry the BM.
- Palette: asphalt #1E2023, yellow #FFC20E, green #00704A, blue #0B4EA2, red #D7262E. Fonts (new): Overpass, Overpass Mono.

## Heads (`track_*.json`, HeadSeg every 0.5 s)
WA0016 x 154-687 y 664-1504; WA0017 x 132-645 y 666-1510; WA0018 x 217-677 y 782-1504; WA0019 x 175-683 y 781-1544.
Her long hair makes the boxes tall, so all graphics sit in the top band (y 296-530, or to 650 on WA0018/19).

## Audio
- Voice: voice_prep (-13 LUFS, TP -1) per clip.
- Music: "Exhilarate" by Kevin MacLeod (incompetech.com), CC BY 4.0, at 0.06 under the voice and 0.8 on the end card.
- SFX (`sfx_sources.json`), 20 cues at 0.08-0.35: metal sign plate, turn-signal ticks on the arrows, car pass-by on the transitions.

## Build
```
python build.py $P --clean && hyperframes render -q draft -c index_clean.html -o clean.mp4 && rm $P/index_clean.html
python build.py $P --preview && hyperframes render -q draft -o raw.mp4
bash ../bangun-pagi-hf/encode.sh raw.mp4 UrbanRehab_JanganAbaikanSakit_PREVIEW.mp4 540 960 20 -13.8
```
