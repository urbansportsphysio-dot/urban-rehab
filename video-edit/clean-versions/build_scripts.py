"""Build script JSON (for script_pdf.py) from the clean videos' Whisper transcripts + the edit's speaker per segment.
usage: python build_scripts.py <clean_dir> <out_dir>
  clean_dir holds <key>.json (clean_cut spec), <key>.mp4 and tr_*.json (Whisper word timings of the clean videos).
"""
import glob, json, os, re, sys

SPEAKERS = {"Y": ["Yamuna", "Principal Physiotherapist"], "P": ["Puganesheswary", "Senior Physiotherapist"]}
VIDEOS = {
    "ep1": ("The Healing Mic: ACL Ep.1", "Rehab is more than doing the same 10 exercises at home", "HealingMic_ACL_Ep1_Clean.mp4"),
    "ep2": ("The Healing Mic: ACL Ep.2", "ACL recovery takes time", "HealingMic_ACL_Ep2_Clean.mp4"),
    "ep3": ("The Healing Mic: ACL Ep.3", "Can I play sports again after an ACL injury?", "HealingMic_ACL_Ep3_Clean.mp4"),
    "shortA": ("The Healing Mic: No pain = healed?", "Short clip from the full ACL episode", "HealingMic_NoPainNotHealed_Clean.mp4"),
    "shortB": ("The Healing Mic: Jogging is not strengthening", "Short clip from the full ACL episode", "HealingMic_JoggingNotStrengthening_Clean.mp4"),
}
# speaker per group for the shorts (from the edit notes); ep1-3 carry spk per segment in their EDL
GROUP_SPK = {"shortA": {"G1": "Y", "G2": "Y", "G3": "P", "G4": "P", "G5": "Y", "G6": "Y", "G7": "Y", "G8": "Y", "G9": "Y", "G10": "Y"},
             "shortB": {"G1": "P", "G2": "P", "G3": "P", "G4": "P", "G5": "P", "G6": "Y", "G7": "Y", "G8": "P"}}
# text corrections (regex, replacement) per video, applied to each finished line
FIXES = {
    "ep1": [(r"resisted bend", "resistance band"), (r"booster ball", "BOSU ball")],
    "ep2": [], "ep3": [], "shortA": [], "shortB": [],
}
# hand-punctuated text for long turns (same spoken words as the video; Whisper ran some sentences together)
TEXT = {
    ("ep1", 3): "Because when it comes to exercise, they think it's just exercise. They'll teach about 10 exercises. The 10 exercises, I keep doing it. "
                "But when you come to a rehab centre or you go and see a physio, they will keep teaching you new, new exercises and challenging exercises. "
                "Let's say yesterday I did a movement without any resistance band. Then you go back again, they'll teach you with resistance band. "
                "Probably the first resistance band is a green colour. They will upgrade a bit, then you'll go to the blue colour. They upgrade a bit, "
                "they go for black colour. Then probably they'll put you on the BOSU ball. You don't do that at home. "
                "There is always an upgrading of the exercises, there's always modifying of exercises. So there's a reason why you have to go and find "
                "a proper professional rehab physio, not doing at home watching YouTube.",
    ("ep3", 3): "Not only for ACL, but many conditions, they usually ask, \"Can I go back?\" I say, \"Yeah, just give yourself time, then you definitely "
                "return back to sports.\" Then they say, \"No, then this will happen again.\" I say, \"That's why you came here for recovery. Do your recovery "
                "right, you will definitely go back to sports.\" Because you look at football players like Liverpool or Arsenal. Don't tell me they don't "
                "get injured. They are aggressive, they will definitely get injured. They'll go into rest for a few months. When they can go back, "
                "obviously you guys can go back as well.",
    ("ep3", 2): "I have this ACL injury. How long will it take for my recovery? The patients say, \"I'm very scared. I don't want to play any sports again.\"",
    ("shortA", 2): "No. When you have a cut, the wound to recover itself takes time. This is like a big thing happening inside. Can you expect what, "
                   "in few weeks to recover? No. There's a time for it to recover, especially someone who went for a surgery. Then you have to give "
                   "yourself time. There's a reason why the doctor says don't put the weight, because when you put the weight, the joints get into "
                   "the weight and then the recovery slows down. I understand that you want to get recover well, but you can't rush. Even though "
                   "we can able to walk, but doesn't mean it's already healed completely.",
    ("shortB", 0): "Jogging is not strengthening exercises. Jogging is more to the cardio. \"I go for jogging, I still play sports, but why am I have "
                   "this injury? Why my recovery are very slow?\" He's 25 years old, he love to play football. And then there's another one person "
                   "who are 25 years old, so he play football and also he go to the gym and workouts and everything. So their recovery be different, "
                   "because this patient is going to gym and doing weight training, so he's building more strength. \"I don't play only sports, "
                   "I also do exercise. I go for runs, I go for jogs, jogging three times or four times in a week.\"",
    ("shortB", 1): "But jogging is just cardio. One muscle, we are strengthening it, we are activating it, from the right and left equally. "
                   "So it's totally different.",
    ("shortB", 2): "So we have to understand the type of exercises, what does it really do.",
}
# forced-aligned source words (exact timing) used to decide who said each Whisper word
ALIGNED = {"ep1": "p2/work/aligned.json", "ep2": "p3/work/aligned.json", "ep3": "p4/work/aligned.json",
           "shortA": "p5/work/aligned.json", "shortB": "p5/work/aligned.json"}
