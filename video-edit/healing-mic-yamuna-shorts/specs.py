"""15 TikTok / IG shorts from the full Healing Mic episode "Founder of Urban Sports & Rehab Centre: Perjalanan, Cabaran
dan Impian" (Puan Yamuna with Puganesheswary).

Times are source times on the joined IMG_0126..IMG_0132 timeline of video-edit/healing-mic-yamuna-full (offsets.json).
Pieces and beats are written as phrases and resolved to exact word times in words_fixed.json:
- piece("first words", "last words", near): from the start of the first word of "first words" to the end of the last
  word of "last words" (searched after the first one). It is then cut against the full episode's EDL, so fillers,
  stutters and pauses stay out.
- at("words", near): start time of the first word.
- hook: pieces played first (taken out of their place in the story, so nothing is heard twice)
- story: pieces in film order
- beats: graphics on the words they illustrate. Text in <b> is yellow. On-screen text is BM.
- music: Kevin MacLeod (incompetech.com), CC BY 4.0
"""
import json, os, re

S = os.environ.get("S", "/tmp/claude-0/s/957686053644/scratchpad")
_W = [w for w in json.load(open(os.path.join(S, "full17", "words_fixed.json"))) if w["s"] is not None]
_norm = lambda x: re.sub(r"[^a-z0-9'%-]", "", x.lower().replace("’", "'"))
_T = [_norm(w["w"]) for w in _W]


def _find(phrase, near, win=30.0, after=None):
    toks = [_norm(x) for x in phrase.split()]
    best = None
    for i in range(len(_W)):
        s = _W[i]["s"]
        if abs(s - near) > win or (after is not None and s < after):
            continue
        if _T[i:i + len(toks)] == toks:
            d = abs(s - near) if after is None else s - after
            if best is None or d < best[0]:
                best = (d, i)
    assert best, f"phrase not found: {phrase!r} near {near}"
    return best[1], len(toks)


def at(phrase, near):
    return _W[_find(phrase, near)[0]]["s"]


def piece(p1, p2, near, *flag):
    i, _ = _find(p1, near)
    j, n = _find(p2, _W[i]["s"], win=60.0, after=_W[i]["s"])
    return (_W[i]["s"], _W[j + n - 1]["s"]) + tuple(flag)


SHORTS = {}


def short(sid, **kw):
    SHORTS[sid] = dict(id=sid, **kw)


YAM, PUGA = "yamuna", "puga"

# 1 ---------------------------------------------------------------------------------------------------------------
short("01_singapura", title="Fresh grad di Singapura", music="Touching_Moments_Two_-_Higher",
      plate=("q", "FRESH GRAD DI SINGAPURA"),
      hook=[piece("every day I call my father", "so hard for me", 230.7)],
      story=[piece("zaman tu kan", "diploma holder.", 196.1),
             piece("being like you know a full-time job", "be honest for me", 219.5),
             piece("father said no", "there is no backward", 245.5),
             piece("He said okay fine,", "still cry.", 266.0),
             piece("but yeah", "supposed to go through", 282.0)],
      beats=[
          dict(type="chip", at=at("cry", 231.5), color="red", icon="heart", text="SETIAP HARI MENANGIS", band="hook"),
          dict(type="name", who=YAM, at=at("zaman tu kan", 196.1)),
          dict(type="chip", at=at("diploma.", 200.0), color="blu", icon="grad", text="2009: GRADUATE DIPLOMA"),
          dict(type="chip", at=at("tough for me", 226.0), color="red", icon="warn", text="KERJA FULL-TIME? TOUGH!"),
          dict(type="card", at=at("father said no", 245.5), label="KATA AYAH", label_color="blu", rows=[
              ("arrow", "blu", "Dah pergi <b>sejauh ini</b>", at("so far okay", 246.0)),
              ("star", "yel", "Bukan semua orang <b>dapat peluang</b>", at("not everyone gets", 256.3)),
              ("stop", "red", "Tiada jalan <b>undur</b>", at("there is no backward", 262.0))]),
          dict(type="chip", at=at("didn't give up,", 284.0), color="grn", icon="tick", text="TAK GIVE UP!"),
      ],
      emph={"father": "blu", "cry": "red", "cry.": "red", "tough": "red", "diploma": "blu", "opportunity": "grn",
            "backward": "red", "give": "grn", "2009": "yel"})

