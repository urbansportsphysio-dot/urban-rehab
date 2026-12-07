# "Sakit kepala? Mungkin punca dari leher" (HyperFrames), nota edit, FINAL

**Status:** FINAL (7 Dis 2026): `UrbanRehab_SakitKepala_FINAL.mp4`, 1080x1920 30fps, 26.7 s, HyperFrames `-q delivery`, loudnorm 2-pass + limiter: -14.3 LUFS, puncak -1.1 dBFS, 35 MB. Audit muka final: 232 frame, **0**. Check HyperFrames: ok.
**Alat:** HyperFrames 0.10.11 (HTML + GSAP dirender jadi MP4). `build.py` menulis projek; footage, muzik dan SFX dalam folder projek scratch.
**Sumber (Drive 7 Dis):**
- WA0005: pesakit (baju hijau, topi) pegang kepala, suara therapist di luar kamera.
- WA0006: therapist duduk.
- WA0007: therapist berdiri di gym; sumber 464x832, jadi agak lembut.
- WA0008: depan kedai Urban.

## Transkrip (faster-whisper large-v3, `words.json`)
| Klip | Ayat (yang dipakai) |
|---|---|
| WA0005 | **HOOK:** "Kenapa selalu sakit kepala ni? Selalu fikir pasal kerja ataupun selalu fikir pasal girlfriend?" |
| WA0006 | "Tapi sebenarnya, kalau anda **tak** tahu, sakit kepala ni boleh disebabkan oleh kita punya leher ni sendiri." |
| WA0007 | "Kondisi ni kita panggil **cervicogenic headache**. Maksudnya kita punya leher ni sangat **tegang** dia punya muscle and then ada saraf yang tersepit dekat kita punya leher." |
| WA0008 | "So kalau ada sakit kepala, jangan ingat nak urut je. Boleh datang ke Urban Sports & Rehab Centre untuk dapatkan rawatan. Untuk lebih banyak tips yang boleh menarik, boleh follow dulu kita punya akaun." |

**Untuk klien semak:**
- **"cervicogenic headache":** Whisper dengar "Survival Journey Addict". Dibetulkan ikut maksud, tapi keyakinan rendah.
- **"tegang":** Whisper dengar "tetap".
- **"tak tahu":** satu cubaan dengar "nak tahu".

**Dibuang:**
- WA0006 1.2–2.65 s: permulaan salah "Tapi kalau sebenarnya korang..." dan jeda 0.5 s. Diambil percubaan kedua sahaja.
- Senyap awal dan akhir setiap klip.

## Timeline (26.6 s)
| Masa | Footage | Grafik | SFX |
|---|---|---|---|
| 0.00–4.20 | WA0005 1.15+, slow pull-out 1.12→1 | Jalur merah "SAKIT KEPALA LAGI?" + kilat · tajuk kertas "KENAPA SELALU / SAKIT KEPALA?" · garis denyut sebelah kepala · sticker "KERJA?" (beg) dan "GIRLFRIEND?" (hati) tepat pada perkataan; gegar kecil pada "girlfriend" | whoosh, degupan jantung ×3, pop ×2 |
| 4.20–8.30 | WA0006 2.65+ | Kad "PUNCA SEBENAR?": Kerja / Girlfriend dicoret merah → "LEHER!" + rajah tulang leher dengan bulatan merah dan anak panah ke kepala, punch-in pada "leher" | whoosh, swipe, pen scribble, bass impact |
| 8.30–15.35 | WA0007 0.40+ | Kad "ISTILAH FISIO: CERVICOGENIC HEADACHE" (huruf ditaip) + "= sakit kepala yang berpunca dari leher" → chip "Otot leher tegang" → chip "Saraf tersepit" (saraf dipicit, kad bergegar) | whoosh, menaip, tick, swipe, pop, glitch |
| 15.35–23.20 | WA0008 0.80+ | "URUT JE?" dicoret · kad lokasi Urban + pin jatuh · butang "+ Follow untuk tips" ditekan → "✓ Following" | whoosh, swipe, scribble, ping, pop, click, success |
| 23.20–26.60 | end card | Kertas bergaris: nota "Sakit kepala? **Check leher** dulu." + logo + WhatsApp 017-800 8083 + Taman Mount Austin | whoosh, pop, success |

**Caption:**
- 3 perkataan setiap kumpulan, Archivo Black putih dengan outline dan bayang hitam.
- Perkataan aktif atas blok violet yang condong sedikit.
- Hook: atas kepala pesakit (y 886). Klip lain: berlabuh di bawah y 1240, bawah kad.

**Rekaan (berbeza dari video sebelum ni):**
- **Gaya:** "nota klinik" neo-brutalist. Kad kertas #F4F1EA dengan border hitam 4 px dan bayang offset keras.
- **Warna:** violet #6C4BFF, merah sakit #FF3B2F.
- **Font:** Archivo Black + JetBrains Mono.
- **Hiasan:** ikon SVG lukisan tangan (beg, hati, tulang leher, saraf, tangan urut, pin).

## Zon selamat dan muka
- **Kepala (MediaPipe):**
  - WA0005: y 1012–1236 (rendah), jadi grafik di atas kepala.
  - WA0006/7/8: y 420–846, jadi kad di dada (y 784–1106) dan caption di bawah kad.
- **Semakan `hyperframes check`:** ok, 0 error. Semua teks dalam zon TikTok / Reels / Shorts.
- **Lembaran `../tiktok_safe.py`:** bersih.
- **Audit muka (`../sesi-fisio-hf/face_audit.py`, render penuh vs render bersih):** 232 frame, **0** dengan grafik atas kepala.

## Audio
- **Suara:** audio asal (highpass 80 Hz, afftdn, loudnorm -16 masa proxy).
- **Muzik:** "Hip-Hop 1" oleh Deff Syndicate (Jamendo, **CC BY 3.0**, https://www.jamendo.com/track/164177).
  - Volume 0.12 bawah suara, naik ke 0.5 pada end card, fade keluar.
  - Carve HyperFrames (dip pada 250 Hz–2.5 kHz). **Jalankan carve semula selepas setiap build.**
  - Suara -19.7 LUFS vs muzik+SFX -28.1 LUFS dalam mix (suara ~8 dB di atas).
- **SFX:**
  - Freesound (CC0): Lunardrive (heartbeat), pbimal (click), Mafon2 (pop), ListenTonyBoy (scribble), GabFitzgerald (success), Frank1100 (swipe), trullilulli (tick), sam_daiya (typing), LloydEvans09 (whoosh), qubodup (swosh).
  - HyperFrames bundled (Pixabay licence): whoosh-short, impact-bass-2, glitch-1, ping.
- **Preview:** -15.1 LUFS, puncak -1.3 dBFS.
- **Kredit wajib (CC BY):** "Music: Hip-Hop 1 by Deff Syndicate (CC BY 3.0)".

## Bina dan render
```bash
python build.py <hf_project> words.json [--preview]              # index.html + compositions/
node <skills>/media-use/audio/scripts/carve.mjs --comp index.html # after every build
npx hyperframes check --json && npx hyperframes render . -o full.mp4 -q draft
python build.py <hf_project> words.json --clean                   # index_clean.html: render with -c, then delete it
python ../sesi-fisio-hf/face_audit.py full.mp4 clean.mp4 selfie_multiclass.tflite audit/ --skip=23.2-26.7
```
