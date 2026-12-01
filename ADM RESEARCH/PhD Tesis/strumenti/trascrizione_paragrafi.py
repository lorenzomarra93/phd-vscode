import json, re, sys
src, out = sys.argv[1], sys.argv[2]
segs = json.load(open(src))["segments"]
fix = [
    (r"\bthe camp\b", "IRCAM"), (r"\bPhilip Isling\b", "Philippe Esling"), (r"\bPhilip\b", "Philippe"),
    (r"\bNN object\b", "nn~ object"), (r"\brave\b", "RAVE"), (r"\brain( model)?\b", r"RAVE\1"), (r"\bRAIN\b", "RAVE"),
    (r"\bMaxFult\b", "Max"), (r"\bUlliu\b", "Udio"), (r"\bUbiou\b", "Udio"), (r"\bSable\b", "Stable Audio"),
    (r"\bmusical (VAs|VEEs)\b", "musical VAEs"), (r"\bthe V\b", "the VAE"), (r"\ba VE\b", "a VAE"), (r"\bour VE\b", "our VAE"),
    (r"\bSchnaffard, Chillon\b", "Schaeffer, Chion"), (r"\belectrochristic\b", "electroacoustic"),
    (r"\bextra acoustic\b", "electroacoustic"), (r"\bacusematic\b", "acousmatic"), (r"\bplunder phonics\b", "plunderphonics"),
    (r"\bFlucoma\b|\bFukuoma\b", "FluCoMa"), (r"\bNFCCs\b", "MFCCs"), (r"\bco-literate\b", "code-literate"),
    (r"\b[Bb]oucle\b", "Buchla"), (r"\bbuchla\b", "Buchla"), (r"\bLopaz gate\b", "lowpass gate"),
    (r"\bmonothonics\b|\bnote of phonics\b", "multiphonics"), (r"\bApache brick\b", "Apache break"),
    (r"\bthe passion\b", "the Apache"), (r"\bhigh acts\b", "hi-hats"), (r"\band POPs?\b|\bpokes\b", "epochs"),
    (r"\b[Ww]onder(er)?\b", "Wanderer"), (r"\bBSC\b|\bVST plugin\b", "VST plugin"), (r"\bCorporal\b", "corpus"),
    (r"\bthunder space\b", "timbre space"), (r"\bStaple Audio\b", "Stable Audio"), (r"\bChagPT\b", "ChatGPT"),
    (r"\bterm diversity\b", "timbre diversity"), (r"\bReco Reco\b", "reco-reco"), (r"\btwo-segregated\b", "too segregated"),
]
# terzo argomento facoltativo: TSV regex<TAB>sostituzione, al posto della lista sopra (che è quella di Thibault)
if len(sys.argv) > 3:
    fix = [tuple(l.rstrip("\n").split("\t")) for l in open(sys.argv[3]) if l.strip() and not l.startswith("#")]
def clean(t):
    for a, b in fix: t = re.sub(a, b, t)
    return t.strip()
def ts(s): return f"{int(s//60)}:{int(s%60):02d}"
paras, cur, start, prev_end = [], [], None, 0.0
for s in segs:
    gap = s["start"] - prev_end
    if cur and gap > 5:
        paras.append((start, " ".join(cur))); cur = []
        paras.append((prev_end, f"*[{ts(prev_end)}–{ts(s['start'])}: pausa o esempio sonoro, {int(gap)} s senza parlato]*"))
    if not cur: start = s["start"]
    cur.append(clean(s["text"]))
    if len(" ".join(cur)) > 700 and s["text"].rstrip().endswith((".", "?", "!")):
        paras.append((start, " ".join(cur))); cur = []
    prev_end = s["end"]
if cur: paras.append((start, " ".join(cur)))
with open(out, "w") as f:
    for st, p in paras:
        f.write(p + "\n\n" if p.startswith("*[") else f"**[{ts(st)}]** {p}\n\n")
