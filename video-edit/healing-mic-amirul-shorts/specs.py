"""10 TikTok shorts from the full Healing Mic episode "Di Sebalik Seorang Sports Therapist" (Amirul Akmal with Puga).
The stroke uncle story is already its own short (video-edit/healing-mic-amirul-hf), so it is not repeated here.

All times are source times on the joined IMG_9814 + IMG_9815 timeline of video-edit/healing-mic-amirul-full
(IMG_9815 starts at 1048.1 s). A piece (a, b) runs from the word that starts at a to the end of the word that starts at b;
it is then cut against the full episode's EDL, so fillers, stutters and pauses over 0.4 s stay out.
- hook: pieces played first (taken out of their place in the story, so nothing repeats)
- story: pieces in film order
- beats: graphics on the words they illustrate. `at` / `until` are word start times (until defaults to the next beat
  in the band or the end of the story). Text in <b> is yellow.
- music: Kevin MacLeod (incompetech.com), CC BY 4.0
"""

SHORTS = {}


def short(sid, **kw):
    SHORTS[sid] = dict(id=sid, **kw)


# 1 ---------------------------------------------------------------------------------------------------------------
short("01_bola", title="Dulu nak jadi pemain bola", music="Inspired",
      plate=("q", "KENAPA JADI SPORTS THERAPIST?"),
      hook=[(267.46, 274.34)],
      story=[(226.80, 231.62), (232.38, 246.52), (251.68, 256.50), (275.40, 293.60)],
      beats=[
          dict(type="chip", at=268.60, color="red", icon="cross", text="NAK JADI ATLET?", band="hook"),
          dict(type="chip", at=273.80, color="grn", icon="tick", text="TOLONG ATLET", band="hook2"),
          dict(type="name", who="puga", at=226.80),
          dict(type="name", who="amirul", at=232.38),
          dict(type="card", at=236.22, label="MINAT SUKAN SEJAK SEKOLAH", rows=[
              ("ball", "grn", "Bola sepak", 240.34), ("ball", "blu", "Handball", 241.26),
              ("ball", "yel", "Volleyball", 243.46), ("run", "red", "Lari 100 meter", 243.98)]),
          dict(type="chip", at=252.16, color="blu", icon="grad", text="FORM 5: TARGET SPORTS SCIENCE"),
          dict(type="vs", at=277.60, left=("DULU", "Nak jadi pemain bola", "red", "ball"),
               at2=285.18, right=("SEKARANG", "Tolong atlet", "grn", "tick")),
          dict(type="card", at=287.06, label="BANTU ATLET DARI SEGI", rows=[
              ("tick", "grn", "Injury", 287.48), ("tick", "grn", "Training", 291.12), ("tick", "grn", "Performance", 292.88)]),
      ],
      emph={"atlet": "red", "atlet,": "red", "tolong": "grn", "sukan.": "grn", "sukan": "grn", "science": "blu",
            "bola": "yel", "injury": "red", "training": "blu", "performance": "grn", "susah": "red"})

# 2 ---------------------------------------------------------------------------------------------------------------
short("02_lifestyle", title="Ramai dah mula bersukan, tapi...", music="Fresh_Air",
      plate=("warn", "RAMAI DAH MULA BERSUKAN, TAPI..."),
      hook=[(330.21, 335.01)],
      story=[(305.66, 310.39), (312.05, 328.75), (329.03, 329.97), (336.23, 347.39, "join")],
      beats=[
          dict(type="chip", at=332.99, color="yel", icon="bolt", text="KNOWLEDGE UNTUK RECOVERY", band="hook"),
          dict(type="name", who="amirul", at=305.66),
          dict(type="card", at=309.43, label="HEALTHY LIFESTYLE", rows=[
              ("up", "grn", "Post di <b>TikTok, IG, YouTube</b>", 314.97), ("run", "blu", "Pergi <b>running</b>, event running", 318.87),
              ("ball", "yel", "Main <b>bola sepak</b> every week", 323.47)]),
          dict(type="chip", at=328.13, color="grn", icon="tick", text="MESTI BAGUS!"),
          dict(type="card", at=329.03, label="TAPI KENA TAHU", label_color="red", rows=[
              ("q", "yel", "Badan boleh <b>teruskan</b> ke tak?", 339.69), ("bolt", "grn", "Bila nak <b>PUSH</b>", 344.47),
              ("stop", "red", "Bila nak <b>STOP</b>", 345.17)]),
          dict(type="chip", at=346.27, color="red", icon="shield", text="ELAK INJURY"),
      ],
      emph={"knowledge": "yel", "recovery": "grn", "running": "blu", "push": "grn", "stop": "red", "injury": "red",
            "healthy": "grn", "bagus": "grn", "tiktok": "blu"})

