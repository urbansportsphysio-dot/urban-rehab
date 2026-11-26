# The Healing Mic: "ACL Injury: Why Recovery Takes 1 Year" (Yamuna & Amirul), nota edit

**Status:** FINAL dirender (26 Nov 2026). Master H.264 1080x1920, 30:05, -14.8 LUFS (1.57 GB, terlalu besar untuk dihantar) → versi hantar HEVC 1080x1920 ~1.55 Mbps (<400 MB). Tajuk & nama dikekalkan seperti preview.

## Penajaman video pertama (IMG_9012)
Klien minta bahagian 6 minit pertama lebih jelas macam video kedua. Sumber IMG_9012 memang lebih lembut (fokus lembut, noise reduction iPhone, kontras pudar; ketajaman Laplacian ~51 vs ~212 untuk IMG_9013).
`--enhance-until=11648` (frame mezzanine pertama IMG_9013, dicari dari scene cut pada 388.27s) guna `enhance()` pada frame sebelum itu sahaja:
bilateral denoise ringan → unsharp mask 2 jejari (σ1.1 ×1.0 untuk detail, σ3 ×0.35 untuk kontras tempatan) → regang black/white point (8..245). Ketajaman jadi ~246, setara IMG_9013.
**Sumber:** `IMG_9012.MOV` (6:32) + `IMG_9013.MOV` (29:54) dari Drive, 4K HEVC portrait, 1 kamera (zoom ke Amirul di fail pertama, dua orang di fail kedua). Jumlah 36:26.
**Bahasa:** BM + English bercampur (code-switching).
**Hasil:** 36:26 → **~30:05** (cold open 0:20 + title card 0:03 + perbualan 29:36 + end card 0:05).

## Gaya (sama macam episod podcast sebelum ni)
- Subtitle sahaja, tiada motion graphics. Logo Healing Mic kiri atas, logo Urban kanan atas, teks "THE HEALING MIC / Urban Sports & Rehab Centre" di tengah.
- Subtitle putih + outline hitam, max 2 baris, di paras riba (bukan atas muka). Subtitle ikut bahasa asal yang dicakap (BM/English).
- Title card: "EPISODE: ACL Injury: Why Recovery Takes 1 Year", "with Yamuna & Amirul", "presented by" logo Urban.
- End card: "Thank you for listening", logo Urban, WhatsApp 017-800 8083.
- Punch-in halus 1.08x pada jump cut, SFX sedikit (swoosh antara hook, riser + impact ke title card, whoosh, ding), muzik hanya intro & outro. Colour grade contrast (sama macam final episod lepas).

## Hook (cold open, 20s)
1. Amirul (9:38): *"Saya ada pasien seorang yang dah tiga kali kena ACL."* · Yamuna: *"Tiga kali?"* · Amirul: *"…bukan sebab main sukan, semua sebab jatuh bilik air."*
2. Amirul (10:35): *"Untuk ACL ni untuk kita get back main sukan balik, ambil masa satu tahun. Tak boleh kurang lah."*
3. Yamuna (28:53): *"It's not about doing exercise. It's about doing right exercise, right time, and the proper one."*

## Apa yang dibuang
| Jenis | Masa sumber | Catatan |
|---|---|---|
| Stutter / ulangan serta-merta | 88 perkataan | "tak boleh dah buat" x4, "betul tak" x4, "thank you" x7 di hujung |
| Pause panjang | semua > 0.35s | dimampatkan |
| Ulangan intro | 0:34–0:39, 0:47–0:50 | "Recovery. Yes. Okay. So let's talk about ACL recovery", "Macam mana awak tengok? Macam mana?" |
| Soalan tersangkut + sembang luar kamera | 6:22–6:32 | "Ada tak pesakit untuk Amirul datang… Tanya soalan kan? Tak tanya pun boleh lah". Yamuna tanya semula dengan lengkap di fail kedua (6:32), itu yang disimpan |
| False start | 14:49, 20:28 | "sebab ankle dengan… really sebab ankle", "Usually I'm among…" |
| Back-channel tak jelas | 32:15 | |

## Transkripsi BM/English
Whisper paksa satu bahasa akan **terjemah** bahagian bahasa lain (cth. "What is your opinion?" jadi "Apa pendapat awak?"). Jadi:
1. Pass pertama: segmen pendek (`language=ms`), kekalkan code-switching dalam ayat bercampur.
2. `tools/mixed_lang2.py`: kesan bahasa setiap ~9s, transkripsi semula setiap run dalam bahasanya (English runs tak diterjemah).
3. `tools/merge_cs.py`: untuk setiap ayat, ambil versi yang ada lebih banyak perkataan English (paksa BM tak pernah reka English, jadi lebih English = kurang terjemahan).
4. 3 jurang yang ada suara tapi tak ditranskripsi diisi semula (17:25, 25:45, 6:32).
5. Pembetulan salah dengar dalam `PHRASE_FIX` (`render_full.py`): SEL/SCL → ACL, bilah air → bilik air, sungang → sukan, miniskel → meniscus, entry deroworkan → anterior drawer test, vestus → vastus, blues/glues → glutes, fast twist → fast-twitch, cuff muscle → calf muscle, cordyceps → quadriceps, SSI/SI → exercise, poster → posture, pinggan → pinggang, menggigit → menggigil, dll.

## Pipeline
```bash
ffmpeg -f concat -safe 0 -i cat.txt -vn -ac 1 -ar 16000 a.wav ; ... -c:a pcm_s16le -ar 48000 a48.wav
ffmpeg -f concat -safe 0 -i cat.txt -vf "scale=1080:1920:flags=lanczos,fps=30" -c:v libx264 -crf 17 -g 30 -an mezz1080.mp4
python transcribe.py large-v3-turbo ms a.wav                                 # pass pertama (segmen pendek)
python -I tools/mixed_lang2.py a.wav auto_large-v3-turbo.json mixed.json     # LID + transkripsi ikut bahasa (resumable)
python -I tools/merge_cs.py auto_large-v3-turbo.json mixed.json merged.json
python -I align_chunked.py merged.json a.wav aligned.json                    # MMS forced alignment (resumable)
python -I auto_plan.py aligned.json cuts.json edl.json
python -I render_full.py mezz1080.mp4 a48.wav aligned.json edl.json build out.mp4 [--final] [--subs-only] [--enhance-until=11648]
```
`--subs-only` tulis `build/subs.ass` sahaja (semak teks subtitle sebelum render).
