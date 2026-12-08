# "Bila jadi villain tapi mobiliti pinggul teruk" (HyperFrames, skit meme BM), nota edit, FINAL

**Status:** FINAL (8 Dis 2026): `UrbanRehab_Villain_FINAL.mp4`, 1080x1920 30fps, 17.9 s, HyperFrames `-q delivery`, loudnorm 2-pass + limiter: -14.2 LUFS, puncak -1.3 dBFS, 19 MB. Audit muka final: 134 frame, **0**. Check HyperFrames: ok.
**Sumber (Drive 8 Dis):**
- **WA0025 = video contoh** (screen recording reel stretch_pad, "When you're a villain but have poor hip mobility").
- **WA0027:** footage kita, 17.8 s. Lelaki berbaju jersi berpusing dengan kerusi, cuba silang kaki, susah, tarik kaki dengan tangan, akhirnya berjaya, kemudian pose villain.

## Transkrip
- **Contoh:** "Well well well, it appears..." (0–4 s) · "...it appears..." (13–16 s) · "...but you fell right into my trap." (18–22 s). Suara datang dari sound trending reel tu.
- **WA0027:** tiada percakapan (bunyi bilik -60 dB, Whisper hanya halusinasi "Yeah, good"). Jadi monolog villain dijadikan **teks BM** ikut struktur contoh.

## Potongan (WA0027)
| Output | Sumber | Babak | Teks / grafik | SFX |
|---|---|---|---|---|
| 0.00–0.70 | 0.00–0.70 | Membelakangkan kamera, pegang leher | Tajuk meme tetap: "EPISOD VILLAIN" + "BILA JADI VILLAIN TAPI **MOBILITI PINGGUL** TERUK" | bass impact, guruh |
| 0.70–10.20 | 2.70–12.20 | Berpusing (kilat merah + punch-in pada saat muka nampak) → cuba silang kaki → bongkok tarik kaki (skrin bergegar) → berjaya silang | "Wah, wah, wah..." → "Nampaknya..." → "...nampaknya..." (bergetar) · HUD "MOBILITI PINGGUL" 12% berkelip → penuh → "100% ✓" | cinematic whoosh, kerusi berkeriut, piano sting, tick ×3, rengus ×2, glitch, pop |
| 10.20–14.00 | 13.00–16.80 | Pose villain (push-in perlahan) | Bar sinematik hitam turun · "Kau dah masuk **PERANGKAP AKU.**" (merah, hentak) | muzik putus → bass impact + guruh |
| 14.00–17.80 | end card | | "PLOT TWIST · VILLAIN PUN PERLU **FISIO.**" · "Pinggul keras? Kami bantu baiki mobiliti anda." · logo · WhatsApp 017-800 8083 | whoosh, impact |

**Dibuang:** 0.7–2.7 s (duduk kaku membelakangkan kamera) dan 12.2–13.0 s (betulkan duduk).

**Rekaan (berbeza dari video sebelum ni):**
- **Gaya:** "filem villain". Hitam #0B0B0D, merah darah #C8102E, gading #EFE6D2.
- **Font:** League Gothic (tajuk poster) + Oswald (sari kata italik gaya wayang).
- **Elemen:** HUD meter mobiliti, kilat merah, bar letterbox.

## Zon selamat dan muka
- **Kepala (MediaPipe):** y 570–981 sepanjang klip, jadi tajuk dan HUD di jalur atas (y 300–620) dan sari kata di jalur bawah (berlabuh y 1230).
- **`hyperframes check`:** ok, 0 error, 0 amaran.
- **`../tiktok_safe.py`:** bersih.
- **Audit muka:** 134 frame, **0**. Kilat merah seluruh skrin (1.9–2.4 s) dan end card dikecualikan.

## Audio
- **Muzik:** "Dark Moment - Dark Epic Trailer" oleh E. Erkut (Jamendo, **CC BY 3.0**, https://www.jamendo.com/track/1308699).
  - Volume 0.55 sebab tiada suara.
  - **Senyap** tepat sebelum "PERANGKAP AKU." untuk kesan dramatik, kemudian 0.6 pada end card.
- **SFX:**
  - Freesound CC0: connersaw8 (chair squeak), ecfike (piano chord sting), carroll27 (thunder), Rocotilos (grunt), LloydEvans09 (whoosh), Mafon2 (pop), trullilulli (tick).
  - HyperFrames bundled (Pixabay licence): impact-bass-1/2, whoosh-cinematic, glitch-3.
- **Preview:** -14.2 LUFS, puncak -0.9 dBFS.
- **Kredit wajib:** "Music: Dark Moment by E. Erkut (CC BY 3.0)".
- **Trending sound:** kalau nak guna sound reel asal, mute audio dalam app dan pilih "Use audio".

## Bina
```bash
python build.py <hf_project> [--preview|--clean]      # --clean writes index_clean.html (render with -c, then delete it)
npx hyperframes check --json && npx hyperframes render . -o full.mp4 -q draft
python ../sesi-fisio-hf/face_audit.py full.mp4 clean.mp4 selfie_multiclass.tflite audit/ --skip=1.9-2.4,14.0-17.9
```
