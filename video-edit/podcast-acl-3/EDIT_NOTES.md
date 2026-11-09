# The Healing Mic: ACL ep.3 ("Can I play sports again?"), nota edit, PREVIEW v1

**Status:** preview sahaja (540x960, watermark). Final 1080x1920 **belum render**.
**Panjang:** 80.1s raw → **44.9s** (40.5s cakap + 0.6s hold + 3.8s end card)
**Gaya:** sama macam ep.1 v2 & ep.2 (English, kinetic caption, graphics di band atas kepala / beat skrin penuh, badge Healing Mic, end card).
**Sumber (Drive):**
- `VID-20261109-WA0015.mp4`: A-roll 80s. 0–26s two-shot (**Yamuna kiri**, **Puganesheswary kanan**, bertanya bagi pihak pesakit); 29s+ close-up **Yamuna** (menjawab).
- `VID-20261109-WA0022.mp4`: B-roll bridge atas foam roller dengan therapist.
- `VID-20261109-WA0023.mp4`: B-roll single-leg balance atas BOSU ball.
- `VID-20261109-WA0017.mp4`: B-roll lompat step box (plyometric), background beat footballers.

## Transkrip & keputusan (Whisper large-v3 + forced alignment MMS)

| Sumber | Siapa | Ayat | Keputusan |
|---|---|---|---|
| 0:00 | Pugan | "see me okay, I have this ACL injury, how long will it take for my recovery" | simpan dari "I have…" |
| 0:06 | Pugan | "and then and then the patient say I'm very scared" | simpan "the patient say I'm very scared" |
| 0:09 | Pugan | "I don't want to play back, no, I don't want to attend" | **buang** (tersasul/ulang) |
| 0:12 | Pugan | "I don't want to play any sports again, I feel like very scared" | simpan separuh pertama |
| 0:15 | Pugan | "so what you will suggest me, **am I able to play sports again or not**" | **HOOK 1** |
| 0:20 | Pugan | "and then how am I can able to play again or not, how will be my recovery, also what you will suggest for" | **buang** (ulang soalan) |
| 0:26 | Yamuna | "okay patients, I, I have encountered many actually, yes, uh" | **buang** (pembukaan tersekat) |
| 0:30 | Yamuna | "can I play back sports or not? **Yeah, of course you can.**" | **HOOK 2** = jawapan |
| 0:34 | Yamuna | "not only for ACL but many conditions, they usually ask can I go back" | simpan |
| 0:38 | Yamuna | "I say yeah, just give yourself time, then you definitely return back to sports" | simpan + B-roll |
| 0:43 | Yamuna | "then you say no, then this will happen again. I said that's why you came here for recovery" | simpan |
| 0:48 | Yamuna | "yes so you do your recovery, do your recovery right, you will definitely go back to sports" | simpan "do your recovery right, you will definitely go back to sports" (buang ulangan) |
| 0:54 | Yamuna | "because you look at uh football players like Mo, Liverpool, Arsenal, they… don't tell me they don't get injured, correct" | simpan, buang uh / "Mo" / "they…" panjang / "correct" |
| 1:03 | Yamuna | "they are aggressive, they will definitely get injured, they'll go into rest for a few months" | simpan |
| 1:08 | Yamuna | "and then you know things like that, so you know players they rest and you know so" | **buang** (filler) |
| 1:13 | Yamuna | "when they can go back, obviously you guys can go back as well" | simpan (penutup) |
| 1:18 | Yamuna | "correct, all right all right" | **buang** |

## Timeline output & graphics

| Output | Visual | Graphics |
|---|---|---|
| 0:00–0:02.1 | tight Puga: "Am I able to play sports again or not?" | **AFTER AN ACL INJURY / CAN I PLAY SPORTS AGAIN?** |
| 0:02.1–0:03.8 | tight Yamuna: "Yeah, of course you can." | ✓ **YES, OF COURSE YOU CAN!** (ding) |
| 0:03.8–0:10.7 | two-shot (flash + beat masuk) | name tags Yamuna (kiri) & Puganesheswary (kanan); **HOW LONG TO RECOVER?** → **FEAR OF RE-INJURY** → ❌ **NO MORE SPORTS?** |
| 0:10.7–0:14.4 | Yamuna | **NOT ONLY ACL**, **"CAN I GO BACK?"** |
| 0:14.4–0:18.3 | **B-roll bridge** | **GIVE YOURSELF TIME** → ✓ **BACK TO SPORTS** |
| 0:18.3–0:23.2 | Yamuna push-in | cop ❌ **RE-INJURY?** → ✓ **THAT'S WHY: RECOVERY** |
| 0:23.2–0:26.7 | Yamuna → **B-roll BOSU** | **DO YOUR RECOVERY RIGHT** → ✓ **BACK TO SPORTS** |
| 0:26.7–0:36.4 | **BEAT** (blur B-roll lompat) | **PRO FOOTBALLERS / GET INJURED TOO** → **INJURED** → **REST & REHAB** |
| 0:36.4–0:41.1 | Yamuna push-in + freeze | ↑ **THEY GO BACK** → ✓ **SO CAN YOU!** |
| 0:41.0–0:44.9 | end card | Healing Mic · by Urban · "Back to sports, the right way." · YouTube · WhatsApp 017-800 8083 |

Nama kelab (Liverpool, Arsenal) cuma dalam caption; tiada logo kelab.

## SFX
0.0 impact · 1.1 pop · 1.9 whoosh · 2.8 ding ("of course") · 3.5 whoosh (flash) · 3.9 swoosh (name tags) · 5.5 pop · 8.6 impact (scared) · 10.0 pop · 12.3/13.7 pop · 14.2 swoosh (B-roll) · 15.9 tick (time) · 17.2 ding (return to sports) · 20.1 impact (re-injury) · 22.6/24.3 tick · 24.4 swoosh · 25.9 ding (back to sports) · 26.5 swoosh (beat) · 28.3 pop (footballers) · 34.2 impact (injured) · 35.3 tick (rest) · 37.5 pop · 38.8 sparkle ("so can you") · 40.7 whoosh + 41.4 ding (end card). Music duck 16 dB.

```bash
python -I align.py whisper.json a16k.wav aligned.json
python -I plan.py aligned.json && python -I build_audio.py <raw_dir> <build_dir> --no-transcribe
python -I faces.py <raw_dir>/VID-20261109-WA0015.mp4 <build_dir>/faces.json
python -I render.py <raw_dir> <build_dir> aligned.json <build_dir>/faces.json preview.mp4 [--final]
```
