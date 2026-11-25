# Sakit bahu & dry needling (skit): edit notes

Source: 5 clips VID-20261125-WA0013…WA0017 (720x1280). Patient (black shirt) asks; therapist (blue scrubs) answers.
Preview: 38.7 s, 540x960, watermark. Final: `python render_skit.py <raw> <work> <build> <out.mp4> --final` (1080x1920).

## Cut
| Line | Clip | Kept |
|---|---|---|
| L1 hook | WA0013 | "Saya nak tanya, saya punya bahu ni kan, dia … sakit. Kadang-kadang saya dah pergi urut macam-macam, lepas tu dah datang balik. Kenapa?" |
| L2 | WA0014 | "Mungkin ada trigger point dalam otot anda. Pernah tak dengar dry needling?" |
| L3 | WA0014 | "Dry needling? Itu jarum lah." |
| L4 | WA0015 | "Oh jarum yang cucuk yang masuk ubat tu ke?" |
| L5 | WA0015 | "Oh bukan, ni jarum halus … rangsang otot … kurangkan ketegangan otot." |
| L6 | WA0016 | "So lepas dah cucuk jarum tu, dia akan terus sembuh ke macam mana?" |
| L7 | WA0016 | "Oh bukan, kita kena kenal pasti punca … buat dulu dry needling …" |
| L8 | WA0017 | "Oh, saya ni kan cucuk sekali dah boleh terus jadi macam Iron Man." |
| L9 punchline | WA0017 | "Kalau macam tu saya lama dah jadi Iron Woman." + 0.9 s reaction |

Removed: the name at the start of WA0013; the WA0013 retake "So, mungkin dia ada trigger point…" (re-done in WA0014);
the stutter "dah kira-kira"; the false start "iron" in L8; all pauses over 0.35 s.

## Graphics / SFX
- Hook chips: SAKIT BAHU → DAH URUT MACAM-MACAM → TAPI DATANG BALIK?
- TRIGGER POINT DALAM OTOT; big "DRY NEEDLING?" title; JARUM?! → JARUM CUCUK… / MASUK UBAT?
- ✕ BUKAN SUNTIK UBAT + 4 steps (jarum halus, cucuk di otot, rangsang otot, kurang ketegangan), stacked below the therapist's chin (v3: step 4 was on her face)
- TERUS SEMBUH? → ✕ BUKAN TERUS SEMBUH, ✓ KENAL PASTI PUNCA, ✓ DRY NEEDLING DULU
- JADI IRON MAN? (riser) → IRON WOMAN title + 💪😂, punch-in + shake, impact + sparkle
- Music (v2, skit_music.py): playful comedy bed, 118 BPM swung, marimba + pizzicato bass + snaps + shaker; stops after
  "Iron Man" (clock ticks only), "ta-da" stab on "Iron Woman", groove returns for the end card. Ducked under the voice.
- Pop on each chip, swoosh at clip changes, Urban end card (WhatsApp, Taman Mount Austin, Johor Bahru)
- Framing: zoom toward whoever speaks (face positions measured by hand; profile faces defeat the detector).

## To confirm
- L1 word before "sakit" sounds like "selalu"/"scrub…" and is unclear: hidden in the captions, audio kept.
