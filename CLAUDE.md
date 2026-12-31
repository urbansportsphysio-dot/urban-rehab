# Urban Rehab — video editing workspace

Videos are made with HyperFrames (skills in `.claude/skills/`). One folder per video.

House formats (owner's choice):
- **Tips / education videos (from 2026-12-29):** the simple minimal kinetic-type edit from `sakit-bahu/`. Use the `urban-minimal-type` skill (`.claude/skills/urban-minimal-type/`) for every new tips video unless the owner asks for another style.
- Paper collage + typewriter (`physio-otot-tegang-v3/`, skill `urban-paper-collage`): the earlier house format, use it only when the owner asks for it.
- Patient testimonials: the clean review-card look from `testimoni-kim/` (blur the patient's face if asked: `urban-minimal-type/kit/scripts/face_blur.py`).

Standing preferences from the owner (apply to every video):
- Keep the house format, but no two videos may look the same: change the accent colour, icons, beat layout and music each time (paper collage: illustration, collage photos, paper seed) — check and update `DESIGN-LOG.md`.
- Never cover the speaker's face with animation or text.
- Keep text inside the TikTok + Instagram Reels safe zone.
- Background music always, but the voice must stay clearly on top.
- Cut repeated takes and awkward pauses; open with the strongest hook.
- Use good-quality sound effects, placed where something happens on screen.
- Show a preview before the final render.
- Thumbnails: the owner's "FISIO BERSAMA URBAN" episode format (face on top, dark fade, series name, two-line white + orange headline, no episode number) — see the `urban-paper-collage` skill, Thumbnail section (shared by every format).
- Every final video opens on its 9:16 thumbnail for 0.4 s and carries it as embedded cover art (owner, 2026-12-31): after the delivery render and the covers, run `.claude/skills/urban-paper-collage/kit/thumbnail/prepend_cover.sh <project>/renders/<name>-final.mp4 <project>/thumbnail/cover_916.jpg`. Draft previews stay without it.
- Reply to the owner in simple Bahasa Melayu; don't ask technical questions.
