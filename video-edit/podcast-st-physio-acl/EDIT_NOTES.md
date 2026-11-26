# The Healing Mic: Full Episode "ACL Injury", nota edit

**Status:** FINAL dirender. Master H.264 1080x1920 (1.6 GB, tidak dapat dihantar: had 400 MB) → versi hantar HEVC 1080x1920, 1.65 Mbps, 368 MB.
**Sumber:** `IMG_7507.MOV` (Drive), 4K HEVC portrait, 33:42, 8 GB, 1 kamera handheld (pan antara Puganesheswary & Yamuna).
**Hasil:** 33:42 → **28:42** (cold open 0:17 + title card 0:03 + perbualan 28:17 + end card 0:05). Audio −14.7 LUFS.

## Gaya (ikut brief)
- Gaya podcast: **subtitle sahaja, tiada motion graphics / animasi**.
- Sepanjang video: logo **The Healing Mic** (kiri atas), logo **Urban Sports & Rehab Centre** (kanan atas), teks "THE HEALING MIC / Urban Sports & Rehab Centre" di tengah.
- Subtitle: putih, outline hitam, 2 baris max, di bahagian bawah (bukan atas muka), ikut perkataan sebenar.
- Title card statik: logo Healing Mic, "EPISODE: ACL Injury: Recovery, Rehab & Return to Sport", "with Yamuna & Puganesheswary", "presented by" logo Urban.
- End card statik: "Thank you for listening", logo Urban, nama centre, WhatsApp 017-800 8083.
- Punch-in halus (1.08x) selang-seli pada jump cut yang ketara (bukan animasi).

## Hook (cold open, 16.6s)
1. Yamuna (7:44): *"You don't have x-ray eyes to see what's going on… just because you cannot see and you don't feel anything, that doesn't mean inside it's already healed."*
2. Puganesheswary (24:01): *"ACL recovery doesn't happen in one month or one day… even sometimes more than one year."*
3. Puganesheswary (13:24): *"Am I able to play sports again or not?"* → Yamuna (13:39): *"Of course you can."*

## Apa yang dibuang
| Jenis | Jumlah | Contoh |
|---|---|---|
| Filler | 87 perkataan | uh, um |
| Stutter / ulangan serta-merta | 49 | "most of most of", "some some", "surgery surgery", "an anterior cruciate ligament, uh, an anterior cruciate ligament" |
| Pause panjang | semua > 0.35s | dimampatkan ke ~0.15–0.3s |
| Terkeluar topik | 10:19–11:04 | cerita pesakit **bahu** ("just out of this topic ACL a bit…") + ayat penyambung tergantung |
| Outro filler | 33:36 | "and um anything else, that's all" |

## SFX & muzik (sederhana, sesuai podcast)
- Swoosh antara klip cold open · riser + impact masuk title card · whoosh masuk perbualan · whoosh + ding masuk end card.
- Muzik (track original, tiada isu copyright) **hanya** di cold open (perlahan), title card, 2.5s pertama perbualan, dan end card. Tiada muzik di bawah perbualan.

## Pembetulan subtitle (Whisper salah dengar)
"puganish warrior" → Puganesheswary · "anti-crucial ligament" → anterior cruciate ligament · "minus… sprain" → minor sprain · "tap" → tear · "resistor bend" → resistance band · "booster board/ball" → BOSU ball · "curiosis" → scoliosis · "cordyceps" → quadriceps · "bennington's" → badminton · "missyamura / samona" → Miss Yamuna · "spots" → sports · "whole injury" → old injury · "force the scar tissue" → form scar tissue · "pahang clubs" → Pahang club · dll. (lihat `PHRASE_FIX` dalam `render_full.py`).
Subtitle huruf kecil kecuali permulaan ayat baru, "I", nama & singkatan (ACL, MRI, PCL, MCL).

## Pipeline
```bash
ffmpeg -i IMG_7507.MOV -vn -ac 1 -ar 16000 a.wav ; ffmpeg -i IMG_7507.MOV -vn -c:a pcm_s16le -ar 48000 a48.wav
python transcribe.py large-v3-turbo auto a.wav                       # Whisper turbo
python -I align_chunked.py whisper.json a.wav aligned.json           # MMS forced alignment, resumable
ffmpeg -i IMG_7507.MOV -vf "scale=1080:1920,fps=30" -c:v libx264 -crf 17 -g 30 -an mezz1080.mp4   # decode 4K once
python -I auto_plan.py aligned.json cuts.json edl.json               # auto clean-up + cuts.json (cold open, drops)
python -I render_full.py mezz1080.mp4 a48.wav aligned.json edl.json build out.mp4 [--final]
```

## Colour grade (ditambah untuk final, ikut permintaan "lebih contrast")
S-curve contrast (sigmoid, kekuatan 75%: hitam 32→18, 64→44, putih 192→211, 224→237) + saturation 1.10, **hanya pada footage kamera**. Logo, title card dan end card tak di-grade. Tetapan: `GRADE_STRENGTH`, `GRADE_SAT` dalam `render_full.py`.
