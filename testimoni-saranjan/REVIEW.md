# testimoni-saranjan — review notes

Source: WA0030 (143 s testimonial, only 368×640) + rehab clips WA0034 / WA0035 / WA0036 (no speech).
Cut = 95.16 s talk + 3.9 s end card = 99.06 s (draft 2). Scripts: `cut.py` (cut list, pause trimming, never clips a last word), `build_scenes.py`.

## Cut
- Hook = "I dislocated my right arm shoulder … it has gotten to a point where I even dislocated them during my sleep."
- Then intro → injury (4 years, pain, strength dropped) → seek help → Urban Sports → Ms. Yamuna → consult/diagnosis/plan
  → only 7 days → "I feel so much better" → control / strength / intact / confident → thanks + recommend.
- Dropped: "But like five years ago, 45 years ago" (self-correction), volleyball/judo aside, "make me make myself" stutter,
  "right?" fillers, "So now it feels much better" (repeat), every pause ≥0.28 s.
- Rehab clips cover 42.0–51.3 (consult/plan), 57.1–64.6 (7 days of physio), 64.6–71.0 (control/strength).
- Captions say "Urban Sports and Rehab Centre" (he says "Clinic"). Therapist is **Ms. Yamuna** (owner, 2027-01-02): he says "Dr." on the audio, captions and card say "Ms."

## Draft 1
- Voice -13.1 LUFS, peak -1.0 dB, music ~20 dB under the voice.

## Draft 2 (owner, 2027-01-02: "Its not Dr Yamuna, its Ms Yamuna" + "ada part yg ayat terpotong dan terus masuk next clip")
- Every join checked against a word-level transcript of the source and of the new cut; fixed:
  - "a shoulder inj…" cut mid-word → whole "a shoulder injury,";
  - "for the past four years sin…" → "…four years since then.";
  - "drop over time and—" jumped to "So that's when…" → kept the full sentence "…drop over time and I couldn't really do much activities as much as I could do back then.";
  - "…physiotherapy and rehab" (lost "training") → "…and rehab training,";
  - "…Clinic" was heard twice ("-nic") at the join into "I met…" → overlap removed;
  - "a plan to | right? Work with the injury and | me make myself…" → "a plan to work with the injury and make myself feel better.";
  - "-verall" and "-I can move better" clipped onsets → "And overall," / "I can move better" whole;
  - "better" clipped before "I have so much control" → whole word.
- Segment starts that fell inside a pause now keep only 0.07 s of it (tighter joins, no dead air).
- `cut.py`: `KEEP_END` labels keep their hand-set end (no auto-extend into the next filler).
- Card + caption: Ms. Yamuna, avatar MY. Captions rebuilt from the new transcript (`talk_words.json`) with the sentence marks restored.
- All card/sfx/b-roll/camera times moved to the new cut by word anchors.

## Delivered (2027-01-02, owner: "Render final")
- `renders/testimoni-saranjan-final.mp4`: 1080×1920, 99.47 s = 0.4 s cover + 95.16 s talk + 3.9 s end card; -13.1 LUFS, peak -1.0 dB; cover embedded as attached_pic (`prepend_cover.sh`). No-cover copy: `renders/testimoni-saranjan-final-nocover.mp4` (not committed).
- Thumbnail `thumbnail/cover_916.jpg` + `cover_34.jpg`: frame at talk 66.3 s ("I feel so much better"), face 536/922, zoom 1.35, "FISIO BERSAMA URBAN" / "BAHU TERKEHEL 4 TAHUN" / "7 HARI DAH LEBIH BAIK!".
- `CAPTION-TIKTOK.md` written.
