"""Pick, per utterance chunk, the decode (ms or en) that is verbatim rather than a Whisper translation.
Whisper with language="ms" turns the guest's English into formal BM ("Kemudian ayah saya sangat gembira"), and with
language="en" turns the host's BM into English. A decoder only keeps words of the other language when they were
really spoken, so:
  - ms decode keeps English words and en decode keeps BM words -> code-switched speech, higher avg_logprob wins
  - only the ms decode keeps English words -> ms (the en decode translated the BM parts), and vice versa
  - neither (one language only): the ms decode is verbatim BM if it has colloquial words (nak, tak, ni, kan...);
    formal translationese words (anda, kemudian, setelah...) with no colloquial words mean English speech -> en;
    otherwise the higher avg_logprob wins
usage: python choose_tx.py txe_X.json tx_X.json [--show]   (output = tx_ml.py format: [{s, e, t, lang, words}])
"""
import json, re, sys

EN = set("i i'm you we they he she it is was are were be been the a an and of to in for with on at my your our their his her "
         "this that these those what why how when where who which so but because then like actually okay just not no yes very "
         "have has had got get go went come came do did does can could will would should know think really also only one "
         "first after before time work job father mother day there here about from all if or me him them us".split())
BM = set("saya kami kita dia awak nak tak tidak ni tu kan lah dengan dekat ada yang dan untuk pasal macam jadi boleh dah sudah sebab "
         "apa tapi orang pun kat masa lepas ke dari daripada kerja buat bagi cakap tahu semua banyak sangat juga hari ini itu "
         "mana kalau bila memang betul ya punya lagi baru soalan berkaitan serba sedikit tanya membuat datang sini pergi bercakap "
         "kenapa macam mana sikit dulu sekarang".split())
COLLOQ = set("nak tak ni tu kan lah dekat dah pun macam pasal kat lepas punya memang camne cakap".split())
FORMAL = set("anda kemudian setelah bagaimana mempunyai bahawa tersebut sehingga mereka sedang telah ingin ibu ayah pekerjaan "
             "sebenarnya selepas apabila kerana mengapa tetapi adalah berkata baiklah lakukan lakukannya menjadi seperti".split())


def toks(t):
    return re.findall(r"[a-z']+", t.lower())


def choose(ch):
    ms, en = ch["alts"].get("ms", []), ch["alts"].get("en", [])
    if not ms or not en:
        return ("ms", ms) if ms else ("en", en)
    tm, te = toks(" ".join(s["t"] for s in ms)), toks(" ".join(s["t"] for s in en))
    lp = lambda ss: sum(s["lp"] * max(0.1, s["e"] - s["s"]) for s in ss) / sum(max(0.1, s["e"] - s["s"]) for s in ss)
    en_in_ms = sum(t in EN and t not in BM for t in tm); bm_in_en = sum(t in BM and t not in EN for t in te)
    ev_en = en_in_ms >= 2 and en_in_ms >= 0.12 * len(tm)
    ev_bm = bm_in_en >= 2 and bm_in_en >= 0.12 * len(te)
    col, frm = sum(t in COLLOQ for t in tm), sum(t in FORMAL for t in tm)
    if frm >= 3 and frm >= 2 * col and not ev_bm:
        return ("en", en, "translationese")  # long formal-BM translation with an English tail ("... Do not do that")
    if ev_en and ev_bm:
        return ("ms", ms, "mix") if lp(ms) >= lp(en) else ("en", en, "mix")
    if ev_en:
        return ("ms", ms, "ms keeps EN")
    if ev_bm:
        return ("en", en, "en keeps BM")
    if col >= 1 and col >= frm:
        return ("ms", ms, "colloquial BM")
    if frm >= 1:
        return ("en", en, "translationese")
    return ("ms", ms, "lp") if lp(ms) >= lp(en) else ("en", en, "lp")


def suspicious(ch):
    """A chunk where the chosen decode may still be a translation (mixed speakers / languages inside one chunk)."""
    r = choose(ch); tm = toks(" ".join(s["t"] for s in ch["alts"].get("ms", [])))
    tc = toks(" ".join(s["t"] for s in r[1]))
    if r[0] == "ms":
        return sum(t in FORMAL for t in tc) >= 2
    return sum(t in COLLOQ for t in tm) >= 2


def main(inp, out):
    res = []
    for ch in json.load(open(inp)):
        r = choose(ch); L, segs = r[0], r[1]
        for s in segs:
            res.append(dict(s=s["s"], e=s["e"], t=s["t"], lang=L, why=r[2] if len(r) > 2 else "", words=s["words"]))
        if "--show" in sys.argv:
            print(f"[{ch['a']:7.1f}] {L} ({r[2] if len(r) > 2 else ''}) {' '.join(s['t'] for s in segs)}")
    json.dump(res, open(out, "w"), indent=0, ensure_ascii=False)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