# 2 ---------------------------------------------------------------------------------------------------------------
short("02_housecall", title="Mula dengan house call", music="Inspired",
      plate=("run", "DARI HOUSE CALL KE KLINIK"),
      hook=[piece("I terpaksa balik,", "I got no choice.", 326.0)],
      story=[piece("I was in urge", "house call only actually.", 311.0),
             piece("so it was first with the house calls", "it's not like", 339.0),
             piece("What kind of challenges", "for this life.", 414.7),
             piece("so being a physio for many years", "totally not easy", 432.8),
             piece("So I called up my friends", "one by one actually", 455.8),
             piece("and then you create your logo", "you give your name", 467.9),
             piece("so I called up and asked", "for a start", 491.0)],
      beats=[
          dict(type="chip", at=at("no choice.", 329.5), color="red", icon="warn", text="TERPAKSA!", band="hook"),
          dict(type="name", who=YAM, at=at("I was in urge", 311.0)),
          dict(type="chip", at=at("house call only", 318.0), color="grn", icon="run", text="MULA DENGAN HOUSE CALL"),
          dict(type="chip", at=at("immediately opened", 342.0), color="red", icon="cross", text="BUKAN TERUS BUKA KLINIK"),
          dict(type="name", who=PUGA, at=at("What kind of challenges", 414.7)),
          dict(type="card", at=at("So I called up my friends", 455.8), label="BELAJAR SEMUA SENDIRI", rows=[
              ("up", "blu", "<b>Facebook</b> ads", at("facebook ads", 461.0)),
              ("star", "yel", "Cipta <b>logo</b> & nama", at("create your logo", 468.0)),
              ("q", "grn", "Tanya <b>harga pasaran</b>", at("market pricing", 494.5))]),
      ],
      emph={"terpaksa": "red", "choice.": "red", "house": "grn", "call": "grn", "malaysia": "blu", "facebook": "blu",
            "logo": "yel", "pricing": "grn", "easy": "red"})

# 3 ---------------------------------------------------------------------------------------------------------------
short("03_nama", title="Kenapa nama Urban Sports & Rehab Centre?", music="Fresh_Air",
      plate=("q", "KENAPA NAMA 'URBAN'?"),
      hook=[piece("Katakan ada ankle sprain.", "buat ankle sprain.", 526.8)],
      story=[piece("saya nak tanya kenapa", "Yes.", 503.5),
             piece("Okay, see I suka", "injury cases.", 509.9),
             piece("Ada rasa tangan", "Dia tak tahu.", 533.0),
             piece("So, I want...", "sports people", 539.0),
             piece("so I want people to know", "urban actually", 556.0)],
      beats=[
          dict(type="chip", at=at("tak tahu fizio", 529.5), color="grn", icon="tick", text="FISIO BOLEH RAWAT!", band="hook"),
          dict(type="name", who=PUGA, at=at("saya nak tanya kenapa", 503.5)),
          dict(type="name", who=YAM, at=at("Okay, see I suka", 509.9)),
          dict(type="chip", at=at("sports rehab", 512.0), color="blu", icon="ball", text="SUKA SPORTS REHAB"),
          dict(type="card", at=at("Ada rasa tangan", 533.0), label="SPORTS INJURY YANG RAMAI TAK TAHU", rows=[
              ("tick", "grn", "<b>Ankle</b> sprain", at("Ada rasa tangan", 533.0)),
              ("tick", "grn", "<b>Tendinitis</b> (tangan)", at("kandinaitis.", 536.0))]),
          dict(type="stat", at=at("urban", 559.0), label="URBAN =", big="TOWN CITY", small="BANDAR"),
      ],
      emph={"ankle": "yel", "sprain.": "yel", "sprain": "yel", "fisio": "grn", "tendinitis.": "red", "sports": "blu",
            "injury": "red", "urban": "grn", "city": "blu"})

