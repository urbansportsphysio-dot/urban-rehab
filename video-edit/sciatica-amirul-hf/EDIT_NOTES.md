# "Sakit pinggang macam kena electric shock sampai ke kaki: sciatica ke?" (Amirul)

**Status:** FINAL. `UrbanRehab_SciaticaAmirul_FINAL.mp4`: 1080x1920, 30 fps, x264 CRF 16, 50.6 s, -13.9 LUFS, peak -1.8 dBFS.
The client approved the preview with "Render final". Rendered `-q delivery` with no watermark (`id="wm"` count 0).

**Source:** Drive folder `1clNMJx2GqrWxgn_gIVcZTA10R4GPhLf4` ("Sciatica amirul"), four 720x1280 phone clips (WA0018-21,
8.7 / 19.6 / 17.5 / 16.7 s). The physio stands in the gym, full body, holding a small mic at his chin.

## Transcript
faster-whisper large-v3, `language=ms` (language detection: ms 0.88-1.0), word timestamps.
- With a medical prompt, Whisper invented "Terima kasih kerana menonton" on WA0020, so the no-prompt pass is used there.

**WA0018**
> "Kalau anda pernah rasa sakit daripada pinggang dan anda rasa macam electric shock sampai ke kaki, adakah itu sciatica?"

**WA0021**
> "So sciatica ni maksudnya kita punya saraf, dekat kita punya sciatic nerve tu adalah tersepit. [Kerana…] Ada orang, dia tak
> ada rasa electric shock, tapi dia rasa kebas, ataupun dia rasa kaki dia rasa tak selesa, rasa sengal-sengal ataupun rasa
> lemah dia punya kaki."

**WA0020**
> "Tapi tak semua sakit sciatica tu disebabkan oleh saraf tersepit lah. Kadang-kadang kita rasa electric shock tu disebabkan
> oleh slip disc, ada saraf lain tersepit. So tu perlukan pemeriksaan daripada pakar dulu untuk tahu apa sebenarnya
> condition tu."

**WA0019**
> "So kalau anda nak tahu anda punya sakit ni adalah sciatica ataupun bukan, boleh datang ke Urban Sports & Rehab Centre
> untuk dapatkan rawatan dan dapatkan pemeriksaan dengan segera. Boleh follow juga kita punya account untuk lebih banyak
> aktiviti yang lebih menarik. Kita akan post banyak-banyak video berkenaan tentang sakit yang lain jugalah. Boleh komen
> kat bawah kalau anda ada sebarang soalan."

**Unsure words** (to check with the client):
- WA0021 "**Ada orang**, dia tak ada rasa…" (Whisper: "dia orang" / "sekarang diorang")
- WA0020 "disebabkan oleh **saraf** tersepit" (Whisper: "salah" / "sahara")
- WA0020 "**slip disc**" (Whisper: "sleep disk")
- WA0020 "ada **saraf lain** tersepit" (Whisper: "salah-salah lain" / "sasaran lain")

## Edit (film timeline, 46.9 s + 3.6 s end card = 50.5 s)
Story order: WA0018 → WA0021 → WA0020 → WA0019. The hook is the opening question (WA0018).

| Seg | Clip | Source | Line |
|---|---|---|---|
| HK | WA0018 | 0.60–6.84 | "Kalau anda pernah rasa sakit … adakah itu sciatica?" |
| A1 | WA0021 | 2.08–6.38 | "Sciatica ni maksudnya … sciatic nerve tu adalah tersepit." |
| A2 | WA0021 | 6.94–15.14 | "Ada orang, dia tak ada rasa electric shock … rasa lemah dia punya kaki." |
| B1 | WA0020 | 2.94–9.06 | "Tapi tak semua sakit sciatica … disebabkan oleh slip disc," |
| B2 | WA0020 | 9.42–11.50 | "ada saraf lain tersepit. So tu" |
| B3 | WA0020 | 11.80–16.04 | "perlukan pemeriksaan daripada pakar dulu untuk tahu apa sebenarnya condition tu." |
| C1 | WA0019 | 0.36–7.22 | "So kalau anda nak tahu … dapatkan pemeriksaan dengan segera." |
| C2 | WA0019 | 8.96–17.86 | "Boleh follow juga … kalau anda ada sebarang soalan." |

