# The Healing Mic: ACL clip, nota edit, PREVIEW v2 (short cut)

**Status:** preview sahaja (540x960, watermark). Final 1080x1920 **belum render**.
**v2:** 124s raw → **61.2s** (57.4s cakap + 3.8s end card). v1 (87s) ada di bawah sebagai rujukan.
**Brand:** The Healing Mic Podcast, by Urban Sports & Rehab Centre (`assets/healing_mic_logo.jpg`)

## Perubahan v2 (ikut feedback)
- **Semua tajuk/graphics dalam English**, caption English.
- **Lebih pendek:** buang soalan "how we differentiate", "each and every time when you go there", seluruh contoh scoliosis (Pesakit A/B), dan "to get this kind of rehabilitation proper one".
- **Graphics lebih besar & tak kena muka:** framing letak muka pada upper third (FACE_Y=0.40); overlay hanya di band atas (≤0.28H, atas kepala). Graphics paling besar jadi **full-screen beat atas background blur** (gaya video contoh).
- **Kinetic caption (gaya video contoh):** perkataan keluar satu-satu, mixed case, perkataan penting dalam highlight box berwarna (merah = masalah, hijau = rehab/betul, kuning = penekanan, warna band ikut warna sebenar).
- **B-roll:** `WA0004` (knee exercise atas mat, therapist) masa "when you come to a rehab centre… new exercises and challenging exercises"; `WA0002` (step-up dengan resistance band) masa "they'll teach you with resistance band… green color", dan versi blur sebagai background tangga progression.
- Badge logo **The Healing Mic** (bulat) di atas kiri; end card: logo Healing Mic, "by" + logo Urban, "Full episode on YouTube", WhatsApp 017-800 8083.

## Struktur v2

| Output | Visual | Ayat | Graphics |
|---|---|---|---|
| 0:00–0:03.8 | Pugan close-up, push-in | "I already done the ACL surgery, so I can do this exercise by myself" | **AFTER ACL SURGERY / CAN I REHAB ALONE?** |
| 0:03.8–0:07.2 | Yamuna tight | "I never say cannot do. Ask yourself first, are you fit to do?" | **ARE YOU / FIT TO DO IT?** |
| 0:07.2–0:12.9 | Pugan (flash + beat masuk) | "people might think, okay, rehab means do exercise to strengthen. Usually people might have a misconception" | name tag; **REHAB = JUST EXERCISE?** → cop ❌ **MISCONCEPTION** |
| 0:12.9–0:16.0 | two-shot wide | "because when it comes to exercise they think it's just exercise" | name tag Yamuna |
| 0:16.0–0:19.4 | **BEAT** (blur) | "they'll teach about 10 exercises, the 10 exercises I keep doing it" | **JUST EXERCISE / SAME 10 EXERCISES / ↻ ON REPEAT** |
| 0:19.4–0:27.6 | **B-roll WA0004** | "but when you come to a rehab center or you go and see a physio… they will keep teaching you new new exercises and challenging exercises" | **AT A REHAB CENTRE** → **EVERY SESSION: ✓ NEW EXERCISES ↑ MORE CHALLENGING** |
| 0:27.6–0:31.5 | two-shot | "let's say yesterday I did a movement without any resistance band" | **DAY 1: NO BAND** |
| 0:31.5–0:36.6 | **B-roll WA0002** | "then you go back again, they'll teach you with resistance band… green color" | **+ RESISTANCE BAND** → **GREEN BAND** |
| 0:36.6–0:44.4 | **BEAT** (blur B-roll) | "they will upgrade a bit… blue… black… BOSU ball. You don't do that at home" | tangga **LEVEL UP: GREEN → BLUE → BLACK → BOSU BALL** + cop ❌ **NOT AT HOME** |
| 0:44.4–0:49.5 | Yamuna close-up | "there is always upgrading of the exercises, there's always modifying of exercises" | **↑ ALWAYS UPGRADING**, **✓ ALWAYS MODIFYING** |
| 0:49.5–0:55.4 | Yamuna | "so there's a reason why you have to go and find a proper professional rehab physio" | **✓ PROFESSIONAL / REHAB PHYSIO** |
| 0:55.4–0:57.4 | **BEAT** (blur) | "but not doing at home watching YouTube" | ❌ **AT HOME**, ❌ **YOUTUBE** |
| 0:57.3–1:01.2 | end card | | Healing Mic + Urban + YouTube + WhatsApp |