# 4 ---------------------------------------------------------------------------------------------------------------
short("04_atoz", title="Buat semuanya sendiri", music="Fearless_First",
      plate=("bolt", "CABARAN BUKA KLINIK SENDIRI"),
      hook=[piece("everything you have to get yourself", "going to help you", 611.0)],
      story=[piece("So what are the challenges", "throughout this?", 584.6),
             piece("very big challenge actually", "find uh the vendors", 590.5),
             piece("so nothing that people", "really a challenging", 616.0),
             piece("and being a mother, wife", "your family also", 622.8),
             piece("and when you start", "a big challenge", 634.3),
             piece("but looking at it now", "a lot right", 647.5)],
      beats=[
          dict(type="chip", at=at("A to Z", 613.0), color="yel", icon="bolt", text="A SAMPAI Z, SEMUA SENDIRI", band="hook"),
          dict(type="name", who=PUGA, at=at("So what are the challenges", 584.6)),
          dict(type="name", who=YAM, at=at("very big challenge actually", 590.5)),
          dict(type="card", at=at("everything you do yourself", 592.0), label="SEMUA BUAT SENDIRI", rows=[
              ("tick", "grn", "<b>Sales</b>", at("the sales party", 595.7)),
              ("tick", "grn", "<b>Marketing</b>", at("marketing party", 597.5)),
              ("tick", "grn", "Cari <b>vendor</b>", at("the vendors", 600.5))]),
          dict(type="chip", at=at("being a mother, wife", 622.8), color="red", icon="heart", text="IBU + ISTERI = LAGI MENCABAR"),
          dict(type="chip", at=at("don't have much money", 638.0), color="blu", icon="warn", text="BAJET TERHAD"),
          dict(type="chip", at=at("have gone through", 651.0), color="grn", icon="tick", text="DAH MELALUINYA!"),
      ],
      emph={"challenge": "red", "challenging": "red", "yourself": "yel", "yourself.": "yel", "mother,": "blu", "wife": "blu",
            "money": "red", "marketing": "grn", "sales": "grn"})

# 5 ---------------------------------------------------------------------------------------------------------------
short("05_suami", title="Suami: tulang belakang kejayaan", music="Heartwarming",
      plate=("heart", "DI SEBALIK KEJAYAAN SEORANG WANITA"),
      hook=[piece("among all them,", "big pillar for me,", 692.0)],
      story=[piece("it's not me alone", "helped me", 669.0),
             piece("because he understands that,", "that understanding,", 696.8),
             piece("but my husband understands", "achieve your goal", 767.5),
             piece("he will take care of the kids,", "help me a bit in the centre,", 782.0),
             piece("He will tell me,", "never mind.", 802.0),
             piece("So he said, okay,", "need to be done.", 808.9),
             piece("it's the words itself", "my husband", 818.0)],
      beats=[
          dict(type="chip", at=at("husband was", 694.0), color="yel", icon="heart", text="SUAMI = TULANG BELAKANG", band="hook"),
          dict(type="name", who=YAM, at=at("it's not me alone", 669.0)),
          dict(type="chip", at=at("not me alone", 669.5), color="blu", icon="hand", text="BUKAN SEORANG DIRI"),
          dict(type="card", at=at("he will take care of the kids,", 782.0), label="CARA SUAMI BANTU", label_color="blu", rows=[
              ("heart", "red", "Jaga <b>anak-anak</b>", at("take care of the kids,", 782.3)),
              ("hand", "grn", "Bantu di <b>centre</b>", at("help me a bit", 786.0)),
              ("tick", "blu", "<b>\"It's okay, never mind\"</b>", at("it's okay,", 803.3))]),
          dict(type="chip", at=at("I'm there to help you.", 810.0), color="grn", icon="hand", text="\"I'M THERE TO HELP YOU\""),
          dict(type="chip", at=at("I'm blessed", 825.0), color="yel", icon="star", text="RASA BERSYUKUR"),
      ],
      emph={"husband": "yel", "pillar": "yel", "alone": "red", "kids,": "red", "goal": "grn", "help": "grn", "blessed": "yel",
            "understands": "blu"})

