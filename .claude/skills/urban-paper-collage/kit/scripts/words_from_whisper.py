"""Turn an openai-whisper JSON (run with --word_timestamps True) into words.json for captions.

usage: python3 words_from_whisper.py talk16.json words.json
Then open words.json, fix spelling (Malay/English mix), and set "emph": true on key words.
"""
import json, sys
d = json.load(open(sys.argv[1]))
out = []
for s in d["segments"]:
    for w in s["words"]:
        t = w["word"].strip()
        if t:
            out.append({"text": t, "start": round(w["start"], 2), "end": round(w["end"], 2), "emph": False})
if out:
    out[0]["start"] = max(out[0]["start"], 0.1)  # a caption at exactly 0 looks pre-existing
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
print(len(out), "words ->", sys.argv[2])