**SFX v2:** 0.0 impact · 0.7 pop · 3.5 whoosh · 6.6 impact ("fit") · 6.9 whoosh · 7.2 swoosh · 8.2 pop · 12.2 impact (misconception) · 12.9/15.8 swoosh · 16.7 pop (10) · 18.7 tick (repeat) · 19.1 swoosh · 24.5/26.4 tick · 30.1 pop · 31.3 swoosh · 33.5 pop · 35.9 tick (green) · 36.4 swoosh · 38.7/40.4 tick (blue/black) · 42.2 ding (BOSU) · 43.6 impact (not at home) · 44.9/47.9 pop · 53.1 ding (professional) · 55.4 swoosh · 56.3/57.1 impact (at home/YouTube) · 57.0 whoosh + 57.6 ding (end card). Music duck 16 dB.

---

# (Rujukan) v1, 87s

**Status:** preview sahaja (540x960, watermark). Final 1080x1920 **belum render**.
**Panjang:** 124s raw → **87.4s** (83.2s cakap + 4.2s end card)
**Orang:** Yamuna (kiri dalam two-shot, *Principal Physiotherapist*) · Puganesheswary (kanan, berkaca mata, *Senior Physiotherapist*)
**Sumber:** `VID-20261108-WA0012.mp4` (720x1280, satu shot handheld: 0–17s close-up Pugan → 17–50s two-shot → 50s+ close-up Yamuna)

## Cara potong (kenapa tepat)
Transkrip Whisper large-v3 (English), kemudian **forced alignment** (wav2vec2 MMS) untuk timing setiap perkataan ±20ms.
Edit ditulis sebagai *julat perkataan* (`plan.py`). Filler `uh/um` dan pause dalaman >0.3s dibuang automatik.
Hasilnya disemak dengan transcribe audio akhir; semua ayat lengkap, tiada perkataan terpotong.

## 1. Transkrip & keputusan

| Sumber | Siapa | Ayat | Keputusan |
|---|---|---|---|
| 0:00 | Pugan | "I already done the ACL surgery, so I can do this exercise by myself" | **HOOK 1** (miskonsepsi pesakit) |
| 0:04 | Pugan | "so people might think, okay, rehab means do exercise to strengthen" | simpan (buang "so") |
| 0:08 | Pugan | "so one, that's how we will differentiate what does the rehab means with the exercise, that you know" | simpan "how we will differentiate… with the exercise" |
| 0:15 | Pugan | "usually people might have a misconception, okay, see, um" | simpan, buang "okay see um" |
| 0:19 | Yamuna | "because when it comes to exercise they think it's just exercise" | simpan (buang pause 0.6s) |
| 0:23 | Pugan | "correct" / "okay what is exercise" | **buang** (menyampuk) |
| 0:25 | Yamuna | "they'll teach about 10 exercises, the 10 exercises I keep doing it" | simpan |
| 0:29 | Yamuna | "but when you come to a rehab center or you go and see a physio, what happened is they will every, each and every time…" | buang "what happened is they will every" |
| 0:37 | Yamuna | "…they will keep teaching you new new exercises and challenging exercises" | simpan (buang 2 pause) |
| 0:43 | Yamuna | "let's say yesterday uh I did um a movement without any resisted band" | simpan, buang uh/um + pause 1.3s |
| 0:50 | Yamuna | "then you go back again, they'll teach you with resistance band… green color" | simpan |
| 0:55 | Yamuna | "and after they, they will uh, they will upgrade a bit" | simpan "they will upgrade a bit" |
| 0:58 | Yamuna | "then you'll go to the blue color… black color… BOSU ball. You don't do that at home" | simpan |
| 1:05 | Pugan | "correct correct right" | **buang** |
| 1:06 | Yamuna | "so there is always upgrading of the exercises, there's always um what is that um modifying of exercises" | simpan, buang "um what is that um" |
| 1:16 | Yamuna | "let's say um a person has uh some difference of the posture probably on the spine, maybe there's that ape or scoliosis, B patient nothing" | buang "there's that ape or" (tersasul) + filler |
| 1:28 | Yamuna | "so A patient and B patient itself" | **buang** (ulang) |
| 1:30 | Yamuna | "when we want to do certain exercises probably will modify a bit for the A because the patient having scoliosis, maybe it's compensating somewhere" | simpan |
| 1:37 | Yamuna | "right okay so we will modify a bit, I say" | **buang** (ulang) |
| 1:40 | Yamuna | "but B patient no need, we will teach directly" | simpan |
| 1:43 | Yamuna | "so there's a reason why you have to go and find a proper … professional rehab physio, to get, you know, this kind of rehabilitation, proper one, but not doing at home watching YouTube" | simpan, buang "you know" + pause 0.9s |
| 1:56 | Yamuna | "**I never say cannot do.** But ask yourself as, I mean, **ask yourself first, are you fit to do?**" | **HOOK 2** (dibawa ke depan, buang "but ask yourself as I mean") |
| 2:02 | Yamuna | "looking at that, correct, so so" | buang |

