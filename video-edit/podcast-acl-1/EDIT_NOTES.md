# Podcast ACL #1: nota edit, PREVIEW v1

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
python -I render.py <raw_dir> <build_dir> aligned.json <build_dir>/faces.json preview.mp4 [--final]
```
Perlu: ffmpeg, `pip install faster-whisper soundfile scipy pillow torch torchaudio "opencv-python-headless<5"`.
