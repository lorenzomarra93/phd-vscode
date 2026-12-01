import re, sys
from pathlib import Path
import verovio, cairosvg
SRC = Path("/Users/lorenzomarra/Desktop/PHD - VScode/ADM RESEARCH/08_paper_i3da_2026/test 2 accordi/test2_44_12_accordi.musicxml")
OUT = Path("/Users/lorenzomarra/Desktop/PHD - VScode/i3da Conference/figure")
x = SRC.read_text()
# Verovio 6.4 draws the metronome mark badly: drop it
x = re.sub(r'<direction placement="above"><direction-type><metronome>.*?</direction>', "", x)
names = {"Violin 1": "Vl. I", "Violin 2": "Vl. II", "Viola": "Vla.", "Violoncello": "Vc."}
for k, v in names.items():
    x = x.replace(f"<part-name>{k}</part-name>", f"<part-name>{v}</part-name>")
x = re.sub(r"<part-abbreviation>[^<]*</part-abbreviation>", "", x)
# The file has <alter> but no <accidental>, and Verovio draws only the latter.
# Key: one flat (Bb). One note per bar per part, so no carry-over inside a bar.
KEY = {"B": -1}
NAME = {1: "sharp", -1: "flat", 0: "natural", 2: "double-sharp", -2: "flat-flat"}
def add_acc(m):
    note = m.group(0)
    step = re.search(r"<step>(\w)</step>", note).group(1)
    a = re.search(r"<alter>(-?\d+)</alter>", note)
    alter = int(a.group(1)) if a else 0
    if alter == KEY.get(step, 0):
        return note
    return re.sub(r"(</type>)", r"\1<accidental>%s</accidental>" % NAME[alter], note, count=1)
x = re.sub(r"<note>.*?</note>", add_acc, x, flags=re.S)
print("accidentals added:", x.count("<accidental>"))
breaks = sys.argv[1] if len(sys.argv) > 1 else "none"
tk = verovio.toolkit()
opts = {"pageWidth": 6000 if breaks == "none" else 2800, "pageHeight": 4000, "adjustPageHeight": True,
        "adjustPageWidth": breaks == "none",
        "scale": 60, "breaks": breaks, "header": "none", "footer": "none",
        "pageMarginLeft": 40, "pageMarginRight": 40, "pageMarginTop": 40, "pageMarginBottom": 40,
        "spacingStaff": 6, "mnumInterval": 0, "spacingSystem": 14, "spacingLinear": 0.45}
tk.setOptions(opts)
tk.loadData(x)
print("pages", tk.getPageCount())
svg = tk.renderToSVG(1)
tag = "one_line" if breaks == "none" else "two_lines"
(OUT / f"test2_score_{tag}.svg").write_text(svg)
cairosvg.svg2png(bytestring=svg.encode(), write_to=str(OUT / f"test2_score_{tag}.png"),
                 output_width=3600, background_color="white")

# Bar numbers drawn above the whole score, centred in each bar (Verovio's collide with Vl. I)
import numpy as np
from PIL import Image, ImageDraw, ImageFont
png = OUT / f"test2_score_{tag}.png"
img = Image.open(png).convert("RGB")
g = np.array(img.convert("L")) < 128
W = g.shape[1]
rows = np.where(g.sum(1) > W * 0.5)[0]
lines = np.split(rows, np.where(np.diff(rows) > 2)[0] + 1)
ly = [int(l.mean()) for l in lines]
assert len(ly) == 20, len(ly)
a, b = ly[0], ly[4]
col = g[a:b + 1].sum(0) / (b - a + 1)
bl = np.where(col > 0.97)[0]
segs = np.split(bl, np.where(np.diff(bl) > 3)[0] + 1)
bounds = [int(sg.mean()) for sg in segs]
print("barlines", len(bounds))
assert len(bounds) == 13, bounds
PAD = 90
out = Image.new("RGB", (img.width, img.height + PAD), "white")
out.paste(img, (0, PAD))
d = ImageDraw.Draw(out)
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 46)
for i in range(12):
    l, r = bounds[i], bounds[i + 1]
    if i == 0:  # first bar: skip clef, key and time signature
        l = l + int(0.45 * (r - l))
    cx = (l + r) / 2
    d.text((cx, 40), str(i + 1), fill="black", font=font, anchor="mm")
out.save(png)
print("saved", png, out.size)
