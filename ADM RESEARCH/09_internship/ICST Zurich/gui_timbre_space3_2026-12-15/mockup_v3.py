"""Timbre and Space 3 panel, third round (15 December 2026): black and light grey, from A1.
Derived from mockup_v2.py (map colours and bar colours made separate). Render: sh render_v3.sh
Second round notes:
Real cube in the Single sound view (orthographic, yaw/pitch), background in two tones only (white and grey),
minimal and academic. Three versions: A1 paper, A2 Swiss, A3 grey plate. Render: sh render_v2.sh"""
import math
W, H = 1180, 890
DESC = [("Attack", "attack", "#E07B2E"), ("Brightness", "bright.", "#D9A800"), ("Noisiness", "noise", "#8A6FE0"),
        ("Density", "dens.", "#1FA58A"), ("Dynamics", "dyn.", "#D64545"), ("Pitch (f0)", "f0", "#2E9BD6"),
        ("Envelope", "env.", "#B45CC8")]
TRACK = ["#0000FF", "#006400", "#8B0000", "#FF00FF", "#00B0B0", "#00008B", "#707070", "#FF8C00"]
SOURCES = [
    ("Serge LPG A", -60, 0, -22, (-50, 5), 0.50, [0.82, 0.55, 0.22, 0.48, 0.61, 0.40, 0.70], 0.71, 0.92, 0.64),
    ("Serge LPG B", 60, 0, 18, (52, 4), 0.50, [0.79, 0.62, 0.25, 0.51, 0.58, 0.47, 0.68], 0.71, 0.92, 0.64),
    ("Noise band", 150, 20, 160, (145, 25), 0.35, [0.30, 0.88, 0.91, 0.66, 0.44, None, 0.35], 0.18, 0.41, 0.05),
    ("Clarinet", -150, 10, -140, (-145, 12), 0.65, [0.25, 0.36, 0.12, 0.20, 0.52, 0.33, 0.22], 0.26, 0.38, 0.08),
    ("Bowed metal", 100, 35, 112, (104, 40), 0.40, [0.15, 0.74, 0.40, 0.31, 0.30, 0.58, 0.12], 0.33, 0.20, 0.11),
    ("Flute", -100, 25, -95, (-98, 28), 0.55, [0.35, 0.45, 0.30, 0.22, 0.38, 0.71, 0.28], 0.29, 0.35, 0.09),
]
SEL = 1
# two background tones only: bg + panel. Everything else is ink (lines, text) or data colour.
THEMES_V2 = {
 "A1": dict(name="A1 · Paper", bg="#EDEDED", panel="#FFFFFF", line="#B8B8B8", ink="#1A1A1A", ink2="#4D4D4D",
            ink3="#8C8C8C", accent="#1F4E79", boxes=True, rad=0, head="serif", hfont="Georgia", font="Helvetica Neue",
            toggle="check", knob="circle", table_head="rule", map_bg="panel"),
 "A2": dict(name="A2 · Swiss", bg="#FFFFFF", panel="#F3F3F3", line="#D0D0D0", ink="#111111", ink2="#555555",
            ink3="#999999", accent="#2453C7", boxes=False, rad=2, head="caps", hfont="Helvetica Neue", font="Helvetica Neue",
            toggle="pill", knob="circle", table_head="fill", map_bg="panel"),
 "A3": dict(name="A3 · Grey plate", bg="#E3E5E8", panel="#FFFFFF", line="#A9AEB4", ink="#15212D", ink2="#46525E",
            ink3="#86909A", accent="#0B3C6F", boxes=False, rad=0, head="bold", hfont="Helvetica Neue", font="Helvetica Neue",
            toggle="switch", knob="bar", table_head="bg", map_bg="panel"),
}

base = dict(boxes=True, rad=0, head="serif", hfont="Georgia", font="Helvetica Neue", toggle="check", knob="circle",
            table_head="rule", map_bg="panel")