COMMON = [(r"\bacl\b", "ACL"), (r"\bi\b", "I"), (r"\s+([,.?!])", r"\1"), (r"\s{2,}", " ")]


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower())


def main(clean, out_dir):
    scratch = os.path.dirname(os.path.abspath(clean))
    os.makedirs(out_dir, exist_ok=True)
    tr = {}
    for f in glob.glob(os.path.join(clean, "tr_*.json")):
        tr.update(json.load(open(f)))
    for key, (title, sub, fname) in VIDEOS.items():
        spec = json.load(open(os.path.join(clean, f"{key}.json")))
        bounds, f0 = [], 0
        for s in spec["segments"]:
            spk = s.get("spk") or GROUP_SPK[key][s["id"]]
            bounds.append((f0 / 30, (f0 + s["n"]) / 30, spk, s["id"])); f0 += s["n"]
        words = [w for seg in tr[f"{key}.mp4"] for w in seg["words"]]
        al = json.load(open(os.path.join(scratch, ALIGNED[key])))
        al = al["words"] if isinstance(al, dict) else al
        ref, f0b = [], 0  # aligned words placed on the clean video's timeline
        for s, b in zip(spec["segments"], bounds):
            for a in al:
                if s["in"] <= (a["s"] + a["e"]) / 2 < s["in"] + s["n"] / 30:
                    ref.append((b[0] + a["s"] - s["in"], norm(a["w"]), b))
        lines = []
        for w in words:
            mid = (w["s"] + w["e"]) / 2
            c = [r_ for r_ in ref if r_[1] == norm(w["w"]) and abs(r_[0] - w["s"]) < 0.7]
            b = min(c, key=lambda r_: abs(r_[0] - w["s"]))[2] if c else next((b for b in bounds if b[0] <= mid < b[1]), bounds[-1])
            spk = b[2]
            # shortA G4: "Does that mean that they are fully recovered?" (Puga) "No!" (Yamuna)
            if key == "shortA" and b[3] == "G4" and re.fullmatch(r"\s*no[.!]?\s*", w["w"].lower()):
                spk = "Y"
            if lines and lines[-1]["spk"] == spk:
                lines[-1]["text"] += w["w"]
            else:
                lines.append({"t": w["s"], "spk": spk, "text": w["w"]})
        for ln in lines:
            t = ln["text"].strip()
            for a, b in FIXES[key] + COMMON:
                t = re.sub(a, b, t, flags=re.I if a.startswith(r"\b") else 0)
            t = t[0].upper() + t[1:]
            if t[-1] not in ".?!":
                t += "."
            ln["text"] = t
        for i, ln in enumerate(lines):
            ln["text"] = TEXT.get((key, i), ln["text"])
        dur = f0 / 30
        json.dump({"title": title, "subtitle": sub, "video": fname, "duration": dur,
                   "speakers": {k: SPEAKERS[k] for k in sorted({l["spk"] for l in lines}, key="YP".index)}, "lines": lines},
                  open(os.path.join(out_dir, f"{key}_script.json"), "w"), indent=1, ensure_ascii=False)
        print(f"== {key} ({dur:.1f}s)")
        for ln in lines:
            print(f"  {ln['t']:5.1f} {ln['spk']}: {ln['text']}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
