# Review — draft (house format: paper collage)

Topic: berat badan & sakit lutut. 4 takes → 26.6 s talk + 3.9 s brand end card = 30.5 s.

## Edit
- Order: WA0010 (hook question) → WA0009 (1 kg → 3-4 kg fact) → WA0012 (jaga berat badan) → WA0011
  (kurangkan tekanan lutut) → WA0012 (slow-slow, BMI normal) → WA0011 (CTA: tips di bio / follow).
- Cut: leading silences, a dangling "so", a 0.4 s pause, the fluffed line "So kita kena slow-slow kawan kita
  punya…", the repeated "Sebab tu lah". Jump cuts inside a take are hidden by a reframe.

## Measured, not heard
- check: 0 errors. Kept: "= 3-4 KG" and "FOLLOW!" touch the YouTube Shorts right margin only (TikTok/IG clear);
  highlighter uses a negative z-index inside an isolated span by design.
- Mix: -15.8 LUFS, peak -1.0 dB; voice ~ -17 dB mean, music ~ -31 dB under it.

## Notes
- Hook cut-out: a pink exercise ball next to the hip was keyed out (cut_hook_clean.webm); tiny edge
  remnants may show for a frame or two.
- Whisper wrote "perisian" for "pressure" and "artis" for "tips"; captions corrected by hand.
- Music: MusicGen "warm jazzy lo-fi … rhodes … brushed snare … 82 bpm", seed 37, looped with a crossfade to 34 s.

## Revision 1 (owner: keep graphics off the therapist's face, louder voice, softer effects)
- Face measured on every 3rd frame of the draft (OpenCV face detector) per beat, plus ~90 px for hair and
  ~50 px for the chin. Moved clear of it: hook knee drawing (now beside/above with the speaker lowered
  80 px), "= 3-4 KG" block (speaker lowered 60 px), chest slips and "JAGA BERAT BADAN" (below the chin),
  "slow-slow" + staircase and "BMI normal" + tick (below the chin).
- Voice re-normalised from -16 to -13 LUFS; every sound effect at 60 % of its old level (~ -4.4 dB);
  music bed 0.14 → 0.12. Mix now -13.5 LUFS, peak -1.0 dB; voice ~ -15 dB mean, music ~ -32.5 dB.

## Delivered
- renders/lutut-berat-badan-final.mp4 — 1080×1920, 30 fps, H.264/AAC, 30.5 s, -13.5 LUFS, peak -1.0 dB (render --quality delivery).