THEMES = {
 "N1": dict(base, name="N1 · Black frame, grey plates", bg="#000000", panel="#D4D4D4", line="#8C8C8C", ink="#000000",
            ink2="#2A2A2A", ink3="#5C5C5C", accent="#000000", write_bg="#D4D4D4", write_tx="#000000",
            bgink2="#D4D4D4", bgink3="#9A9A9A", knobfill="#D4D4D4"),
 "N2": dict(base, name="N2 · Black, light grey lines", bg="#000000", panel="#000000", line="#4A4A4A", ink="#E2E2E2",
            ink2="#BDBDBD", ink3="#858585", accent="#E2E2E2", write_bg="#E2E2E2", write_tx="#000000",
            bgink2="#BDBDBD", bgink3="#858585", knobfill="#000000"),
 "N3": dict(base, name="N3 · Light grey, black views", bg="#D6D6D6", panel="#D6D6D6", line="#8C8C8C", ink="#000000",
            ink2="#2A2A2A", ink3="#5C5C5C", accent="#000000", write_bg="#000000", write_tx="#D6D6D6",
            bgink2="#2A2A2A", bgink3="#5C5C5C", knobfill="#D6D6D6",
            map="#000000", mline="#4D4D4D", mink="#E2E2E2", mink2="#BDBDBD", mink3="#8A8A8A", macc="#E2E2E2"),
}

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
class S:
    def __init__(s, t): s.t, s.o = t, []
    def rect(s, x, y, w, h, fill, stroke=None, rx=0, sw=1, op=1):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        s.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" fill-opacity="{op}"{st}/>')
    def text(s, x, y, txt, size=13, fill=None, anchor="start", weight=400, italic=False, font=None, ls=0):
        fill = fill or s.t["ink"]; extra = (' font-style="italic"' if italic else "") + (f' font-family="{font}"' if font else "") + (f' letter-spacing="{ls}"' if ls else "")
        s.o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"{extra}>{esc(txt)}</text>')
    def line(s, x1, y1, x2, y2, stroke, sw=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
    def circle(s, x, y, r, fill="none", stroke=None, sw=1):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"{st}/>')
    def ellipse(s, x, y, rx, ry, stroke, sw=1):
        s.o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{stroke}" stroke-width="{sw}"/>')
    def poly(s, pts, stroke, sw=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.o.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{stroke}" stroke-width="{sw}"{d}/>')

def build(key):
    t = THEMES[key]; g = S(t); R = t["rad"]
    M = dict(line=t.get("mline", t["line"]), ink=t.get("mink", t["ink"]), ink2=t.get("mink2", t["ink2"]),
             ink3=t.get("mink3", t["ink3"]), acc=t.get("macc", t["accent"]))
    g.rect(0, 0, W, H, t["bg"])
    def btn(x, y, w, h, label, primary=False, size=12.5):
        if primary:
            g.rect(x, y, w, h, t["write_bg"], None, R); g.text(x + w / 2, y + h / 2 + 4.5, label, size, t["write_tx"], "middle", 700)
        else:
            g.rect(x, y, w, h, t["panel"] if t["bg"] != t["panel"] else t["bg"], t["line"], R)
            g.text(x + w / 2, y + h / 2 + 4.5, label, size, t["ink2"], "middle", 500)
    # top bar: same tone as background, hairline below
    btn(12, 9, 130, 26, "Preview", size=13.5)
    g.text(156, 27, "Listener off · or run the script from Actions (= WRITE)", 12, t["bgink3"])
    btn(1038, 9, 130, 26, "WRITE", True, 13.5)
    g.line(0, 44, W, 44, t["line"])

    def title(x, y, w, h, ttl, sub):
        if t["boxes"]: g.rect(x, y, w, h, t["panel"], t["line"], R)
        elif key == "A3": g.rect(x, y, w, h, t["bg"])
        if t["head"] == "serif":
            g.text(x + 12, y + 21, ttl, 16, t["ink"], weight=400, font=t["hfont"])
            g.text(x + 20 + len(ttl) * 9.0, y + 21, sub, 11.5, t["ink3"], italic=True, font=t["hfont"])
            g.line(x + 12, y + 29, x + w - 12, y + 29, t["line"], 0.8)
        elif t["head"] == "caps":
            g.line(x, y, x + w, y, t["ink"], 1.2)
            g.text(x, y + 18, ttl.upper(), 11, t["ink"], weight=700, ls=1.4)
            g.text(x + len(ttl) * 9.2 + 8, y + 18, sub, 11, t["ink3"])
        else:
            g.text(x + 2, y + 18, ttl, 14, t["ink"], weight=700)
            g.text(x + 8 + len(ttl) * 8.2, y + 18, sub, 11.5, t["ink3"])
            g.line(x + 2, y + 26, x + w, y + 26, t["ink"], 1)

    def toggle(x, y, on, word=True):
        if t["toggle"] == "check":
            x -= 22 if word else 0
            g.rect(x, y + 2, 14, 14, t["panel"], t["ink2"], 0, 1)
            if on: g.poly([(x + 3, y + 9), (x + 6, y + 13), (x + 12, y + 4)], t["accent"], 2)
            if word: g.text(x + 20, y + 14, "active" if on else "off", 12, t["ink2"])
        elif t["toggle"] == "pill":
            g.rect(x, y, 42, 18, t["accent"] if on else t["panel"], None if on else t["line"], 9)
            g.text(x + 21, y + 13, "ON" if on else "OFF", 10.5, "#FFFFFF" if on else t["ink3"], "middle", 700, ls=0.6)
        else:
            g.rect(x + 8, y + 2, 32, 15, t["accent"] if on else t["line"], None, 7.5)
            g.circle(x + (32.5 if on else 15.5), y + 9.5, 5.5, "#FFFFFF")

    def slider(x, y, w, label, v, vtxt, bip=False, lw=100, dim=False):
        tc = t["ink3"] if dim else t["ink"]
        g.text(x, y + 13, label, 12.5, tc)
        x0, x1 = x + lw, x + w - 70
        g.line(x0, y + 9, x1, y + 9, t["line"], 2)
        if bip:
            c = (x0 + x1) / 2; k = c + v * (x1 - x0) / 2
            g.line(c, y + 3, c, y + 15, t["ink3"], 1)
            g.line(min(c, k), y + 9, max(c, k), y + 9, t["accent"], 2.5)
        else:
            k = x0 + v * (x1 - x0); g.line(x0, y + 9, k, y + 9, t["ink3"] if dim else t["accent"], 2.5)
        if t["knob"] == "bar":
            g.rect(k - 3, y + 1, 6, 16, t["panel"], t["ink"] if not dim else t["ink3"], 0, 1.2)
        else:
            g.circle(k, y + 9, 6, t["knobfill"], t["accent"] if not dim else t["ink3"], 1.5)
        fb = t["panel"] if t["boxes"] or key == "A3" else t["bg"]
        if key == "A2": fb = t["panel"]
        g.rect(x1 + 10, y - 2, 60, 21, fb, t["line"] if key != "A2" else None, R)
        g.text(x1 + 64, y + 13, vtxt, 12.5, tc, "end", 500)
        if bip:
            g.text(x0, y + 28, "contradiction", 10.5, t["ink3"], italic=True); g.text(x1, y + 28, "agreement", 10.5, t["ink3"], "end", italic=True)

    def meter(x, y, w, label, v, col):
        g.text(x, y + 10, label, 11.5, t["ink2"])
        bx, bw = x + 140, w - 186
        g.line(bx, y + 6, bx + bw, y + 6, t["line"], 5)
        g.line(bx, y + 6, bx + bw * v, y + 6, col, 5)
        g.text(x + w - 4, y + 11, f"{v:.2f}", 12, t["ink"], "end", 600)

    def field_bg(x, y, w, h):  # maps
        g.rect(x, y, w, h, t.get("map", t["panel"]), t["line"], R)

    # ---------------- Single sound ----------------
    LX, LW = 12, 360
    title(LX, 54, LW, 446, "Single sound", "around its own place")
    toggle(LX + LW - 64, 59, True)
    mx, my, mw, mh = LX + 10, 90, LW - 20, 246
    if key == "A2": mx, mw = LX, LW
    field_bg(mx, my, mw, mh)
    yaw, pitch, Sc = math.radians(-32), math.radians(24), 74
    cx, cy = mx + mw / 2, my + 116
    def P(u, v, w):  # u: left->right, v: back->front, w: down->up
        X = u * math.cos(yaw) - v * math.sin(yaw)
        Dp = u * math.sin(yaw) + v * math.cos(yaw)     # toward viewer
        Y = w * math.cos(pitch) + Dp * math.sin(pitch) * -1
        return cx + X * Sc, cy - Y * Sc
    corners = [(a, b, c) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
    # floor grid
    for i in range(-2, 3):
        f = i / 2
        g.line(*P(-1, f, -1), *P(1, f, -1), M["line"], 0.6); g.line(*P(f, -1, -1), *P(f, 1, -1), M["line"], 0.6)
    for a in corners:
        for b in corners:
            if a < b and sum(p != q for p, q in zip(a, b)) == 1:
                hidden = (a[1] == -1 and b[1] == -1 and (a[0] == -1 or b[0] == -1)) and False
                g.line(*P(*a), *P(*b), M["ink3"], 0.9)
    axes = [((-1, 0, 0), (1, 0, 0), 4, "soft", "loud"), ((0, -1, 0), (0, 1, 0), 1, "dark", "bright"),
            ((0, 0, -1), (0, 0, 1), 3, "dense", "sparse")]
    for lo, hi, d, l, h in axes:
        col = DESC[d][2]; p1, p2 = P(*lo), P(*hi)
        g.line(*p1, *p2, col, 1.8)
        for (p, s, out) in ((p1, l, lo), (p2, h, hi)):
            q = P(*(c * 1.22 for c in out))
            g.text(q[0], q[1] + 4, s, 11, col, "middle", 600)
    for k, s in enumerate(SOURCES):
        dv = s[6]
        u, v, w = [max(-.9, min(.9, z)) for z in ((dv[4] - .5) * 2.4, (dv[1] - .5) * 2.0, (.5 - dv[3]) * 2.2)]
        p, f = P(u, v, w), P(u, v, -1)
        g.line(*p, *f, M["ink3"], 0.8, "2,2"); g.circle(*f, 1.6, M["ink3"])
        if k == SEL: g.circle(*p, 9.5, "none", M["ink"], 1.2)
        g.circle(*p, 5.5, TRACK[k], "#FFFFFF", 1.2)
        g.text(p[0] + 8, p[1] - 6, str(k + 1), 10.5, M["ink2"], weight=600)
    for i, b in enumerate(["3D", "Front", "Top", "Side"]):
        bx = mx + 8 + i * 50
        g.text(bx + 20, my + mh - 11, b, 11.5, M["acc"] if i == 0 else M["ink3"], "middle", 700 if i == 0 else 400)
        if i == 0: g.line(bx + 6, my + mh - 6, bx + 34, my + mh - 6, M["acc"], 1.5)
    g.rect(mx + mw - 64, my + mh - 22, 12, 12, "none", M["ink2"], 0); g.rect(mx + mw - 61, my + mh - 19, 6, 6, M["ink2"])
    g.text(mx + mw - 46, my + mh - 11, "trail", 11.5, M["ink2"])
    # axis rows
    y0 = 346
    g.text(LX + 152, y0, "descriptor", 10.5, t["ink3"], "middle", italic=True); g.text(LX + 238, y0, "sign", 10.5, t["ink3"], "middle", italic=True)
    g.text(LX + 296, y0, "calibration", 10.5, t["ink3"], "middle", italic=True)
    for i, (lab, d, sg, cal) in enumerate([("Left / Right", 4, "+", .52), ("Back / Front", 1, "+", .70), ("Elevation", 3, "−", .00)]):
        y = y0 + 8 + i * 30; nm, _, col = DESC[d]
        g.text(LX + 12, y + 15, lab, 12.5)
        bx = LX + 98
        g.rect(bx, y, 108, 22, t["panel"] if key != "A2" else t["panel"], t["line"] if key != "A2" else None, R)
        g.rect(bx, y, 4, 22, col)
        g.text(bx + 12, y + 15, "‹", 13, t["ink3"]); g.text(bx + 100, y + 15, "›", 13, t["ink3"], "end")
        g.text(bx + 56, y + 15, nm, 12, t["ink"], "middle", 600)
        g.rect(LX + 226, y, 22, 22, t["panel"], t["line"] if key != "A2" else None, R); g.text(LX + 237, y + 16, sg, 13, t["ink"], "middle", 600)
        g.line(LX + 258, y + 11, LX + 318, y + 11, t["line"], 2)
        kx = LX + 258 + cal * 60
        if t["knob"] == "bar": g.rect(kx - 3, y + 3, 6, 16, t["panel"], t["ink"], 0, 1.2)
        else: g.circle(kx, y + 11, 5.5, t["knobfill"], t["accent"], 1.5)
        g.text(LX + 348, y + 15, f"{cal:.2f}", 12, t["ink"], "end", 500)
    slider(LX + 12, 452, LW - 24, "Release", .25, "150 ms", lw=80, dim=True)
    slider(LX + 12, 476, LW - 24, "Strength", 1.0, "100 %", lw=80)

    # ---------------- Group ----------------
    PX, PW = 384, 412
    title(PX, 54, PW, 446, "Group", "relations between sounds · one value per pair")
    def block(y, h, ttl, sub, col, rows, note, now):
        if key == "A2": g.rect(PX, y, PW, h, t["panel"])
        elif key == "A3": g.rect(PX + 2, y, PW - 2, h, t["panel"], t["line"])
        else: g.line(PX + 12, y + h, PX + PW - 12, y + h, t["line"], 0.8) if y < 200 else None
        xi = PX + (12 if key != "A2" else 12)
        g.rect(xi, y + 8, 3, 15, col)
        g.text(xi + 10, y + 20, ttl, 13.5, t["ink"], weight=700 if t["head"] != "serif" else 400, font=t["hfont"] if t["head"] == "serif" else None)
        g.text(xi + 14 + len(ttl) * (7.6 if t["head"] != "serif" else 7.4), y + 20, sub, 11, t["ink3"], italic=t["head"] == "serif")
        toggle(PX + PW - 60, y + 6, True)
        yy = y + 34
        for r in rows:
            bip = len(r) > 3 and r[3]
            slider(xi + 10, yy, PW - 34 - (xi - PX - 12), r[0], r[1], r[2], bip=bip, lw=92)
            yy += 36 if bip else 24
        g.text(xi + 10, yy + 8, note, 10.8, t["ink3"], italic=True); yy += 16
        meter(xi + 10, yy, PW - 34, now[0], now[1], col)
    block(88, 200, "Spectral overlap", "colour · shared spectrum", "#2E6FD8",
          [("Rule", 1.0, "+1.00", True), ("Strength", .5, "50 %"), ("Sensitivity", .6, "0.60"), ("Join", .1, "1.00 s"), ("Separate", .03, "0.30 s")],
          "below 0.35: each in its place · above 0.85: one point", ("now: mean overlap", .64))
    block(296, 200, "Temporal proximity", "rhythm · events close in time", "#1B9AAA",
          [("Rule", 1.0, "+1.00", True), ("Sensitivity", .5, "0.50"), ("Memory", .3, "1.50 s"), ("Join", .03, "0.30 s"), ("Separate", .03, "0.30 s")],
          "1 together · 0.4 independent · 0 alternating", ("now: mean proximity", .78))

    # ---------------- Space ----------------
    SX, SW = 808, 360
    title(SX, 54, SW, 446, "Space", "")
    for i, (sym, nm) in enumerate([("○", "start"), ("·", "single"), ("●", "output"), ("◎", "carrier")]):
        g.text(SX + 84 + i * 66, 74, f"{sym} {nm}", 11, t["ink2"])
    rx_, ry_, rw_, rh_ = SX + 10, 90, SW - 20, 360
    if key == "A2": rx_, rw_ = SX, SW
    field_bg(rx_, ry_, rw_, rh_)
    cx, cy, RX, RY, UP = rx_ + rw_ / 2, ry_ + 228, 150, 56, 150
    for f in (1, .75, .5, .25): g.ellipse(cx, cy, RX * f, RY * f, M["line"], 0.9)
    g.line(cx - RX, cy, cx + RX, cy, M["line"]); g.line(cx, cy - RY, cx, cy + RY, M["line"])
    g.poly([(cx + RX * math.cos(a), cy - UP * math.sin(a)) for a in [i * math.pi / 40 for i in range(41)]], M["line"], 0.9)
    g.line(cx, cy, cx, cy - UP, M["line"], 0.9)
    for (x_, y_, s_, a_) in [(cx, cy - RY - 8, "front", "middle"), (cx, cy + RY + 16, "back", "middle"),
                             (cx - RX - 6, cy + 4, "L", "end"), (cx + RX + 6, cy + 4, "R", "start"), (cx, cy - UP - 6, "up", "middle")]:
        g.text(x_, y_, s_, 11, M["ink3"], a_, italic=True)
    def sp(az, el, r=.85):
        a, e = math.radians(az), math.radians(el)
        return cx + RX * r * math.sin(a) * math.cos(e), cy - RY * r * math.cos(a) * math.cos(e) - UP * r * math.sin(e)
    outs = []
    for k, s in enumerate(SOURCES):
        p0, p1, ps = sp(s[1], s[2]), sp(s[3], s[2]), sp(*s[4])
        g.line(*p0, *p1, M["ink3"], 0.9); g.circle(*p0, 5.5, "none", TRACK[k], 1.5); g.circle(*ps, 2, M["ink3"]); outs.append(p1)
    g.line(*outs[0], *outs[1], M["acc"], 1.5, "4,3")
    for k, p1 in enumerate(outs):
        if k == SEL: g.circle(*p1, 10, "none", M["ink"], 1.2)
        g.circle(*p1, 6, TRACK[k], "#FFFFFF", 1.2)
        g.text(p1[0] + 8, p1[1] - 8, str(k + 1), 10.5, M["ink2"], weight=600)
    g.text(rx_ + 10, ry_ + 18, "joined 1–2 · overlap 0.71 · proximity 0.92", 11, M["ink2"], italic=True)
    for i, b in enumerate(["3D", "Front", "Top", "Side"]):
        bx = SX + 10 + i * 56
        g.text(bx + 24, 472, b, 12, t["accent"] if i == 0 else t["ink3"], "middle", 700 if i == 0 else 400)
        if i == 0: g.line(bx + 10, 478, bx + 38, 478, t["accent"], 1.5)
    g.text(SX + SW - 10, 472, "drag to rotate", 11, t["ink3"], "end", italic=True)

    # ---------------- Carrier ----------------
    if t["boxes"]: g.rect(12, 510, 1156, 58, t["panel"], t["line"], R)
    elif key == "A2": g.line(12, 510, 1168, 510, t["ink"], 1.2)
    else: g.rect(12, 510, 1156, 58, t["bg"]); g.line(12, 510, 1168, 510, t["ink"], 1)
    if t["head"] == "caps": g.text(12, 544, "CARRIER", 11, t["ink"], weight=700, ls=1.4)
    elif t["head"] == "serif": g.text(24, 544, "Carrier", 16, t["ink"], font=t["hfont"])
    else: g.text(14, 544, "Carrier", 14, t["ink"], weight=700)
    toggle(110, 530, False, word=False); g.text(170 if t["toggle"] != "check" else 132, 544, "follow the carrier", 12.5, t["ink2"])
    if t["toggle"] == "check":  # replace 'off' text overlap
        pass
    g.text(310, 544, "‹", 14, t["ink3"]); g.rect(322, 527, 100, 24, t["panel"], t["line"] if key != "A2" else None, R)
    g.rect(330, 534, 10, 10, TRACK[1]); g.text(380, 544, "track 2", 12.5, t["ink"], "middle", 600); g.text(430, 544, "›", 14, t["ink3"])
    slider(460, 530, 300, "Max delay", .37, "1.5 s", lw=78, dim=True)
    for i, ln in enumerate(["On: all move towards the carrier, which stays still; in agreement",
                            "whoever resembles it arrives at once, whoever differs later or never.",
                            "Off: each moves towards whoever resembles it (clusters)."]):
        g.text(800, 529 + i * 14, ln, 10.5, t["ink3"], italic=True)

    # ---------------- Sources ----------------
    title(12, 580, 1156, 262, "Sources", "position, strength, descriptors and relations of each sound")
    TX, TY, TW = 22 if t["boxes"] else 12, 614, 1136 if t["boxes"] else 1156
    hc = t["ink"]
    if t["table_head"] == "fill": g.rect(TX, TY, TW, 24, t["panel"])
    elif t["table_head"] == "bg": g.rect(TX, TY, TW, 24, t["panel"]); g.line(TX, TY + 24, TX + TW, TY + 24, t["ink"], 1)
    else: g.line(TX, TY, TX + TW, TY, t["ink"], 1.2); g.line(TX, TY + 24, TX + TW, TY + 24, t["ink"], 0.6)
    for nm, x, a in [("ch", 24, "end"), ("name", 66, "start"), ("x", 232, "end"), ("y", 280, "end"), ("z", 328, "end"), ("Δ", 372, "end"), ("strength", 432, "end")]:
        g.text(TX + x, TY + 16, nm, 11.5, t["ink2"], a, 600, italic=t["head"] == "serif")
    dx0 = TX + 452
    for i, (_, sh, col) in enumerate(DESC):
        x = dx0 + i * 64
        g.circle(x + 8, TY + 12, 3.5, col)
        g.text(x + 15, TY + 16, sh + (" X" if i == 4 else " Y" if i == 1 else " Z" if i == 3 else ""), 11, t["ink"] if i in (1, 3, 4) else t["ink2"], "start", 700 if i in (1, 3, 4) else 500)
    rx0 = dx0 + 7 * 64 + 8
    for i, (nm, col) in enumerate([("overlap", "#2E6FD8"), ("proximity", "#1B9AAA"), ("link", None)]):
        x = rx0 + i * 78
        if col: g.circle(x + 6, TY + 12, 3.5, col)
        g.text(x + 40, TY + 16, nm, 11.5, t["ink2"], "middle", 600)
    for k, s in enumerate(SOURCES):
        y = TY + 24 + k * 24
        if key == "A2" and k % 2 == 1: g.rect(TX, y, TW, 24, t["panel"])
        elif key != "A2": g.line(TX, y + 24, TX + TW, y + 24, t["line"], 0.5)
        if k == SEL: g.rect(TX, y + 2, 3, 20, t["accent"])
        fw = 700 if k == SEL else 400
        g.text(TX + 24, y + 16, str(k + 1), 12.5, t["ink"], "end", fw)
        g.rect(TX + 38, y + 6, 12, 12, TRACK[k], t["ink3"] if t["bg"] == "#000000" and t["panel"] == "#000000" else None, 0, 0.8)
        g.text(TX + 66, y + 16, s[0], 12.5, t["ink"], weight=fw)
        az, el = math.radians(s[3]), math.radians(s[2])
        for v, x in [(-math.sin(az), 232), (math.cos(az), 280), (math.sin(el), 328), (s[3] - s[1], 372)]:
            g.text(TX + x, y + 16, f"{v:+.2f}" if x != 372 else f"{v:+.0f}°", 12, t["ink2"], "end")
        g.text(TX + 432, y + 16, f"{int(s[5] * 100)} %", 12, t["ink2"], "end")
        for i, v in enumerate(s[6]):
            x = dx0 + i * 64
            if v is None: g.text(x + 32, y + 16, "—", 12, t["ink3"], "middle"); continue
            g.line(x + 8, y + 19, x + 8 + 48 * v, y + 19, DESC[i][2], 2.5)
            g.text(x + 32, y + 14, f"{v:.2f}", 11.5, t["ink"] if i in (1, 3, 4) else t["ink2"], "middle", 700 if i in (1, 3, 4) else 400)
        for i, v in enumerate(s[7:10]):
            g.text(rx0 + i * 78 + 40, y + 16, f"{v:.2f}", 12, t["ink"], "middle")
    if t["table_head"] == "rule": g.line(TX, TY + 24 + len(SOURCES) * 24, TX + TW, TY + 24 + len(SOURCES) * 24, t["ink"], 1.2)
    g.text(TX, TY + 24 + len(SOURCES) * 24 + 20, "Bold descriptors drive an axis (X, Y, Z). Overlap and proximity: mean over the other sounds; link: strongest pair link.", 10.8, t["ink3"], italic=True)

    # ---------------- status ----------------
    g.line(0, 850, W, 850, t["line"])
    g.text(14, 875, "Ready. Choose the axis descriptors and the group rules, then Preview (look) or WRITE (write automation).", 12, t["bgink2"])
    g.text(W - 14, 875, "Timbre and Space 3 · ICST 2026", 11, t["bgink3"], "end", italic=True, font=t["hfont"] if t["head"] == "serif" else None)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Timbre and Space 3 · {t['name']}</title>
<style>html,body{{margin:0;background:{t['bg']}}} svg{{display:block;font-family:'{t['font']}',Helvetica,Arial,sans-serif}}</style></head>
<body><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{chr(10).join(g.o)}</svg></body></html>"""

for k in THEMES: open(f"proposal_{k}.html", "w").write(build(k))
print("ok")
