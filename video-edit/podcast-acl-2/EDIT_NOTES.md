# The Healing Mic: ACL ep.2 ("recovery takes time"), nota edit, PREVIEW v1

**Status:** preview sahaja (540x960, watermark). Final 1080x1920 **belum render**.
**Panjang:** 37.3s raw → **26.9s** (22.4s cakap + 0.7s hold + 3.8s end card)
**Gaya:** sama macam ACL ep.1 v2 (English, kinetic caption, graphics di band atas kepala / beat skrin penuh, badge Healing Mic, end card).
**Sumber (Drive "Padcast ACL 2"):**
- `VID-20261109-WA0013.mp4`: A-roll two-shot handheld, 37s. **Yamuna kiri**, **Puganesheswary kanan** (penceramah).
- `VID-20261109-WA0019.mp4`: B-roll latihan bola antara lutut atas gym ball (13.5s).
- `VID-20261109-WA0021.mp4`: B-roll therapist guna alat electrotherapy pada lutut (5.6s).

## Transkrip & keputusan (Whisper large-v3 + forced alignment MMS)

| Sumber | Ayat | Keputusan |
|---|---|---|
| 0:00 | "Yes, so and viewers, you also have to understand that ACL is not happened, that" | **buang** (pembukaan lemah, tersasul) |
| 0:05.8 | "**ACL recovery doesn't happen in one month or one day.**" | **HOOK** |
| 0:08.3 | "It will take a long, let me just say, a prolonged month and **even sometimes more than one year.**" | simpan, buang "a long, let me just say," |
| 0:13.6 | "It all depends how do you want, what you want to be after that. That's very important." | simpan, buang "how do you want," |
| 0:18.6 | "Yes." (Yamuna) / "And the important ideas is that" | **buang** |
| 0:21.5 | "whenever you encounter this kind of issues that you have ACL or any of your family members do have ACL" | simpan, buang "encounter this kind of issues that you" |
| 0:27.1 | "please advise them to go and seek a professional to have a better recovery." | simpan (buang pause 0.4s) |
| 0:32.6 | "Otherwise, they have a complication because even the ACL injury also can cause the scar tissue." | simpan |
| 0:36.9 | "Correct." (Yamuna) | **buang** |

Audio akhir disemak dengan transcribe semula: semua ayat lengkap, tiada perkataan terpotong.

## Timeline output & graphics

| Output | Visual | Ayat | Graphics |
|---|---|---|---|
| 0:00–0:02.5 | two-shot, push-in | ACL recovery doesn't happen in one month or one day | **ACL RECOVERY** + ❌ **1 MONTH** ❌ **1 DAY** (pop ikut perkataan) |
| 0:02.5–0:06.9 | **BEAT** (blur B-roll bola) | It will take a prolonged month and even sometimes more than one year | **RECOVERY TIMELINE**: bar 12 bulan terisi (kuning → hijau), "MONTHS…" → **1 YEAR+** |
| 0:06.3–0:09.8 | two-shot wide | It all depends what you want to be after that. That's very important. | name tag **YAMUNA · Principal Physiotherapist** (kiri) & **PUGANESHESWARY · Senior Physiotherapist** (kanan); **IT DEPENDS ON YOUR GOAL**, ✓ **VERY IMPORTANT** |
| 0:09.8–0:13.3 | wide → tight Puga | whenever you have ACL or any of your family members do have ACL | **YOU OR YOUR FAMILY?** |
| 0:13.3–0:18.1 | **B-roll electrotherapy** | please advise them to go and seek a professional to have a better recovery | ✓ **SEEK A PROFESSIONAL**, ↑ **BETTER RECOVERY** |
| 0:18.1–0:23.1 | push-in pada Puga + freeze 0.7s | Otherwise, they have a complication… scar tissue | cop ❌ **COMPLICATIONS**, **SCAR TISSUE** |
| 0:23.0–0:26.9 | end card | | logo Healing Mic · by Urban · "ACL injury? Recover the right way." · Full episode on YouTube · WhatsApp 017-800 8083 |

## SFX
0.0 impact · 1.5 pop (1 month) · 2.3 pop (1 day) · 2.2 whoosh · 3.4 riser (timeline mula) · 6.0 ding (1 year) · 6.1 whoosh · 6.3 swoosh (name tags) · 6.7 pop (depends) · 9.3 tick (important) · 11.9 pop (family) · 13.1 swoosh (B-roll) · 15.5 ding (professional) · 17.5 tick (recovery) · 17.9 swoosh · 19.3 impact (complication) · 21.7 impact (scar) · 22.7 whoosh + 23.3 ding (end card). Music: track original yang sama, beat masuk pada timeline (2.5s), duck 16 dB bawah suara.

## Fail
- `plan.py`: julat perkataan → `edl.json` · `build_audio.py` · `faces.py`
- `kit.py`: helper dikongsi (elemen grafik, caption, io), diambil dari renderer ep.1
- `render.py`: renderer episod ni · `align.py`, `sfx.py`, `music.py`

```bash
python -I align.py whisper.json a16k.wav aligned.json
python -I plan.py aligned.json && python -I build_audio.py <raw_dir> <build_dir> --no-transcribe
python -I faces.py <raw_dir>/VID-20261109-WA0013.mp4 <build_dir>/faces.json
python -I render.py <raw_dir> <build_dir> aligned.json <build_dir>/faces.json preview.mp4 [--final]
```