# 6 ---------------------------------------------------------------------------------------------------------------
short("06_why", title="Always remember why we started", music="Wallpaper",
      plate=("star", "NAK MULA BISNES?"),
      hook=[piece("always remember why we started", "started this okay", 905.5)],
      story=[piece("Because you are now a lady boss", "lady boss", 863.5),
             piece("they want to start business,", "what do you say?", 871.0),
             piece("don't have choice like a and b", "walk through the a", 888.0),
             piece("you don't go walk through the business", "do not do that", 895.5),
             piece("this one not only for business", "anything why you started", 908.8),
             piece("sometimes we are so much", "comfort zone actually", 932.7),
             piece("can do it it's a matter", "you don't want to do it", 955.4),
             piece("We create it.", "That's it.", 981.0)],
      beats=[
          dict(type="chip", at=at("why we started", 906.5), color="yel", icon="star", text="INGAT KENAPA KITA MULA", band="hook"),
          dict(type="name", who=PUGA, at=at("Because you are now a lady boss", 863.5)),
          dict(type="name", who=YAM, at=at("don't have choice like a and b", 888.0)),
          dict(type="vs", at=at("a and b", 889.0), left=("JANGAN", "Plan A & B", "red", "cross"),
               at2=at("fix it a", 890.5), right=("FOKUS", "Plan A je", "grn", "tick")),
          dict(type="chip", at=at("halfway", 899.0), color="red", icon="stop", text="JANGAN BERHENTI SEPARUH JALAN"),
          dict(type="card", at=at("this one not only for business", 908.8), label="BUKAN UNTUK BISNES JE", rows=[
              ("up", "grn", "<b>Kerjaya</b>", at("career", 912.0)),
              ("heart", "red", "<b>Hubungan</b>", at("relationship", 916.0))]),
          dict(type="chip", at=at("comfort zone", 935.0), color="blu", icon="arrow", text="KELUAR DARI COMFORT ZONE"),
          dict(type="chip", at=at("We create it.", 981.0), color="grn", icon="bolt", text="KITA CIPTA PELUANG"),
      ],
      emph={"started": "yel", "business": "blu", "business,": "blu", "halfway": "red", "comfort": "grn", "zone": "grn",
            "create": "grn", "boss": "yel"})

# 7 ---------------------------------------------------------------------------------------------------------------
short("07_juggle", title="Gym pukul 6 pagi, anak & kerja", music="Upbeat_Forever",
      plate=("clock", "MACAM MANA JUGGLE SEMUA?"),
      hook=[piece("gym is my stress buster", "i get injured", 1058.0)],
      story=[piece("you as a mother", "take care of yourself?", 992.0),
             piece("Okay, saya kadang-kadang", "very supportive team.", 999.0),
             piece("So macam mana saya juggles", "multitasking.", 1023.6),
             piece("so kan petang", "I go gym.", 1046.8),
             piece("so i try to go five times", "three times", 1061.0),
             piece("need to send my son", "teach my daughter", 1072.0),
             piece("I was struggling", "my journey is.", 1098.0)],
      beats=[
          dict(type="chip", at=at("stress buster", 1058.5), color="yel", icon="bolt", text="GYM = STRESS BUSTER", band="hook"),
          dict(type="name", who=PUGA, at=at("you as a mother", 992.0)),
          dict(type="name", who=YAM, at=at("Okay, saya kadang-kadang", 999.0)),
          dict(type="chip", at=at("very supportive team.", 1006.0), color="grn", icon="hand", text="TEAM YANG SUPPORTIVE"),
          dict(type="chip", at=at("multitasking.", 1028.0), color="blu", icon="bolt", text="MULTITASKING"),
          dict(type="card", at=at("pukul nang", 1052.0), label="RUTIN HARIAN", label_color="blu", rows=[
              ("clock", "yel", "<b>6 pagi</b>: gym", at("pukul nang", 1052.0)),
              ("run", "grn", "Hantar <b>anak</b> ke sekolah", at("send my son", 1072.5)),
              ("bolt", "blu", "<b>Kerja</b>", at("go to work", 1075.0)),
              ("heart", "red", "<b>Masak</b> & ajar anak", at("i cook", 1083.0))]),
          dict(type="chip", at=at("I was struggling", 1098.0), color="red", icon="warn", text="AWAL-AWAL MEMANG STRUGGLE"),
      ],
      emph={"gym": "yel", "gym.": "yel", "stress": "red", "team.": "grn", "team": "grn", "multitasking.": "blu", "enam": "yel",
            "injured": "red", "cook": "grn", "struggling": "red"})