**Cut:**
- WA0021's leading "So" pause
- the half word "kerana"
- the 1.8 s pause in WA0019
- the pauses inside WA0020
- WA0020's 3 s of silence at the start

**Cut check:** every piece was transcribed on its own (padded with 0.3 s silence). All words are whole.

## Framing
He stands centred.
- **Head:** the MediaPipe head union (`head_union.py`, 4 fps) stays above y 726. The union also catches the dark ceiling
  band, so it reads y 0–726.
- **Layout:** everything readable sits below the head.
  - Cards: y 760–1056.
  - Captions: y 1080–1240.
- **Width:** below y 840, TikTok's like/share column starts at x 780, so cards and captions span x 128–772 (644 px).
- **Logo:** top-left (119, 222).

## Look (new): "Litar Saraf"
A printed circuit board.
- **Hook:** PINGGANG node → copper trace → KAKI node. A cyan spark runs down the trace on "electric shock" (zap), with the
  chip "⚡ ELECTRIC SHOCK", then "SCIATICA?" on the question.
- **Maksud:** "SCIATICA =": the trace (SARAF SCIATIC) runs between two vertebra chips. They clamp it on "tersepit": the
  trace turns red and a "TERSEPIT!" tag appears (arc crackle).
- **Simptom lain:** LEDs. "ELECTRIC SHOCK" is struck out, then KEBAS, TAK SELESA, SENGAL-SENGAL and KAKI LEMAH light one
  by one (ticks).
- **Punca:** "TAK SEMUA SAMA", then three components on a bus: SARAF TERSEPIT, SLIP DISC, SARAF LAIN.
- **Periksa:** "PERIKSA DENGAN PAKAR DULU", a diagnostic panel with a scan bar, then "✓ TAHU PUNCA SEBENAR".
- **CTA:** "SCIATICA ATAU BUKAN?", logo plate, then + RAWATAN, + PEMERIKSAAN, SEGERA!
- **Sosial:** FOLLOW (pressed), VIDEO, KOMEN ▼ rows.
- **End card (3.6 s):** a trace completes, then "LITAR LANCAR ✓", "Rawat punca sciatica anda.", brand plate, WhatsApp and
  location. Everything sits above y 920.
- **Captions:** his own words, with key words in cyan.
- **Transitions:** at every clip change (into A1, B1 and C1), a power flicker out and a bright wipe in, with a zap or
  glitch. Other jump cuts alternate a 1.00 / 1.06 punch-in.

**Palette:** PCB green #0B2B22, copper #E39A4C, cyan #3DF2FF, LED red #FF3D3D, silver #D5DEDA.

**Fonts (not used before):** Orbitron 700/900 and Kanit 500–800.

## Audio
- **Voice:** each proxy is voice-prepped to -13 LUFS.
- **Music:** "Voltaic" by Kevin MacLeod (incompetech.com), CC BY 4.0. It sits at 0.05 under the voice and rises to 0.6
  on the end card. The credit goes in the caption.
- **SFX:** 25 cues at 0.06–0.12, including two new Sonniss GDC sounds (zap, arc). The arc was high-passed at 300 Hz to
  remove its mains hum: pyin found 80–180 Hz voicing in 26/26 frames before the filter and 0/26 after. See
  `sfx_sources.json`.

## Preview checks
- **HyperFrames check:** passed (no errors or warnings).
- **Face audit** (full vs clean render, every 3rd frame, end card skipped): **0 / 469 frames** with graphics on a head.
- **Safe-zone sheet** (`tiktok_safe.py`, 10 frames): all text, cards, captions and the logo are inside. Only the PREVIEW
  watermark is in a red zone.
- **Loudness:** -13.9 LUFS, peak -1.8 dBFS.

## Final checks
- HyperFrames check: passed.
- Face audit on the final: **0 / 469 frames**.
- Safe-zone sheet on the final (9 frames): clean.
