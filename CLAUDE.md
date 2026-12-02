# Urban Sports & Rehab Centre: video editing repo

Client: Urban Sports & Rehab Centre, Taman Mount Austin, Johor Bahru. WhatsApp 017-800 8083 (wa.me/60178008083).
Each project lives in `video-edit/<project>/` with its renderer, `EDIT_NOTES.md` and, when asked, `CAPTIONS.md` or `TIKTOK.md`
plus a cover script. Raw footage comes from Google Drive folders (`gdown --folder <url>`). Keep footage and renders in
the scratchpad, never in git. Reply to the client in Malay.

## Workflow (every new video)
1. Download, probe, and transcribe (faster-whisper large-v3, word timestamps). If the clips have no real speech, say
   so. Whisper invents "Terima kasih" / "Thank you for watching" on room tone. Flag any word it is unsure of to the client.
2. If the folder has a reference reel (a screen recording of another account), follow its structure and cut timing.
   Write all on-screen text in Malay (BM) unless told otherwise. English is used only for Healing Mic YouTube.
3. Cut repeats and awkward pauses, find a strong hook, and add motion graphics and SFX on the beats.
4. **Preview only** (540x960, "PREVIEW" watermark) until the client says **"Render final"**. Final is 1080x1920 30fps,
   x264 CRF 16, about -14 LUFS.
5. After the final, the client usually asks for a TikTok caption and thumbnail. Make both covers:
   - 1080x1440 (3:4, the clinic's usual cover)
   - 1080x1920 (9:16, same as the video; key text inside the centre 3:4 band)
   Use a sharp, proper frame for the cover (not a motion-blurred or mid-grimace one).
6. Commit on the session branch. Pushing to GitHub has been failing (no app access); say so briefly.

## Client preferences
- Graphics and text big and bold, but **never on a face**. Run the MediaPipe head-mask audit (`HeadSeg` in
  `video-edit/podcast-amirul-shorts/render_short.py`, model `selfie_multiclass.tflite`) and report "0 frames".
- Skits and funny content: **no background music** by default. The client adds their own sound in TikTok. Keep the
  SFX (pop, swoosh, ding, impact...) at mix level. Podcast shorts: background music, fairly loud.
- Healing Mic podcast: captions in BM, except English for the YouTube full episode.

## TikTok safe zone (house format since 2 Dec 2026, applies to every vertical video)
TikTok crops ~9% off each side on tall phones, and its UI covers the top ~12%, the bottom ~28% and the right
like/share column. **All text, chips, captions and logos must sit inside x 0.10–0.86, y 0.12–0.72** of the frame.
Constants and a QA tool are in `video-edit/tiktok_safe.py` (`SAFE_*`, `CX = 0.48`, `SAFE_W = 0.76`).
Reference implementation: `video-edit/sakit-5-tahun-skit/render_skit.py`.
- **Centre:** centre graphics on x = 0.48, not 0.5. Fit every text block to ≤ ~0.73 W (shrink the font or wrap).
- **Logo badge:** small, top-left at (0.11 W, 0.125 H).
- **Hook / title:** under the logo from ~0.195 H, 2–3 short lines, inside the safe width.
- **Measure heads first:** run HeadSeg over a few frames per shot to get the head boxes, then put captions and chips
  in free space inside the safe zone. Captions do **not** go in the bottom 28% any more.
  - Typical option 1: the band between the hook and the heads.
  - Typical option 2: a side area next to the heads.
- **End card:** content centred on x = 0.48 and kept above 0.72 H.
- **QA every preview and final** with `python video-edit/tiktok_safe.py out.mp4 sheet.png <t1> <t2> ...`. Nothing
  readable may sit in the red zones. Run the face audit as well.
