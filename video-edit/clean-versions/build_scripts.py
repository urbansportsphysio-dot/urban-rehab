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
COMMON = [(r"\bacl\b", "ACL"), (r"\bi\b", "I"), (r"\s+([,.?!])", r"\1"), (r"\s{2,}", " ")]


def main(clean, out_dir):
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
        lines = []
        for w in words:
            mid = (w["s"] + w["e"]) / 2
            b = next((b for b in bounds if b[0] <= mid < b[1]), bounds[-1])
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
        dur = f0 / 30
        json.dump({"title": title, "subtitle": sub, "video": fname, "duration": dur,
                   "speakers": {k: SPEAKERS[k] for k in sorted({l["spk"] for l in lines}, key="YP".index)}, "lines": lines},
                  open(os.path.join(out_dir, f"{key}_script.json"), "w"), indent=1, ensure_ascii=False)
        print(f"== {key} ({dur:.1f}s)")
        for ln in lines:
            print(f"  {ln['t']:5.1f} {ln['spk']}: {ln['text']}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
