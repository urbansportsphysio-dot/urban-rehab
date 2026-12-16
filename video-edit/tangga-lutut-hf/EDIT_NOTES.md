# "Sakit lutut bila turun tangga?" (HyperFrames), edit notes

**Status:** PREVIEW v2 sent (16 Dec 2026). FINAL rendered after the client said "Render final" (no changes from preview v2).

**v2 (client: "Ayat perasan tak tu ada ulang 2 kali, so buang yg repeat. Lepastu letak transition setiap video"):**
- WA0011 has the question twice: "Perasan tak kalau anda…" (0.8-1.95, trails off), then the full take "(pe)rasa tak kalau anda
  tengah turun tangga, tiba-tiba lutut kadang-kadang akan rasa sakit" (2.5-6.0). Only the second take is kept.
  v1 had wrongly joined the two into one sentence.
- Hook B-roll now WA0010 1.30-5.30 so "lutut" still lands on the knee grab. LED counts 2 → 1 → G.
- A "lift drop" transition at every cut, on the video layer: the outgoing shot whips up with blur (0.16 s), the next
  rises in from below (0.22 s), plus a quiet whoosh (0.12). The end card cut whips too.

## Source (Drive folder 1aO2SKWYux8QgWNNFszG3h9H5pJG_w7ga)
All clips are 720x1280 30 fps with -90° rotation. Proxies are 1080x1920 (lanczos + unsharp). The talk clips are
levelled to -13 LUFS (voice_prep with I=-13, TP=-1).

| Clip | Content | Audio |
|---|---|---|
| WA0010 | patient walks down the clinic's front steps, grabs his knee, bends over, walks off | room tone ("Terima kasih kerana menonton!" invented) |
| WA0011 | physio: the question | speech |
| WA0012 | physio: thigh muscle controls the knee | speech |
| WA0013 | physio: pain / swelling -> pressure ("tapi kalau lutut kita ni ada" said twice) | speech |
| WA0014 | physio: come for a check | speech |
| WA0015 | physio: book / follow / comment CTA | speech |

Transcript (faster-whisper large-v3, `words.json`; to confirm with the client):
- WA0011: "Perasan tak kalau anda… [restart] (Pe)rasa tak kalau anda tengah turun tangga, tiba-tiba **lutut(?)** kadang-kadang
  akan rasa sakit?"
  - Whisper heard "tutup misi" / "dia berutut mesti". The on-screen hook says "lutut".
- WA0012: "Sebenarnya bila kita turun tangga, otot peha kita ni akan bantu untuk kawal kita punya pergerakan lutut tu lah."
- WA0013: "Tapi kalau lutut kita ni ada sakit ataupun ada bengkak ke apa, memang lah bila kita turun tangga, lutut kita akan
  ada banyak pressure, so akan menyebabkan lagi sakit lah."
- WA0014: "So kalau sakit lutut ni bila nak turun tangga tu mengganggu aktiviti harian anda, boleh datang untuk check dan
  kita **(? 'pergi tempat')**." The last words are unclear, so the caption stops at "check".
- WA0015: "Boleh tekan link dekat bio untuk book appointment. Kalau nak lebih banyak tips lebih menarik boleh follow kita
  punya account. Kalau anda ada sakit lutut boleh komen juga dekat bawah."

## Edit (32.7 s)
| Film | Seg | Clip | Source | Note |
|---|---|---|---|---|
| 0.00-4.00 | hook | WA0010 | 1.30-5.30 | WA0011 2.47-5.95 (second take only) as voice-over; "lutut" lands on the knee grab |
| 4.00-8.75 | otot peha | WA0012 | 0.70-5.45 | |
| 8.75-16.30 | pressure | WA0013 | 3.05-10.60 | first take of "tapi kalau lutut kita ni ada" cut |
| 16.30-21.50 | datang check | WA0014 | 0.60-5.80 | |
| 21.50-29.22 | CTA | WA0015 | 0.68-8.40 | |
| 29.22-32.72 | end card | | | lift doors |

The WA0011 talking shot is not shown: its question plays over the patient on the steps as the hook.

## Look: "Panel Lif" (lift control panel), new
- **Hook:** amber LED floor display counts 3 → 2 → 1 → G as he walks down, then flips red "⚠ LUTUT!" on the grab.
  Text in the lower band: "Perasan tak… / Turun tangga, / lutut [SAKIT?]".
- **WA0012:** "▼ TURUN TANGGA" LED tag + steel card with a leg diagram (thigh glows, knee bends) and "OTOT PEHA = brek /
  bantu kawal pergerakan lutut".
- **WA0013:** SAKIT / BENGKAK chips; a lift "BEBAN LUTUT" load meter fills 40 → 60 → 70 → 100% and flips to
  "LEBIH MUATAN!".
- **WA0014:** call panel "● PANGGIL FISIO / Ganggu aktiviti harian? Datang check" with a round lift button that lights
  on "check".
- **WA0015:** "TEKAN BUTANG" + three lift buttons BOOK (link di bio) / FOLLOW (lagi tips) / KOMEN (di bawah), each lit
  as it is said.
- **Captions:** Red Hat Display 800 40px on a dark steel plate with an amber underline, lower band (y 1104+, x 120-780).
- **End card:** hard cut to closed brushed-steel lift doors, LED "1 → G" + ding, doors open on "Turun tangga / tanpa sakit
  lutut.", brand pill, WhatsApp pill, location.
- Palette: panel #14171B, steel #A9B1BB, LED amber #FFB020, red #FF3B30. Fonts (new): Share Tech Mono, Red Hat Display.

Mine, to confirm with the client: "OTOT PEHA = brek" (metaphor), the load-meter numbers, "LEBIH MUATAN!".

## Audio
- Music: "Life of Riley" by Kevin MacLeod (incompetech.com), CC BY 4.0, from 0 s. 0.06 under the voice, 0.8 on the end card.
- 20 SFX cues (`sfx_sources.json`), quiet (0.12-0.32). New Sonniss: lift button, mechanical click, lift door, chime.

## QA (preview)
- HyperFrames check: 0 errors, 0 warnings. 1 info "text_over_face" at 9.39 s is a false positive (the caption is on the
  chest, below the chin; checked on the frame).
- Face audit (selfie_multiclass, full film): 0 of 328 frames (v2). (v0 had 2 hits when the lift doors closed over the
  speaker; the end card now starts on closed doors.)
- Safe-zone sheet: all text in y 288-1248, x 120-888 (x ≤ 780 below y 840).
- Loudness (v2): -13.9 LUFS, peak -1.6 dBFS.

## QA (final)
- `UrbanRehab_LututTangga_FINAL.mp4`: 1080x1920 30 fps, 32.75 s, x264 CRF 16 (render -q delivery, then encode.sh).
- HyperFrames check: passed, 0 errors, 0 warnings.
- Loudness -13.9 LUFS, peak -1.6 dBFS.
- Face audit: 0 of 328 frames.
- Safe-zone sheet: clean.
