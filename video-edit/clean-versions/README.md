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

## Ep2 clean: longer ending (2 Dis 2026)
The client said the Ep2 clean video (`VID-20261202-WA0035`, the WhatsApp copy) ends too abruptly ("tergantung"). It stopped
0.3 s after "...scar tissue", just as Yamuna says "Correct.".
- **New cut:** the last segment is extended to the end of the source footage. `ep2_long.json` is the same as `ep2.json`,
  but the last segment is 141 frames, ending at 37.26 s in WA0013. Yamuna's "Correct." is now included.
- **Hold:** the last frame (both seated, still) is held for 1.0 s and the audio fades out over 1.2 s.
- **Result:** `HealingMic_ACL_Ep2_Clean.mp4` is 23.8 s (was 22.4 s). The source has no footage after 37.30 s.
```bash
python clean_cut.py ep2_long.json ep2_v2.mp4          # <raw> = folder with VID-20261109-WA0013.mp4
ffmpeg -i ep2_v2.mp4 -filter_complex "[0:v]tpad=stop_mode=clone:stop_duration=1.0[v];[0:a]apad=pad_dur=1.0,afade=t=out:st=22.55:d=1.2[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k HealingMic_ACL_Ep2_Clean.mp4
```

## Ep2 clean "Long" (< 50 s, 2 Dis 2026)
The client asked for Ep2 to be longer, but under 50 s. The real continuation of this conversation is only in the
full-episode raw `IMG_7507.MOV`. Its Drive file (id 1VxSKlu8...) now returns 404, so it cannot be used.
The continuation comes from the end of the **Ep1 raw** instead (`VID-20261108-WA0012`, same set and speakers). That part
continues the "seek a professional" point:
> "So there's a reason why you have to go and find a proper professional rehab physio to get this kind of
> rehabilitation, proper one. Not doing at home watching YouTube. I never say cannot do... ask yourself first, are you
> fit to do, looking at that. Correct."

- **Ep1 raw segments:** `ep2_long_ep1tail.json`. Cut out: "uh" ×2, "you know", "but ask yourself as I mean".
- **Overlap with Ep1 clean:** 103–116 s is also the end of Ep1 clean; 116–123 s is new.
- **Joined:** `ep2_long.json` + `ep2_long_ep1tail.json`, then a 1 s hold on the last frame, a 1.2 s audio fade and loudnorm
  -14 LUFS. Result: `HealingMic_ACL_Ep2_Clean_Long.mp4`, 39.4 s, 1080x1920.
