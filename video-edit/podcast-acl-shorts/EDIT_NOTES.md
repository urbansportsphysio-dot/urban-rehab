# The Healing Mic: 2 klip pendek baru dari episod penuh ACL (28 min), nota edit, PREVIEW v1

**Status:** preview sahaja (540x960, watermark). Final 1080x1920 **belum render**.
**Sumber:** episod penuh (IMG_7507, 4K → mezzanine 1080x1920) + transkrip forced-aligned. Topik dipilih yang **belum** jadi klip (ep.1 = rehab vs exercise, ep.2 = tempoh pemulihan, ep.3 = boleh main sukan lagi).
**Gaya:** sama macam ACL ep.1–3 (English, kinetic caption, chip di atas kepala, badge Healing Mic, end card) + colour grade contrast yang sama dengan episod penuh.
**Orang:** Yamuna (kiri, rambut lepas, menjawab) · Puganesheswary (kanan, rambut diikat, bertanya).

## Short A: "No pain = healed?" (49.3s, −14.7 LUFS) · sumber 7:24–8:53
| Output | Siapa | Ayat | Graphic |
|---|---|---|---|
| 0:00 | Yamuna | **HOOK:** "You don't have x-ray eyes to see what's going on. Just because you cannot see and you don't feel anything, that doesn't mean inside it's already healed." | NO PAIN = HEALED? → ✗ NOT ALWAYS |
| 0:09 | Puga | "They say they don't want to use any supports, they want to walk without support because they don't feel the pain." | name tags · WALKING WITHOUT SUPPORT · ✓ NO PAIN |
| 0:13 | Puga/Yamuna | "Does that mean that they are fully recovered?" "No!" | FULLY RECOVERED? → ✗ NO |
| 0:16 | Yamuna | "When you have a cut, the wound to recover itself takes time." | EVEN A SMALL CUT TAKES TIME |
| 0:19 | Yamuna | "This is like a big thing happen inside… in few weeks to recover? No." | ACL = BIG INJURY INSIDE · ✗ NOT A FEW WEEKS |
| 0:24 | Yamuna | "There's a time for it to recover, especially someone who went for a surgery, then you have to give yourself time." | ESPECIALLY AFTER SURGERY · ✓ GIVE IT TIME · B-roll electrotherapy lutut |
| 0:30 | Yamuna | "There's a reason why the doctor says don't put the weight… the recovery slows down." | DOCTOR: DON'T PUT WEIGHT · RECOVERY SLOWS DOWN |
| 0:37 | Yamuna | "I understand that you want to get recover well, but you can't rush." | ✗ YOU CAN'T RUSH IT · B-roll bridge foam roller |
| 0:41 | Yamuna | "Even though we can able to walk, doesn't mean it's already healed completely." | ✓ CAN WALK · ≠ FULLY HEALED |
| 0:45 | end card | | "No pain ≠ fully healed." · Full episode on YouTube · WhatsApp |
Dibuang: "okay", "you know", "went go", soalan bertindih, cerita "21 things", ulangan "the thing is like".

## Short B: "Jogging ≠ strengthening" (47.5s, −15.0 LUFS) · sumber 27:32–30:04
| Output | Siapa | Ayat | Graphic |
|---|---|---|---|
| 0:00 | Puga | **HOOK:** "Jogging is not strengthening exercises. Jogging is more to the cardio." | JOGGING · ✗ NOT STRENGTHENING → IT'S CARDIO |
| 0:04.5 | Puga | "I go for jogging, I still play sports, but why am I have this injury, why my recovery are very slow?" | WHY AM I INJURED? · WHY SO SLOW TO RECOVER? |
| 0:09.5 | Puga | "He's 25 years old, he loves to play football… another person, 25… plays football and also goes to the gym… their recovery will be different" | name tags · PLAYER A: FOOTBALL ONLY · PLAYER B: FOOTBALL + GYM |
| 0:20 | Puga | "because this patient is going to gym and doing weight training, so he's building more strength" | (A/B kekal) |
| 0:26 | Puga | "I don't play only sports, I also do exercise, I go for runs, I go for jogging, three times or four times in a week" | "I JOG 3-4x A WEEK" |
| 0:32 | Yamuna | "But jogging is just cardio." | JOGGING = CARDIO |
| 0:33.5 | Yamuna | "One muscle, we are strengthening it, we are activating it… from the right and left equally. So it's totally different." | ✓ STRENGTHEN ONE MUSCLE · ✓ LEFT & RIGHT EQUALLY · B-roll step-up band → single-leg BOSU |
| 0:39.5 | Puga | "We have to understand the type of exercises, what does it really do." | KNOW YOUR EXERCISE TYPE |
| 0:43.7 | end card | | "Jogging ≠ strengthening." · Full episode on YouTube · WhatsApp |
Susunan disusun semula (hook dari 29:55 dibawa ke depan). Dibuang: "okay", "um/uh", "every day every like", "how to say", ulangan "equally equally", soalan panjang tentang umur 60.

## Teknikal
`render_short.py <spec.json> mezz a48.wav aligned.json broll_dir build out.mp4 [--final]`, spec: `short_a_not_healed.json`, `short_b_jogging.json`.
Potongan dari julat perkataan (filler/skip/pause >0.3s dibuang automatik), muka dikesan setiap segmen: close-up → muka diturunkan ke 0.47H supaya chip tak kena rambut; two-shot → kekal wide.
Audio akhir disemak dengan transcribe semula: semua ayat lengkap.