## 2. Hook (0–7s)
1. Pugan: *"I already done the ACL surgery, so I can do this exercise by myself."* + title **LEPAS ACL SURGERY / BOLEH REHAB SENDIRI?**
2. Potong terus ke Yamuna: *"I never say cannot do. Ask yourself first, are you fit to do?"* + **ARE YOU FIT TO DO?** (impact pada "fit")
3. Flash putih + beat music masuk, kemudian cerita bermula.

## 3. Timeline output & motion graphics

| Output | Bahagian | Graphics |
|---|---|---|
| 0:00–0:07 | Hook | title hook, camera shake + impact |
| 0:07–0:15 | Pugan: rehab vs exercise? | lower third **PUGANESHESWARY · Senior Physiotherapist**; pill **REHAB vs EXERCISE** |
| 0:15–0:20 | misconception | caption "MISCONCEPTION" merah; tag **YAMUNA · Principal Physiotherapist** (two-shot wide) |
| 0:20–0:34 | 10 exercise vs rehab | kad **EXERCISE: 10 latihan sama, ulang-ulang** vs **REHAB: latihan baru setiap sesi → + lebih mencabar** |
| 0:34–0:50 | progression | tangga: **NO BAND → GREEN → BLUE → BLACK → BOSU BALL** (setiap satu pop ikut perkataan) + cop ❌ **TAK BUAT KAT RUMAH** |
| 0:50–0:55 | upgrade / modify | ✓ **UPGRADE**, ✓ **MODIFY** |
| 0:55–0:73 | contoh scoliosis | kad **PESAKIT A: Scoliosis → ubah suai** vs **PESAKIT B: Normal → terus ajar** |
| 0:73–0:83 | penutup | ✓ **PROFESSIONAL REHAB PHYSIO**, cop ❌ **YOUTUBE** |
| 0:83–0:87 | end card | logo · "Lepas ACL surgery? Rehab dengan physio yang betul." · **WhatsApp 017-800 8083** |
| sepanjang | | caption word-by-word (English), pill **PODCAST · ACL #1**, progress bar, punch-in zoom selang-seli untuk tutup jump cut |

## 4. SFX
0:00 impact · 0:00.7 pop ("ACL") · 0:03.5 whoosh · 0:06.6 impact ("fit") · 0:06.9 whoosh (flash) · 0:07.2/0:17.3 swoosh (lower thirds) · 0:11.6 pop (REHAB vs EXERCISE) · 0:21/0:25 pop (kad) · tick (new/challenging) · 0:36 pop (NO BAND) · 0:42/0:45/0:46.5 tick (green/blue/black) · 0:48.2 ding (BOSU) · 0:49.7 impact (TAK BUAT KAT RUMAH) · 0:51/0:54 pop (UPGRADE/MODIFY) · 1:01/1:02 swoosh (kad pesakit) · 1:16 ding (professional) · 1:22.9 impact (YOUTUBE) · end card whoosh + ding.
Music: track original yang sama (96 BPM), duck 16 dB bawah suara (podcast = suara utama).

## 5. Perlu confirm
1. Bahasa graphics: tajuk BM, caption English (ikut apa diorang cakap). OK?
2. Nama siri **"PODCAST · ACL #1"**: ada nama rasmi podcast?
3. 87s: nak versi lebih pendek (~60s)? Cadangan: buang contoh scoliosis (0:55–1:13).
4. Ada B-roll latihan ACL (resistance band / BOSU ball)? Boleh letak masa bahagian progression.

## Cara render
```bash
python -I align.py whisper.json audio16k.wav aligned.json      # forced alignment
python -I plan.py aligned.json                                 # word-range plan -> edl.json
python -I build_audio.py <raw_dir> <build_dir> --no-transcribe
python -I faces.py <aroll.mp4> <build_dir>/faces.json
python -I render.py <raw_dir> <broll_dir> <build_dir> aligned.json <build_dir>/faces.json preview.mp4 [--final]
```
Perlu: ffmpeg, `pip install faster-whisper soundfile scipy pillow torch torchaudio "opencv-python-headless<5"`.
