# Review — draft 2 (new testimonial style)

Patient testimonial (Kim, Mandarin). One 63 s take → 32.5 s talk + 3.9 s end card = 36.4 s.
Owner asked for a different design for testimonials, so this one does not use the paper-collage house format:
real footage throughout, clean review cards (Nunito, Urban green/teal, gold stars), brand-colour wipes, UI sounds.

## Edit
- Hook: the result first — "物理治疗里面第四次,我的手就可以关了" (by the 4th session my hand could close/grip),
  then "之前我的手是这样子的", the intro, the therapist, friends, and "推荐 Urban Sports" to close.
- Cut: pauses, "我觉得我是在", a false start + "对不起" before the praise line, "嗯", "只是看他们要不要来而已",
  "就有把我的信息给他们知道", and the mumbled tail.
- Captions are a Malay translation, timed per sentence. Therapist name: Miss Puga (confirmed by the owner).

## Measured, not heard
- check: 0 errors, 0 warnings left. Mix -13.2 LUFS, peak -1.0 dB; voice ~ -15.5 dB mean, music ~ -31 dB.

## Delivered
- renders/testimoni-kim-final.mp4 — 1080×1920, 30 fps, H.264/AAC, 36.4 s, -13.2 LUFS, peak -1.0 dB.
- thumbnail/cover_916.jpg, thumbnail/cover_34.jpg (house cover, no episode number); CAPTION-TIKTOK.md.

## Face blurred (owner request, 2026-12-23)
- Kim's face is blurred in every frame: YuNet face detection on all 974 frames (0 missed), box smoothed within each cut,
  padded to cover hair and chin, pixelated + Gaussian blur with a feathered oval edge, baked into assets/talk.mp4
  (script: .work/v8/blur/blur.py). end-still.jpg and the thumbnail frame were rebuilt from the blurred footage.
- Final re-rendered: renders/testimoni-kim-final.mp4 — 36.4 s, -13.2 LUFS, peak -1.0 dB.