# 3 ---------------------------------------------------------------------------------------------------------------
short("03_coach", title="Coach vs sports therapist", music="Fearless_First",
      plate=("whistle", "COACH VS SPORTS THERAPIST"),
      hook=[(509.32, 515.26)],
      story=[(469.15, 483.07), (484.42, 488.38), (488.70, 494.18), (494.44, 499.50), (500.48, 507.22), (515.52, 527.86)],
      beats=[
          dict(type="chip", at=511.58, color="yel", icon="clock", text="BERAPA LAMA KENA REHAT?", band="hook"),
          dict(type="chip", at=512.76, color="blu", icon="q", text="BILA BOLEH MAIN BALIK?", band="hook2"),
          dict(type="name", who="amirul", at=469.15),
          dict(type="card", at=473.81, label="COACH", label_color="blu", rows=[
              ("whistle", "blu", "Fokus <b>taktikal</b>", 479.95), ("up", "blu", "<b>Perform</b> masa game", 493.18)]),
          dict(type="chip", at=496.34, color="red", icon="q", text="INJURY? COACH TAK TAHU DETAIL"),
          dict(type="chip", at=506.74, color="yel", icon="bolt", text="BOLEH PUSH KE TAK?"),
          dict(type="card", at=515.80, label="SPORTS THERAPIST", rows=[
              ("clock", "grn", "Tentukan <b>berapa lama</b> recovery", 520.32), ("tick", "grn", "Cara buat <b>recovery</b>", 523.46),
              ("up", "grn", "<b>Perform</b> macam sebelum ni", 526.22)]),
      ],
      emph={"coach": "blu", "injury": "red", "injury,": "red", "rehat": "yel", "taktikal": "blu", "recovery": "grn",
            "recovery,": "grn", "detail": "red", "perform": "grn", "push": "yel"})

# 4 ---------------------------------------------------------------------------------------------------------------
short("04_cedera", title="Sports therapist pun boleh cedera", music="Carefree",
      plate=("ball", "KISAH DI PADANG BOLA"),
      hook=[(710.70, 715.98)],
      story=[(651.92, 664.37), (664.72, 674.70), (675.62, 685.22), (695.80, 700.92), (701.86, 703.28), (705.44, 708.32)],
      beats=[
          dict(type="chip", at=712.24, color="red", icon="warn", text="THERAPIST PUN BOLEH CEDERA", band="hook"),
          dict(type="name", who="puga", at=651.92),
          dict(type="name", who="amirul", at=664.72),
          dict(type="card", at=667.74, label="DI PADANG", label_color="blu", rows=[
              ("run", "blu", "Lompat", 672.44), ("down", "yel", "Landing", 672.86), ("cross", "red", "Jatuh: <b>ankle terseliuh</b>", 674.22)]),
          dict(type="card", at=680.18, label="CHECK DULU", label_color="red", rows=[
              ("q", "red", "Patah?", 683.82), ("q", "red", "Koyak?", 684.62), ("q", "red", "Ligament?", 685.22)]),
          dict(type="chip", at=698.92, color="blu", icon="arrow", text="TERUK? REFER KE KLINIK"),
          dict(type="chip", at=703.08, color="yel", icon="warn", text="SAYA PUN PERNAH CEDERA"),
      ],
      emph={"injury": "red", "injury.": "red", "injury,": "red", "jatuh.": "red", "jatuh": "red", "terseliuh.": "red",
            "patah": "red", "koyak": "red", "ligament": "red", "refer": "blu", "teruk": "yel", "tackle": "yel"})

