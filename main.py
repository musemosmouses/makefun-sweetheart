import json, os, re
M = {"happy": "yay", "sad": "sorry", "tired": "rest", "anxious": "breathe", "angry": "vent", "excited": "woohoo", "lonely": "company", "bored": "game"}
W = re.compile(r"[^\W_]+").findall
N = lambda s: [w for w in W(s) if w != "I" and w[0].isupper()]

i = os.getenv("MAKEFUN_INPUT_DIR") or "/input"
o = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
f = os.listdir(i)[0]
c = json.load(open(i + "/" + f, encoding="utf-8"))
m = {w.lower() for w in W(c["message"]) if len(w) > 2}
r = []
for h in c["history"]:
    if h.startswith("user: ") and any(len(w) > 2 and w.lower() in m for w in W(h[6:])):
        r = list(dict.fromkeys(r + N(h[6:])))
s = f"{c['name']}, {M[c['mood']]}! Yes, tell me more."
if r:
    s += f" I remember {', '.join(r)}."
k = list(dict.fromkeys(N(c["message"])))
open(o + "/" + f[:-3] + ".out", "w", encoding="utf-8").write(
    json.dumps({"reply": s, "remember": k}) + "\n")