# 8 ---------------------------------------------------------------------------------------------------------------
short("08_sesi", title="Berapa sesi fisio yang perlu?", music="Dreamer",
      plate=("q", "BERAPA SESI FISIO PERLU?"),
      hook=[piece("so i always tell them why", "very severe correct", 1287.0)],
      story=[piece("every patients are different", "assessing them actually", 1244.5),
             piece("then when i do assessment", "need to come", 1267.8),
             piece("how many times they need to come is depending", "the severity", 1280.3),
             piece("i like to assess them", "my thumb", 1307.0),
             piece("you come for first two weeks", "weekly twice", 1432.0),
             piece("I can just give you", "how long it takes", 1448.0)],
      beats=[
          dict(type="chip", at=at("so late", 1289.0), color="red", icon="clock", text="KENAPA DATANG LAMBAT?", band="hook"),
          dict(type="name", who=YAM, at=at("every patients are different", 1244.5)),
          dict(type="chip", at=at("their recovery is different", 1251.0), color="blu", icon="tick", text="SETIAP PESAKIT BERBEZA"),
          dict(type="chip", at=at("then when i do assessment", 1267.8), color="grn", icon="hand", text="ASSESSMENT DULU"),
          dict(type="chip", at=at("the severity", 1282.5), color="yel", icon="warn", text="IKUT TAHAP KETERUKAN"),
          dict(type="card", at=at("you come for first two weeks", 1432.0), label="CONTOH JADUAL", rows=[
              ("clock", "red", "Teruk: <b>3x seminggu</b> dulu", at("three times", 1434.5)),
              ("clock", "grn", "Tak teruk: <b>1-2x seminggu</b>", at("weekly once", 1440.0))]),
          dict(type="chip", at=at("rough estimate", 1450.0), color="blu", icon="q", text="ANGGARAN, BUKAN JANJI"),
      ],
      emph={"late": "red", "late.": "red", "different": "blu", "assessing": "grn", "assessment": "grn", "assess": "grn",
            "severity": "yel", "weeks": "yel", "estimate": "blu"})

# 9 ---------------------------------------------------------------------------------------------------------------
short("09_google", title="Pesakit diagnose sendiri?", music="Easy_Lemon",
      plate=("q", "PESAKIT DIAGNOSE SENDIRI?"),
      hook=[piece("sometimes they come with their own diagnosis", "diagnosis", 1347.3)],
      story=[piece("so for that kind of patients", "handle it", 1350.0),
             piece("now with the technologies", "very smart", 1355.0),
             piece("before we do something,", "chat GPT,", 1364.0),
             piece("i always have a vision", "make you to come", 1380.5),
             piece("so you can go but make sure", "ask you to do", 1388.4),
             piece("but they never assess you thoroughly", "thoroughly", 1400.0),
             piece("even though a doctor", "assess them thoroughly", 1408.0)],
      beats=[
          dict(type="chip", at=at("own diagnosis", 1348.5), color="yel", icon="q", text="DIAGNOSIS SENDIRI?", band="hook"),
          dict(type="name", who=PUGA, at=at("so for that kind of patients", 1350.0)),
          dict(type="name", who=YAM, at=at("now with the technologies", 1355.0)),
          dict(type="card", at=at("youtubes", 1356.5), label="SUMBER INFO PESAKIT", label_color="blu", rows=[
              ("up", "red", "<b>YouTube</b>", at("youtubes", 1356.5)),
              ("q", "blu", "<b>Google</b>", at("Google,", 1368.0)),
              ("bolt", "grn", "<b>ChatGPT</b>", at("chat GPT,", 1369.9))]),
          dict(type="chip", at=at("not here to convince", 1382.5), color="blu", icon="hand", text="BUKAN UNTUK PAKSA"),
          dict(type="chip", at=at("never assess you", 1400.5), color="red", icon="cross", text="TAK DI-ASSESS BETUL-BETUL"),
          dict(type="chip", at=at("still assess them", 1411.5), color="grn", icon="tick", text="ASSESSMENT MENYELURUH"),
      ],
      emph={"diagnosis": "yel", "diagnosis.": "yel", "smart": "blu", "Google,": "blu", "ChatGPT,": "grn", "convince": "red",
            "thoroughly": "grn", "thoroughly.": "grn", "doctor": "blu"})