# 5 ---------------------------------------------------------------------------------------------------------------
short("05_student", title="Nasihat untuk student", music="Exhilarate",
      plate=("grad", "NASIHAT UNTUK STUDENT"),
      hook=[(819.78, 825.02)],
      story=[(737.70, 744.46), (751.49, 757.81), (764.75, 771.67), (773.01, 776.81), (777.95, 791.35), (791.71, 805.71),
             (806.11, 807.31), (810.05, 813.63)],
      beats=[
          dict(type="chip", at=820.64, color="grn", icon="grad", text="MASTER ANATOMI & OTOT", band="hook"),
          dict(type="name", who="puga", at=737.70),
          dict(type="name", who="amirul", at=751.49),
          dict(type="card", at=754.07, label="UNTUK STUDENT", label_color="blu", rows=[
              ("grad", "blu", "Sports therapy", 754.69), ("grad", "blu", "Sports rehab", 755.91), ("grad", "blu", "Sports science", 756.87)]),
          dict(type="chip", at=770.65, color="yel", icon="bolt", text="KENAL OTOT & PERGERAKAN"),
          dict(type="card", at=780.13, label="QUADS: 3 OTOT PENTING", rows=[
              ("tick", "grn", "Vastus <b>medialis</b>", 784.45), ("tick", "grn", "Vastus <b>intermedius</b>", 785.17),
              ("tick", "grn", "Vastus <b>lateralis</b>", 785.97)]),
          dict(type="card", at=797.41, label="CONTOH: SAKIT LUTUT", label_color="red", rows=[
              ("cross", "red", "Naik tangga: <b>sakit</b>", 799.73), ("tick", "grn", "Berjalan: tak sakit", 801.29),
              ("tick", "grn", "Berlari: tak sakit", 802.07)]),
          dict(type="chip", at=812.57, color="blu", icon="q", text="OTOT MANA YANG CEDERA?"),
      ],
      emph={"anatomi,": "grn", "muscle": "yel", "quads": "blu", "quads.": "blu", "3": "yel", "lutut": "red",
            "tangga": "red", "master": "grn", "knowledge": "yel", "injury.": "red"})

# 6 ---------------------------------------------------------------------------------------------------------------
short("06_mesin", title="Jangan bergantung pada mesin", music="Dreamer",
      plate=("hand", "PESANAN SPORTS THERAPIST"),
      hook=[(846.38, 849.66)],
      story=[(829.50, 845.50), (850.66, 865.76), (866.48, 876.40)],
      beats=[
          dict(type="chip", at=848.22, color="red", icon="cross", text="JANGAN BERGANTUNG PADA MESIN", band="hook"),
          dict(type="name", who="amirul", at=829.50),
          dict(type="chip", at=836.50, color="grn", icon="hand", text="HANDS-ON SANGAT PENTING"),
          dict(type="card", at=841.90, label="MESIN DI KLINIK", label_color="blu", rows=[
              ("bolt", "blu", "Ultrasound", 842.40), ("bolt", "blu", "TENS", 843.44), ("bolt", "blu", "Shockwave", 845.50)]),
          dict(type="card", at=852.70, label="HANDS-ON", rows=[
              ("hand", "grn", "Release muscle", 856.26), ("hand", "grn", "Joint mob", 858.30)]),
          dict(type="chip", at=862.84, color="red", icon="clock", text="MESIN JE? LAMBAT BAIK"),
          dict(type="card", at=867.62, label="+ EXERCISE", label_color="blu", rows=[
              ("up", "grn", "Kuatkan otot pesakit", 871.46), ("q", "yel", "Cari otot yang <b>weak</b>", 876.40)]),
      ],
      emph={"mesin.": "red", "mesin": "red", "hands-on": "grn", "hands-on.": "grn", "penting,": "grn", "lambat": "red",
            "exercise": "blu", "weak": "yel", "ultrasound,": "blu", "shockwave,": "blu"})

