# Fight Night: "Jadi fisio bulan Disember... appointment back-to-back be like..."

Drive folder 1KAURPIxaDH3WiKGYIyidkO9hDaMfBmVO.

- **WA0057** (720x1280, 17.4 s): the skit.
- **WA0059**: reference reel (boxer's-corner gag, "You're in the beauty industry in December / Appointments be like...").
  Its song (Eminem "Lose Yourself") is copyrighted and not used.

## Transcript
WA0057 has no real speech. faster-whisper large-v3 only produced "Terima kasih kerana menonton" and "Thank you", both
invented on room tone (`words.json`), so the clip audio is muted and the video runs on music + SFX.

## Edit (14.91 s)
| Seg | Source | Rate | Film | Content |
|---|---|---|---|---|
| AB | 1.15-5.45 | 1x | 0.00-4.30 | door opens, walks out, flings clipboard, collapses on stool |
| C | 5.45-11.65 | 1.25x | 4.30-9.26 | the corner: towel, shoulder rub, water, fanning |
| DE | 11.65-17.30 | 1x | 9.26-14.91 | stands, back into the room, door closes, CTA |

The 1.15 s of closed door at the start is cut, so the door opens on frame 1.

## Look: "Fight Night" boxing broadcast (new)
Alfa Slab One + Teko; black #0B0B0D, gold #F5B700, red #E1062C.

1. **Hook card:** POV / ROUND 9 · TAMAT / "Jadi fisio bulan Disember...". Bell at the door opening.
2. **Second card:** "Appointment back-to-back be like..." (URBAN FIGHT NIGHT).
3. **Corner:**
   - Broadcast bar: SUDUT MERAH FISIO URBAN / REHAT 0:30 -> 0:00 / PESAKIT 9/18.
   - CORNER CREW checklist: Tuala, Urut bahu, Air, Kipas, ticked on each action.
4. **ROUND 10 / FIGHT!** when he stands up: bell, crowd and punch.
5. **CTA:** "Slot Disember / cepat PENUH! / WhatsApp 017-800 8083 / brand" above the URBAN poster on the closed door.
   The poster is left clear; HF's face check reads its figures as a face.

## Audio
- Music: Movement Proposition (Kevin MacLeod, CC BY 4.0) at 0.5.
- 14 SFX: Sonniss bell and crowd, plus house punch, whoosh, pop, thud, swipe and impact. See `sfx_sources.json`.
  The bell and crowd show 0.00 pyin voicing.

## QA (preview)
- `hyperframes check`: 0 errors, 0 warnings.
- Face audit: 150 frames, 0 with graphics on a head.
- tiktok_safe sheet: all text inside x 0.10-0.86, y 0.12-0.72.
- Preview: 540x960, -14.0 LUFS, peak -2.1 dBFS.

## Final
- `UrbanRehab_FightNight_FINAL.mp4` (scratchpad/out): 1080x1920 30fps, x264 CRF 16, 14.93 s.
- Loudness -14.0 LUFS, peak -2.1 dBFS. No PREVIEW watermark.
- QA: check passed, face audit 0/150 frames, tiktok_safe sheet clean.