# 10 --------------------------------------------------------------------------------------------------------------
short("10_student", title="Nak jadi fisio? Dengar ni dulu", music="Morning",
      plate=("grad", "NAK JADI FISIO?"),
      hook=[piece("make sure you are ready", "ready to help people", 1676.0)],
      story=[piece("now there's few students", "what will you say", 1651.2),
             piece("physio nurse doctor", "pure kind of job role", 1686.5),
             piece("because you're helping a lot of people", "discomfort, pain.", 1691.0),
             piece("put yourself in their shoes", "going through.", 1745.0),
             piece("boleh jalan.", "so happy to hear that.", 1771.0)],
      beats=[
          dict(type="chip", at=at("ready to help people", 1679.5), color="grn", icon="hand", text="SEDIA BANTU ORANG?", band="hook"),
          dict(type="name", who=PUGA, at=at("now there's few students", 1651.2)),
          dict(type="name", who=YAM, at=at("physio nurse doctor", 1686.5)),
          dict(type="chip", at=at("very pure", 1689.0), color="blu", icon="heart", text="KERJA YANG MURNI"),
          dict(type="card", at=at("You gain their strength", 1699.0), label="FISIO BANTU PESAKIT", rows=[
              ("up", "grn", "<b>Kekuatan</b> kembali", at("strength back,", 1700.5)),
              ("star", "yel", "<b>Keyakinan</b> kembali", at("confidence back,", 1703.0)),
              ("run", "blu", "<b>Berjalan</b> tanpa sakit", at("walk without", 1706.5))]),
          dict(type="chip", at=at("put yourself in their shoes", 1745.0), color="yel", icon="heart", text="LETAK DIRI DI TEMPAT MEREKA"),
          dict(type="chip", at=at("boleh lari.", 1773.5), color="grn", icon="run", text="DARI JALAN, BOLEH LARI!"),
      ],
      emph={"ready": "grn", "help": "grn", "physio": "blu", "pure": "blu", "strength": "grn", "confidence": "yel",
            "pain.": "red", "shoes": "yel", "lari.": "grn", "happy": "yel"})

# 11 --------------------------------------------------------------------------------------------------------------
short("11_gerak", title="Ubat terbaik untuk badan", music="Carefree",
      plate=("run", "KENAPA KENA JAGA DIRI?"),
      hook=[piece("the best medicine for our body", "better it is your body.", 1897.5)],
      story=[piece("why it's very important", "ourselves", 1830.8),
             piece("you want to depend on people when you have pain", "when you have pain", 1838.9),
             piece("you must be independent", "stand on your feet", 1853.0),
             piece("get yourself treat fast", "going to suffer", 1883.5),
             piece("we are talking about prevention", "walk more", 1909.5),
             piece("people ask me how I'm so active,", "start with baby step", 1963.5),
             piece("So, you start with small,", "change actually.", 1978.5)],
      beats=[
          dict(type="chip", at=at("movement.", 1900.0), color="grn", icon="run", text="BERGERAK = UBAT TERBAIK", band="hook"),
          dict(type="name", who=PUGA, at=at("why it's very important", 1830.8)),
          dict(type="name", who=YAM, at=at("you want to depend on people when you have pain", 1838.9)),
          dict(type="chip", at=at("you must be independent", 1853.0), color="blu", icon="tick", text="JADI INDEPENDENT"),
          dict(type="chip", at=at("get yourself treat fast", 1883.5), color="red", icon="clock", text="RAWAT CEPAT, JANGAN TUNGGU TERUK"),
          dict(type="card", at=at("we are talking about prevention", 1909.5), label="MULA DENGAN BABY STEPS", rows=[
              ("shield", "grn", "<b>Pencegahan</b>", at("prevention", 1910.5)),
              ("run", "blu", "<b>Jalan</b> lebih banyak", at("walk more", 1913.0)),
              ("up", "yel", "Satu <b>langkah</b> setiap masa", at("start with baby step", 1966.5))]),
      ],
      emph={"medicine": "grn", "movement.": "grn", "move,": "grn", "independent": "blu", "fast": "red", "suffer": "red",
            "prevention": "grn", "baby": "yel", "active,": "blu", "small,": "yel"})

