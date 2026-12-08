# 头痛？可能是颈部引起的: versi Bahasa Cina (Mandarin) video "Sakit kepala", nota edit, PREVIEW

**Status:** PREVIEW (540x960, watermark "PREVIEW"). Final 1080x1920 **belum render**.
**Asas:** `../sakit-kepala-hf/`, iaitu footage, rekaan "nota klinik", motion, SFX dan muzik yang sama. `make_build.py` terbitkan `build.py` versi Cina dari build Melayu:
- teks ditukar;
- setiap animasi ditetapkan semula ikut masa perkataan Cina.

## Suara (permintaan klien: suara lain, bahasa Cina)
- **Model:** Kokoro-82M (Apache-2.0) suara lelaki Mandarin **zm_yunxi**, kelajuan 0.95.
- **G2P:** misaki[zh] (jieba + pypinyin) supaya nada betul. Fonemizer espeak lalai menyebut "头痛" sebagai "偷偷". Skrip: `zh_tts.py`, guna venv dengan `kokoro-onnx` dan `misaki[zh]`.
- **Jenama:** "Urban" disebut sebagai "厄本" (TTS) supaya bunyi seperti "Urban". Caption tetap tulis "Urban".
- **Semakan:** Whisper large-v3 (zh) dengar balik keempat-empat ayat dengan betul.
- **Audio asal:** footage di-mute. Gerak bibir tak sepadan (alih suara).

| Babak | Ayat (Simplified Chinese) | Maksud BM asal |
|---|---|---|
| 0 HOOK (pesakit) | 为什么总是头痛？是因为工作压力太大，还是因为女朋友？ | Kenapa selalu sakit kepala? Fikir pasal kerja atau girlfriend? |
| 1 | 其实你可能不知道，头痛也可能是颈部引起的。 | Sebenarnya, sakit kepala boleh disebabkan oleh leher. |
| 2 | 这种情况叫做颈源性头痛。意思是颈部肌肉太紧绷，颈部的神经也被压迫到了。 | Cervicogenic headache: otot leher tegang, saraf tersepit. |
| 3 | 所以常常头痛的话，不要只想着按摩。可以来 Urban 运动康复中心接受治疗。想看更多小贴士，记得关注我们哦！ | Jangan urut je, datang Urban; follow untuk tips. |

Masa setiap aksara: `vo/char_times.json` (Whisper word timestamps, dibahagi ikut aksara).

## Grafik (Cina)
- **Hook:** 又头痛了？ · 为什么总是 / 头痛？ · sticker 工作？ / 女朋友？
- **Punca:** 真正原因？ 工作 ✕ 女朋友 ✕ → 是颈部！
- **Istilah:** 物理治疗术语 · CERVICOGENIC HEADACHE · 颈源性头痛 = 由颈部引起的头痛 · 颈部肌肉紧绷 / 神经受压迫
- **Rawatan:** 只靠按摩？(dicoret) · Urban Sports & Rehab Centre / 从根源治疗头痛 · + 关注看更多贴士 → ✓ 已关注
- **End card:** 理疗笔记：头痛？先检查颈部。· WhatsApp 017-800 8083
- **Caption:** frasa 4–8 aksara dipecah ikut sempadan perkataan jieba. Setiap aksara dapat blok violet bila disebut.
- **Font:** Noto Sans SC 900/700 (subset Google Fonts untuk aksara yang dipakai, `assets/fonts/`). Latin kekal Archivo Black / JetBrains Mono.

## Semakan
- **Panjang:** 26.4 s (23.0 s cakap + end card).
- **`hyperframes check`:** ok. Semua teks dalam zon selamat TikTok/IG.
- **Audit muka:** 229 frame, **0**.
- **Bunyi preview:** -14.4 LUFS, puncak -0.7 dBFS.
- **Kredit muzik:** "Music: Hip-Hop 1 by Deff Syndicate (CC BY 3.0)".

## Bina
```bash
python make_build.py                                                  # build.py from ../sakit-kepala-hf/build.py
<venv>/bin/python zh_tts.py zm_yunxi 0.95 seg0.wav "<line>"           # per line (vo/lines.json; "tts" overrides text)
python build.py <hf_project> vo/char_times.json vo/lines.json [--preview|--clean]
node <skills>/media-use/audio/scripts/carve.mjs --comp index.html
npx hyperframes render . -o out.mp4 -q draft
```
Projek HyperFrames (scratch) perlukan `assets/voice/seg0-3.wav` dan `assets/fonts/NotoSansSC-{700,900}.woff2`, selain aset projek Melayu.
