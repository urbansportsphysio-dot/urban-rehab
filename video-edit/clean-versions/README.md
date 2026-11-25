# Clean versions of the English videos (no graphics) + scripts

Client request: for every English video, a version with only the footage and the voice (no graphics, text, logo, captions,
B-roll, zoom, grade, music, SFX or end card), plus the script as a PDF. The 28-minute full episode is excluded.

| Video | Source edit | Clean length |
|---|---|---|
| HealingMic_ACL_Ep1_Clean.mp4 | podcast-acl-1 (final timeline) | 0:57 |
| HealingMic_ACL_Ep2_Clean.mp4 | podcast-acl-2 | 0:22 |
| HealingMic_ACL_Ep3_Clean.mp4 | podcast-acl-3 | 0:41 |
| HealingMic_NoPainNotHealed_Clean.mp4 | podcast-acl-shorts A (4K window) | 0:45 |
| HealingMic_JoggingNotStrengthening_Clean.mp4 | podcast-acl-shorts B (4K window) | 0:44 |

Same cut as the finals (pauses/repeats removed, same order), 1080x1920, H.264 CRF 16, −14 LUFS.

Steps:
1. `clean_cut.py <spec.json> <out.mp4>`: spec = the final render's timeline (source in + frames per segment).
2. Whisper large-v3 (English) on each clean video, then `build_scripts.py <clean_dir> <out_dir>`.
   - Speaker per word comes from forced-aligned source words.
   - Speaker per segment comes from the EDL for ep1–3, and from the edit-notes table for the shorts.
   - Long turns are hand-punctuated (`TEXT`).
3. `script_pdf.py <script.json> <out.pdf>`.