# 12 --------------------------------------------------------------------------------------------------------------
short("12_complain", title="Makin complain, makin negatif", music="Movement_Proposition",
      plate=("warn", "JANGAN COMPLAIN"),
      hook=[piece("the more you complain,", "me lah okay", 2132.5)],
      story=[piece("Now when you get an opportunity,", "You shouldn't complain.", 2112.0),
             piece("Even I forget myself,", "I'll stop.", 2125.0),
             piece("when you want to go higher", "comfort zone", 2141.0),
             piece("you have to go through the obstacles", "sit there and cry", 2156.5),
             piece("if let's say you got stuck", "sit there and cry", 2169.3),
             piece("There are two types of people,", "come out from there.", 2178.9)],
      beats=[
          dict(type="chip", at=at("negativity", 2134.5), color="red", icon="warn", text="COMPLAIN = TARIK NEGATIF", band="hook"),
          dict(type="name", who=YAM, at=at("Now when you get an opportunity,", 2112.0)),
          dict(type="chip", at=at("craft it.", 2116.5), color="grn", icon="hand", text="DAPAT PELUANG? GRAB!"),
          dict(type="chip", at=at("nothing comes easy", 2146.5), color="yel", icon="bolt", text="TIADA YANG MUDAH"),
          dict(type="chip", at=at("caught by a fire", 2172.0), color="red", icon="fire", text="TERPERANGKAP DALAM KEBAKARAN?"),
          dict(type="vs", at=at("either you sit there", 2179.8), left=("PILIHAN 1", "Duduk & menangis", "red", "cross"),
               at2=at("or you come out", 2181.5), right=("PILIHAN 2", "Cari jalan keluar", "grn", "tick"),
               win=("R", at("come out from there.", 2182.5))),
      ],
      emph={"complain,": "red", "complain.": "red", "complain": "red", "negativity": "red", "opportunity,": "grn", "grab": "grn",
            "obstacles": "yel", "fire": "red", "cry": "blu", "cry.": "blu", "easy": "yel"})

# 13 --------------------------------------------------------------------------------------------------------------
short("13_amirul", title="Kenal potensi team", music="Wholesome",
      plate=("star", "MACAM MANA KENAL POTENSI TEAM?"),
      hook=[piece("he is so confident", "compliment him", 2379.5)],
      story=[piece("so how you will identify", "capability actually.", 2275.7),
             piece("Okay, when this boy Amirul", "fresh grad,", 2303.5),
             piece("but when I saw him,", "he can do it", 2316.8),
             piece("He is very reluctant", "or not.", 2327.0),
             piece("But one good thing", "he will do.", 2332.0),
             piece("he gave me that chance", "skill tests", 2364.0),
             piece("so when i told him okay", "the trapeze", 2384.0),
             piece("i can see he's happy", "he's happy", 2389.0)],
      beats=[
          dict(type="chip", at=at("so confident", 2380.5), color="grn", icon="star", text="PESAKIT PUN PUJI", band="hook"),
          dict(type="name", who=PUGA, at=at("so how you will identify", 2275.7)),
          dict(type="name", who=YAM, at=at("Okay, when this boy Amirul", 2303.5)),
          dict(type="card", at=at("he was a boy", 2306.0), label="AMIRUL: DULU", label_color="red", rows=[
              ("q", "red", "<b>Fresh grad</b>, tak tahu apa-apa", at("fresh grad,", 2310.0)),
              ("warn", "yel", "Ragu-ragu <b>boleh buat ke tak</b>", at("very reluctant", 2328.5))]),
          dict(type="chip", at=at("never complain", 2336.5), color="grn", icon="tick", text="TAK PERNAH COMPLAIN"),
          dict(type="card", at=at("we will do coaching", 2369.0), label="BOS BANTU", label_color="blu", rows=[
              ("hand", "blu", "<b>Coaching</b>", at("we will do coaching", 2369.0)),
              ("tick", "grn", "<b>Skill test</b> mingguan", at("skill tests", 2371.5))]),
          dict(type="chip", at=at("carry out the senior", 2386.0), color="yel", icon="up", text="KINI: SENIOR SPORTS THERAPIST"),
      ],
      emph={"capability": "yel", "Amirul": "grn", "fresh": "blu", "reluctant": "red", "complain": "grn", "coaching": "blu",
            "senior": "yel", "confident": "grn", "happy": "yel"})

