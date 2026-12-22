# "Behind the scenes" staff intros: covers only (22 Dec 2026)

**Request:** "Buat thumbnail based in 2 video ni"
- Drive folder: `1097_So_gzGHM3YeCy9XX17RPe8kWGKcI` ("Roshini video").
- Both videos were already edited by the client (burned-in captions and titles). Only covers were made.

**The two videos (faster-whisper large-v3, BM):**
- **WA0032** (720x1280, 52.8 s), "EP.01". Roshni introduces Encik Amirul, Senior Sports Therapist, about 3 years of
  experience. They talk about the common injuries (knee, ankle, shoulder, back, neck pain). Both wave goodbye.
- **WA0033** (576x1024, 29.2 s). Roshni: "Pernah mesej Urban tak? Kalau pernah, mesti kenal saya." She is the Patient
  Care & Operations Executive (questions, booking, follow-ups) and will share behind-the-scenes content.

## Covers
The covers are made by `thumbnail.py`. The fonts are Montserrat from fontsource, and the logo is in the assets dir.

| File | Size | Frame |
|---|---|---|
| `UrbanRehab_BTS_A_34.jpg` / `_916.jpg` | 1080x1440 / 1080x1920 | WA0032 at 51.567 s: both smiling and waving |
| `UrbanRehab_BTS_B_34.jpg` / `_916.jpg` | 1080x1440 / 1080x1920 | WA0033 at 29.033 s: Roshni's big smile, pointing |

- **Look:** a shared "BEHIND THE SCENES" series look in navy and lime, taking the lime from the videos' own titles.
  - Cover A: "BEHIND THE SCENES · EP.01", "KENALI TERAPIS KAMI!", "👋 Encik Amirul | Senior Sports Therapist", and the
    injury list.
  - Cover B: "BEHIND THE SCENES · URBAN", "PERNAH MESEJ URBAN? 💬", "👋 Ini Roshni yang balas!", "Patient Care &
    Operations Executive".
  - The 9:16 covers add the brand and WhatsApp pills.
- **Burned-in captions:** the frames carry the videos' own burned-in captions ("Siapa pula dalam Episod 2?", "Okey,
  bye!", "Jangan malu-malu, eh!"). Each cover's opaque main panel is placed over that band, and I checked by eye that
  nothing shows.
- **Head audit:** hair + face mask, plus a 30 px margin: 0 px on all 4 covers.