# 7 ---------------------------------------------------------------------------------------------------------------
short("07_massage", title="Fungsi sport massage", music="Easy_Lemon",
      plate=("hand", "FUNGSI SPORT MASSAGE"),
      hook=[(1039.73, 1044.53)],
      story=[(941.59, 942.97), (944.19, 948.01), (952.45, 956.59), (957.47, 969.39), (970.33, 976.63), (1010.20, 1022.48),
             (1025.66, 1031.33)],
      beats=[
          dict(type="chip", at=1044.01, color="grn", icon="shield", text="KURANGKAN RISIKO INJURY", band="hook"),
          dict(type="name", who="puga", at=941.59),
          dict(type="name", who="amirul", at=944.19),
          dict(type="card", at=946.25, label="FUNGSI SPORT MASSAGE", rows=[
              ("tick", "grn", "Kurangkan <b>muscle tightness</b>", 947.75), ("tick", "grn", "Improve <b>blood circulation</b>", 953.39),
              ("tick", "grn", "Improve <b>fleksibiliti & mobility</b>", 955.23)]),
          dict(type="stat", at=964.57, label="BERSUKAN", big="5-7X", small="SEMINGGU"),
          dict(type="card", at=970.33, label="BUAT SPORT MASSAGE", label_color="blu", rows=[
              ("clock", "yel", "Setiap <b>2 minggu</b>", 973.09), ("clock", "yel", "atau <b>1 bulan</b> sekali", 974.41)]),
          dict(type="chip", at=1013.48, color="red", icon="warn", text="QUADS RASA KETAT"),
          dict(type="chip", at=1022.08, color="yel", icon="q", text="FOAM ROLLER? STILL SAMA"),
          dict(type="chip", at=1029.39, color="grn", icon="hand", text="TARGET MUSCLE KNOT"),
      ],
      emph={"tightness": "red", "tightness.": "red", "circulation,": "grn", "mobility": "grn", "minggu": "yel", "bulan": "yel",
            "ketat": "red", "ketat,": "red", "ketat.": "red", "injury": "red", "injury.": "red", "knot,": "yel", "risiko": "red",
            "maintenance": "blu"})

# 8 ---------------------------------------------------------------------------------------------------------------
short("08_acl", title="Pesakit ACL nak main badminton balik", music="Lasting_Hope",
      plate=("heart", "PESAKIT ACL PERTAMA SAYA"),
      hook=[(1095.60, 1097.34)],
      story=[(1074.32, 1080.82), (1084.36, 1090.22), (1097.68, 1102.08), (1119.02, 1121.52), (1124.14, 1126.76),
             (1127.44, 1129.44), (1150.90, 1155.30), (1155.60, 1158.44), (1175.10, 1190.16)],
      beats=[
          dict(type="chip", at=1096.32, color="blu", icon="shuttle", text="NAK MAIN BADMINTON BALIK", band="hook"),
          dict(type="name", who="amirul", at=1074.32),
          dict(type="chip", at=1076.78, color="red", icon="knee", text="ACL: LEPAS OPERATION"),
          dict(type="chip", at=1089.60, color="yel", icon="clock", text="OPERATION DALAM 2 MINGGU"),
          dict(type="chip", at=1100.74, color="blu", icon="shuttle", text="MAIN BADMINTON HARI-HARI"),
          dict(type="stat", at=1120.36, label="REHAB DI URBAN", big="1 TAHUN", small="CONSISTENT"),
          dict(type="bar", at=1152.38, label="PERFORMANCE", pct=80),
          dict(type="chip", at=1157.06, color="grn", icon="shuttle", text="DAH MAIN BADMINTON BALIK"),
          dict(type="card", at=1176.40, label="PROGRESS", rows=[
              ("cane", "red", "Jalan pakai tongkat", 1179.46), ("cane", "yel", "Buang satu tongkat", 1181.84),
              ("tick", "grn", "Tak pakai tongkat", 1183.24), ("run", "grn", "Boleh <b>berlari</b>", 1186.42)]),
      ],
      emph={"badminton": "blu", "acl": "red", "operation": "red", "tahun": "yel", "consistent": "grn", "80%": "grn",
            "tongkat": "yel", "berlari": "grn", "happy": "grn", "recover": "grn", "progress": "grn"})