# 14 --------------------------------------------------------------------------------------------------------------
short("14_feeldown", title="It's okay to feel down", music="Healing",
      plate=("heart", "BILA RASA NAK GIVE UP"),
      hook=[piece("it's okay to feel down you are human", "you're not a god", 3065.0)],
      story=[piece("this is one thing they can learn from you", "belief in yourself", 3038.0),
             piece("just believe yourself", "Just do it", 3045.0),
             piece("if you think you can't", "feel down", 3050.5),
             piece("give yourself time", "you feel down", 3061.0),
             piece("So it's okay to feel down.", "Come on.", 3068.6),
             piece("Because by the time", "move forward already.", 3074.0),
             piece("i also have bad days", "it was so bad", 3178.0),
             piece("but there are only one day", "I'll find a way", 3188.0)],
      beats=[
          dict(type="chip", at=at("you are human", 3066.5), color="yel", icon="heart", text="KITA MANUSIA BIASA", band="hook"),
          dict(type="name", who=PUGA, at=at("this is one thing they can learn from you", 3038.0)),
          dict(type="name", who=YAM, at=at("just believe yourself", 3045.0)),
          dict(type="chip", at=at("believe yourself", 3045.5), color="grn", icon="star", text="PERCAYA DIRI SENDIRI"),
          dict(type="card", at=at("give yourself time", 3061.0), label="BILA RASA DOWN", label_color="blu", rows=[
              ("clock", "blu", "Beri masa <b>1 hari</b>", at("about one day", 3062.0)),
              ("heart", "red", "Menangis? <b>Tak apa</b>", at("So it's okay to feel down.", 3068.6)),
              ("bolt", "yel", "Lepas tu, <b>snap up!</b>", at("snap up.", 3071.0))]),
          dict(type="chip", at=at("i also have bad days", 3178.0), color="red", icon="warn", text="BOS PUN ADA BAD DAYS"),
          dict(type="chip", at=at("only one day", 3189.0), color="grn", icon="tick", text="CUMA SEHARI, LEPAS TU BANGKIT"),
      ],
      emph={"down": "blu", "down.": "blu", "human": "yel", "believe": "grn", "cry": "red", "snap": "yel", "up.": "yel",
            "bad": "red", "way": "grn", "forward": "grn"})

# 15 --------------------------------------------------------------------------------------------------------------
short("15_tidur", title="Saat paling gembira sebagai fisio", music="Lasting_Hope",
      plate=("heart", "SAAT PALING GEMBIRA SEBAGAI FISIO"),
      hook=[piece("when my patient comes", "the most happy", 2643.0)],
      story=[piece("So how would you feel", "remembering you.", 1182.0),
             piece("Oh, I feel so grateful", "I feel very happy", 1186.8),
             piece("dah boleh jalan", "Wow.", 1200.0),
             piece("this sleep is very important", "they can sleep", 2651.5),
             piece("they miss their peace,", "the most pleasure,", 2657.0)],
      beats=[
          dict(type="chip", at=at("today i can sleep", 2645.5), color="yel", icon="star", text="\"TODAY I CAN SLEEP\"", band="hook"),
          dict(type="name", who=PUGA, at=at("So how would you feel", 1182.0)),
          dict(type="name", who=YAM, at=at("Oh, I feel so grateful", 1186.8)),
          dict(type="card", at=at("dah boleh jalan", 1200.0), label="BILA PESAKIT PULIH", rows=[
              ("run", "grn", "<b>Jalan</b> tanpa sakit", at("dah boleh jalan", 1200.0)),
              ("heart", "blu", "<b>Tidur</b> tanpa sakit", at("dah boleh tidur", 1202.8)),
              ("tick", "yel", "<b>Buat kerja</b> macam biasa", at("dah boleh buat", 1204.8))]),
          dict(type="chip", at=at("sleep at night", 2654.5), color="blu", icon="clock", text="TIDUR MALAM = PERJUANGAN"),
          dict(type="chip", at=at("the most pleasure,", 2666.0), color="grn", icon="heart", text="KEPUASAN PALING BESAR"),
      ],
      emph={"sleep": "blu", "sleep.": "blu", "happy": "yel", "happy.": "yel", "grateful": "grn", "recover": "grn",
            "jalan": "grn", "tidur": "blu", "peace,": "grn", "pleasure,": "yel", "Wow.": "yel"})
