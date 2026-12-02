GOAL:    Viewer with tight muscles stops scrolling, learns massage alone is not the fix, and comments below.
OUTPUT:  HyperFrames, 1080 x 1920 (9:16), 30 fps
TIME:    25.3 s x 30 = 759 frames. Talk 0–23.8 s, end hold 23.8–25.3 s.

LOOK — "Kinesio tape" (design #1 in ../DESIGN-LOG.md)
  medium:  every word that is not a caption sits on a strip of kinesiology tape that is
           applied to the screen (unrolls left→right), never faded in.
  tape:    coral #FF4D5E (accent: the one word that matters per beat), ink #15161A (neutral lines),
           paper #F4F1EA (secondary notes, ink text). Fabric weave = repeating-linear-gradient
           118°, 7% white, 2px/7px. Radius 12 px. Shadow 0 10px 22px rgba(0,0,0,.35).
           Each strip rotated between -3° and +2°, left-aligned at x = 120.
  type:    tape titles Archivo Black, uppercase, tracking -1%, 52–100 px.
           captions Montserrat 800, 62 px, white, 10 px #111 stroke (paint-order), active word coral.
  footage: real clinic footage, no CSS filters.

LAYOUT (face never covered)
  face band     y 690–1000 (measured on all five takes)  → nothing drawn there
  graphics band y 300–660, x 120–888 (TikTok/IG safe)
  captions      y 1120–1240 (bottom ≤ 1248)

MOTION
  apply:   clip-path inset 100%→0 from left, 0.30 s expo.out; rotation settles 3° in 0.4 s power4.out
  peel:    rotation +7°, y -36, opacity 0, 0.20 s power3.in
  punch:   hard scale jumps on the speaker's wrapper (1.00 → 1.10–1.14) around the face, on emphasis words
  stagger: second strip starts when the first is 40% applied

SHOTS
  0.00–3.60  HOOK   "DAH KERAP MASSAGE" (ink) + "TAPI MASIH TEGANG?" (coral) already on frame 0;
                    coral strip shudders on "tegang" (1.72); punch 1.12 on "massage" (3.12).
  3.60–8.06  MYTH   hard cut + swish. "MASSAGE" (ink, 100px); coral X slaps across it on "semestinya" (4.40)
                    with tape rip; paper note "TAK SEMESTINYA CUKUP" (5.6). Punch on "ketegangan" (7.2).
  8.06–12.56 CAUSE  coral tape wipe covers the cut (whoosh). "PUNCA SEBENAR:" + load meter
                    KURANG GUNA ↔ OVERUSE; marker slams left on "kurang bekerja" (9.98, pop),
                    then right on "overuse" (11.90, tape rip) and punch 1.14.
  12.56–18.92 FIX   dip cut + whoosh. "FISIOTERAPI" coral (13.56); ticks draw on "CARI PUNCA" (15.18)
                    and "BAIKI PERGERAKAN" (17.04).
  18.92–25.3 CTA    ink tape wipe + swish. "OTOT TEGANG?" (19.1); speech bubble "KOMEN KAT BAWAH" with
                    arrow down on "komen" (20.76, pop); end hold on last frame with
                    "KAMI BANTU ANDA" coral + impact (23.8).

SOUND
  voice: cleaned (HPF 85 Hz, 3:1 comp), -16 LUFS, TP -1.5 dB — the clock.
  bed:   MusicGen instrumental, volume 0.11 under voice, rises to 0.35 on the end hold, 1.2 s fade out.
  sfx:   one lane, 3–6 dB over the bed, peaks one frame after the picture; whooshes rotate 2 takes.

BANNED: dark void, glow/neon, purple-blue gradients, glass cards, everything centred, fade+slide-up on
        every element, cream paper + serif, numbered labels, logo in a corner, anything over the face,
        text outside the platform safe zone.

QA: 0.0 (thumbnail has hook text), 1.8, 4.6, 6.0, 10.2, 12.2, 15.5, 17.5, 21.0, 24.5 — face clear,
    text inside safe zone, readable at 360 px.