# 9 ---------------------------------------------------------------------------------------------------------------
short("09_giveup", title="Pernah rasa nak give up?", music="Heartwarming",
      plate=("heart", "PERNAH RASA NAK GIVE UP?"),
      hook=[(1331.10, 1337.50)],
      story=[(1301.51, 1306.97), (1308.34, 1314.54), (1316.62, 1318.78), (1319.10, 1325.48), (1345.92, 1351.44),
             (1357.24, 1359.78), (1361.56, 1375.10)],
      beats=[
          dict(type="chip", at=1333.60, color="red", icon="heart", text="DALAM DIAM, DIA DOAKAN KITA", band="hook"),
          dict(type="name", who="puga", at=1301.51),
          dict(type="name", who="amirul", at=1308.34),
          dict(type="chip", at=1311.26, color="yel", icon="warn", text="HAMPIR GIVE UP"),
          dict(type="chip", at=1317.56, color="red", icon="clock", text="BANYAK PATIENT, TAK ADA MASA"),
          dict(type="chip", at=1325.20, color="grn", icon="heart", text="KITA NAK TOLONG ORANG"),
          dict(type="chip", at=1350.26, color="blu", icon="star", text="ADA GANJARAN"),
          dict(type="chip", at=1358.46, color="grn", icon="up", text="TENGOK PROGRESS, LAGI SEMANGAT"),
          dict(type="card", at=1362.26, label="PESAKIT PUN", label_color="blu", rows=[
              ("tick", "grn", "Bagi <b>commitment</b>", 1364.72), ("clock", "yel", "Datang hari-hari", 1366.22),
              ("heart", "red", "Nak <b>sembuh</b> balik", 1373.52)]),
      ],
      emph={"doakan": "red", "happy": "grn", "give": "yel", "ganjaran": "blu", "semangat": "grn", "progress": "grn",
            "tolong": "grn", "commitment": "blu", "sembuh": "grn"})

# 10 --------------------------------------------------------------------------------------------------------------
short("10_rapid", title="Rapid fire", music="Daily_Beetle",
      plate=("fire", "RAPID FIRE BERSAMA AMIRUL"), plate_persist=True,
      hook=[],
      story=[(1605.85, 1608.23), (1608.95, 1623.90), (1624.78, 1629.94)],
      beats=[
          dict(type="vs", at=1608.95, left=("", "NASI LEMAK", "nav", None), right=("", "ROTI CANAI", "nav", None), win=("L", 1611.27)),
          dict(type="vs", at=1612.21, left=("", "WORKOUT PAGI", "nav", None), right=("", "MALAM", "nav", None), win=("R", 1614.85)),
          dict(type="vs", at=1616.11, left=("", "JOGGING", "nav", None), right=("", "GYM", "nav", None), win=("L", 1618.49)),
          dict(type="vs", at=1619.07, left=("", "FOOTBALL", "nav", None), right=("", "JOGGING", "nav", None), win=("L", 1620.89)),
          dict(type="vs", at=1622.43, left=("", "FOOTBALL", "nav", None), right=("", "TIDUR", "nav", None), win=("L", 1623.90)),
          dict(type="vs", at=1624.78, left=("", "RAWAT PESAKIT", "nav", None), right=("", "TIKTOK LIVE", "nav", None), win=("L", 1626.98)),
          dict(type="chip", at=1629.76, color="grn", icon="tick", text="A GOOD ANSWER!"),
      ],
      emph={"football": "grn", "jogging": "blu", "malam": "yel", "lemak": "yel", "pesakit.": "grn"})
