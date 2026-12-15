"""Three graphic proposals for the Timbre and Space 3 panel (JSFX, 1180 x 890), 15 December 2026.
Same new layout in all three: Single sound (left) | Group: spectral overlap + temporal proximity (centre) | Space (right);
Carrier band below, in place of the old Rhythm band; Sources table; status bar. All labels in English.
Only shapes JSFX can draw (rects, rounded rects, lines, circles, text). Render: sh render.sh"""
import math
W, H = 1180, 890

# descriptor colours (same in every proposal): chips, axis lines, table headers
DESC = [("Attack", "attack", "#F2994A"), ("Brightness", "bright.", "#F2C94C"), ("Noisiness", "noise", "#A78BFA"),
        ("Density", "density", "#2EC4A6"), ("Dynamics", "dyn.", "#F26D6D"), ("Pitch (f0)", "f0", "#5EC8F2"),
        ("Envelope", "env.", "#D987E8")]
# source colours: ICST track colours, as in the first versions
TRACK = ["#0000FF", "#006400", "#8B0000", "#FF00FF", "#00B0B0", "#00008B", "#707070", "#FF8C00"]
SOURCES = [  # name, az start, el, az out, single offset, strength, descriptor values, overlap, proximity, link
    ("Serge LPG A", -60, 0, -22, (-50, 5), 0.50, [0.82, 0.55, 0.22, 0.48, 0.61, 0.40, 0.70], 0.71, 0.92, 0.64),
    ("Serge LPG B", 60, 0, 18, (52, 4), 0.50, [0.79, 0.62, 0.25, 0.51, 0.58, 0.47, 0.68], 0.71, 0.92, 0.64),
    ("Noise band", 150, 20, 160, (145, 25), 0.35, [0.30, 0.88, 0.91, 0.66, 0.44, None, 0.35], 0.18, 0.41, 0.05),
    ("Clarinet", -150, 10, -140, (-145, 12), 0.65, [0.25, 0.36, 0.12, 0.20, 0.52, 0.33, 0.22], 0.26, 0.38, 0.08),
    ("Bowed metal", 100, 35, 112, (104, 40), 0.40, [0.15, 0.74, 0.40, 0.31, 0.30, 0.58, 0.12], 0.33, 0.20, 0.11),
    ("Flute", -100, 25, -95, (-98, 28), 0.55, [0.35, 0.45, 0.30, 0.22, 0.38, 0.71, 0.28], 0.29, 0.35, 0.09),
]
SEL = 1

THEMES = {
 "A": dict(name="A · ICST slate blue", bg="#24323D", bar="#2E3E4A", panel="#1C2831", pborder="#3D5263",
           field="#14202A", fborder="#4A6275", text="#F4F8FB", text2="#B9C9D6", text3="#7F97AA",
           accent="#42A2C8", accent_hi="#7CC4E2", track="#0F1A22", knob="#E8F1F7",
           radar="#D5DEE6", ring="#9FB1C1", axis="#7C8E9E", rtext="#3A4A57",
           head="plain", on_bg="#42A2C8", on_tx="#0D1A22", off_bg="#2A3A46", off_tx="#9FB1C1",
           th_bg="#B9C9D6", th_tx="#14202A", row_a="#22303A", row_b="#283843", row_sel="#2F5B78",
           status="#1A262E", write_bg="#42A2C8", write_tx="#0D1A22", prev_bg="#2E3E4A", font="Helvetica Neue"),
 "B": dict(name="B · Deep navy, high contrast", bg="#0B1628", bar="#0F1E35", panel="#11223A", pborder="#22406A",
           field="#0A1424", fborder="#2C5384", text="#EEF4FB", text2="#A9BED6", text3="#6F89A8",
           accent="#3DA5FF", accent_hi="#8CCBFF", track="#081120", knob="#FFFFFF",
           radar="#0A1830", ring="#2B4D7A", axis="#3C6496", rtext="#A9BED6",
           head="stripe", on_bg="#3DA5FF", on_tx="#06101E", off_bg="#1A2F4D", off_tx="#7F9AB9",
           th_bg="#1B355A", th_tx="#DCE8F6", row_a="#0F1E33", row_b="#13253D", row_sel="#1F4A80",
           status="#081120", write_bg="#3DA5FF", write_tx="#06101E", prev_bg="#15294A", font="Helvetica Neue"),
 "C": dict(name="C · Light, navy headers", bg="#E6EDF4", bar="#1F4E79", panel="#FFFFFF", pborder="#C3D3E3",
           field="#F2F6FA", fborder="#AFC3D8", text="#11263C", text2="#3E5872", text3="#7A90A6",
           accent="#1F6FD1", accent_hi="#1F6FD1", track="#D9E4EF", knob="#FFFFFF",
           radar="#F3F7FB", ring="#B4C7DA", axis="#8EA6BE", rtext="#3E5872",
           head="band", on_bg="#1F6FD1", on_tx="#FFFFFF", off_bg="#DCE5EE", off_tx="#5E7790",
           th_bg="#1F4E79", th_tx="#FFFFFF", row_a="#FFFFFF", row_b="#F2F6FA", row_sel="#D3E5FA",
           status="#1F4E79", write_bg="#1F6FD1", write_tx="#FFFFFF", prev_bg="#FFFFFF", font="Helvetica Neue"),
}

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

class S:
    def __init__(s, t): s.t, s.o = t, []
    def rect(s, x, y, w, h, fill, stroke=None, rx=0, sw=1, op=1):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" fill-opacity="{op}"{st}/>')
    def text(s, x, y, txt, size=13, fill=None, anchor="start", weight=400, italic=False):
        fill = fill or s.t["text"]; it = ' font-style="italic"' if italic else ""
        s.o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"{it}>{esc(txt)}</text>')
    def line(s, x1, y1, x2, y2, stroke, sw=1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        s.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
    def circle(s, x, y, r, fill="none", stroke=None, sw=1):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"{st}/>')
    def ellipse(s, x, y, rx, ry, stroke, sw=1, fill="none"):
        s.o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def poly(s, pts, stroke, sw=1, fill="none"):
        p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
        s.o.append(f'<polyline points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

def build(key):
    t = THEMES[key]; g = S(t)
    g.rect(0, 0, W, H, t["bg"])
    # ---------- top bar ----------
    g.rect(0, 0, W, 44, t["bar"])
    light_bar = key == "C"
    g.rect(12, 8, 150, 28, t["prev_bg"], t["accent"] if not light_bar else "#FFFFFF", 5, 1.5)
    g.text(87, 27, "Preview", 14, t["accent"] if not light_bar else t["bar"], "middle", 700)
    g.text(176, 27, "Listener off · or run timbre_space3.lua from Actions (= WRITE)", 12.5,
           "#CFE0EF" if light_bar else t["text3"])
    g.rect(1018, 8, 150, 28, t["write_bg"], None, 5)
    g.text(1093, 27, "WRITE", 14, t["write_tx"], "middle", 700)
    if light_bar: g.rect(1018, 8, 150, 28, "none", "#FFFFFF", 5, 1.5)

    def section(x, y, w, h, title, sub, colr=None, on=None):
        colr = colr or t["accent"]
        g.rect(x, y, w, h, t["panel"], t["pborder"], 6)
        if t["head"] == "band" and h < 80:
            g.o.append(f'<path d="M{x+6},{y} h{84} v{h} h-84 a6,6 0 0 1 -6,-6 v{-(h-12)} a6,6 0 0 1 6,-6 z" fill="{t["bar"]}"/>')
            g.text(x + 12, y + h / 2 + 5, title, 14, "#FFFFFF", weight=700)
        elif t["head"] == "band":
            g.o.append(f'<path d="M{x},{y+26} v-20 a6,6 0 0 1 6,-6 h{w-12} a6,6 0 0 1 6,6 v20 z" fill="{t["bar"]}"/>')
            g.text(x + 12, y + 18, title, 14, "#FFFFFF", weight=700)
            g.text(x + 14 + len(title) * 8.4, y + 18, sub, 11.5, "#BFD3E6")
        elif t["head"] == "stripe":
            g.rect(x, y, 4, h, colr, None, 2)
            g.text(x + 14, y + 20, title, 14.5, t["text"], weight=700)
            g.text(x + 16 + len(title) * 8.6, y + 20, sub, 11.5, t["text3"])
        else:
            g.text(x + 12, y + 20, title, 14.5, t["text"], weight=700)
            g.text(x + 14 + len(title) * 8.6, y + 20, sub, 11.5, t["text3"])
            if h > 80: g.line(x + 12, y + 28, x + w - 12, y + 28, t["pborder"])
        if on is not None: toggle(x + w - 62, y + 5, 52, 18, on)

    def toggle(x, y, w, h, on, label=None):
        if key == "B":   # switch
            g.rect(x + w - 36, y + 1, 34, h - 2, t["on_bg"] if on else t["off_bg"], None, (h - 2) / 2)
            g.circle(x + w - 36 + (25 if on else 9), y + h / 2, (h - 6) / 2, "#FFFFFF")
            g.text(x + w - 42, y + h - 5, label or ("ON" if on else "OFF"), 11, t["text2"], "end", 700)
        else:
            g.rect(x, y, w, h, t["on_bg"] if on else t["off_bg"], None, h / 2 if key == "C" else 4)
            g.text(x + w / 2, y + h - 5, label or ("ON" if on else "OFF"), 11, t["on_tx"] if on else t["off_tx"], "middle", 700)

    def slider(x, y, w, label, v, vtxt, bip=False, lw=104, sub=None, dim=False):
        tc = t["text3"] if dim else t["text"]
        g.text(x, y + 13, label, 13, tc)
        x0, x1 = x + lw, x + w - 74
        g.rect(x0, y + 6, x1 - x0, 6, t["track"], t["fborder"] if key != "C" else None, 3)
        if bip:
            c = (x0 + x1) / 2; k = c + v * (x1 - x0) / 2
            g.line(c, y + 2, c, y + 16, t["text3"])
            g.rect(min(c, k), y + 6, abs(k - c), 6, t["accent"], None, 3)
        else:
            k = x0 + v * (x1 - x0)
            g.rect(x0, y + 6, k - x0, 6, t["text3"] if dim else t["accent"], None, 3)
        g.circle(k, y + 9, 7.5, t["knob"], t["accent"] if not dim else t["text3"], 1.5)
        g.rect(x1 + 10, y - 2, 62, 22, t["field"], t["fborder"], 4)
        g.text(x1 + 66, y + 13, vtxt, 13, tc, "end", 600)
        if bip:
            g.text(x0, y + 29, "◀ contradiction", 11, t["text3"]); g.text(x1, y + 29, "agreement ▶", 11, t["text3"], "end")

    def meter(x, y, w, label, v, colr):
        g.text(x, y + 10, label, 11.5, t["text2"])
        g.rect(x + 140, y + 2, w - 186, 8, t["track"], None, 4)
        g.rect(x + 140, y + 2, (w - 186) * v, 8, colr, None, 4)
        g.text(x + w - 8, y + 11, f"{v:.2f}", 12, t["text"], "end", 600)

    # ---------- left: single sound ----------
    LX, LW = 12, 360
    section(LX, 54, LW, 446, "Single sound", "around its own place", "#2EC4A6", True)
    mx, my, mw, mh = LX + 10, 88, LW - 20, 232
    g.rect(mx, my, mw, mh, t["radar"], t["ring"] if key != "A" else None, 4)
    g.text(mx + 8, my + 16, "Right loud · Front bright · Up sparse (never below the listener)", 11, t["rtext"])
    cx, cy = mx + mw / 2, my + mh / 2 - 8
    ax = [((-110, 0), (110, 0)), ((48, -36), (-48, 36)), ((0, 78), (0, -84))]  # L/R, back/front, elevation
    def P(u, v, w):  # u,v,w in -1..1
        return cx + u * 110 - v * 48, cy + v * 32 - w * 66
    # cube
    cs = [(a, b, c) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
    for a, b, c in cs:
        for a2, b2, c2 in cs:
            if (a, b, c) < (a2, b2, c2) and sum(p != q for p, q in zip((a, b, c), (a2, b2, c2))) == 1:
                p1, p2 = P(a * .9, b * .9, c * .9), P(a2 * .9, b2 * .9, c2 * .9)
                g.line(*p1, *p2, t["ring"], 1)
    axisdesc = [(4, "soft", "loud"), (1, "dark", "bright"), (3, "dense", "sparse")]
    for (i, (lo, hi)) in enumerate([((-1, 0, 0), (1, 0, 0)), ((0, -1, 0), (0, 1, 0)), ((0, 0, -1), (0, 0, 1))]):
        d, l, h = axisdesc[i]; col = DESC[d][2]
        p1, p2 = P(*lo), P(*hi)
        g.line(*p1, *p2, col, 2.5)
        g.text(p1[0] + (-6 if i == 0 else 0), p1[1] + (4 if i == 0 else 16 if i == 2 else 14), l, 11.5, t["rtext"], "end" if i == 0 else "middle", 600)
        g.text(p2[0] + (6 if i == 0 else 0), p2[1] + (4 if i == 0 else -6), h, 11.5, t["rtext"], "start" if i == 0 else "middle", 600)
    g.text(cx + 8, cy - 40, "central axis", 10.5, t["rtext"], italic=True)
    for k, s in enumerate(SOURCES):
        dv = s[6]; u, v, w = [max(-.85, min(.85, z)) for z in ((dv[4] - .5) * 2.4, (dv[1] - .5) * 2.0, (.5 - dv[3]) * 2.2)]
        px, py = P(u, v, w); fx, fy = P(u, v, -0.9)
        g.line(px, py, fx, fy, t["axis"], 1, "2,3")
        if k == SEL: g.circle(px, py, 10, "none", t["accent"] if key != "A" else "#FFFFFF", 2)
        g.circle(px, py, 6.5, TRACK[k], "#FFFFFF", 1.5)
        g.text(px + 9, py - 8, str(k + 1), 11, t["rtext"], weight=700)
    for i, b in enumerate(["3D", "Front", "Top", "Side"]):
        g.rect(mx + 8 + i * 56, my + mh - 30, 50, 22, t["field"] if key != "C" else "#FFFFFF", t["fborder"], 4)
        g.text(mx + 33 + i * 56, my + mh - 15, b, 11.5, t["text2"], "middle")
    g.rect(mx + 238, my + mh - 26, 14, 14, "none", t["rtext"], 3); g.rect(mx + 241, my + mh - 23, 8, 8, t["rtext"])
    g.text(mx + 258, my + mh - 15, "trail", 11.5, t["rtext"])
    # axis rows
    g.text(LX + 120, 336, "descriptor", 10.5, t["text3"], "middle"); g.text(LX + 230, 336, "sign", 10.5, t["text3"], "middle")
    g.text(LX + 296, 336, "calibration", 10.5, t["text3"], "middle")
    for i, (lab, d, sg, cal) in enumerate([("Left / Right", 4, "+", .52), ("Back / Front", 1, "+", .70), ("Elevation", 3, "−", .00)]):
        y = 346 + i * 32; nm, _, col = DESC[d]
        g.text(LX + 12, y + 15, lab, 13)
        g.rect(LX + 66 + 18, y, 18, 22, t["field"], t["fborder"], 3); g.text(LX + 93, y + 15, "◀", 9, t["text2"], "middle")
        g.rect(LX + 104, y, 96, 22, col, None, 4, op=0.22 if key != "C" else 0.25)
        g.rect(LX + 104, y, 4, 22, col, None, 2)
        g.text(LX + 156, y + 15, nm, 12.5, t["text"], "middle", 700)
        g.rect(LX + 202, y, 18, 22, t["field"], t["fborder"], 3); g.text(LX + 211, y + 15, "▶", 9, t["text2"], "middle")
        g.rect(LX + 222, y, 22, 22, t["field"], t["fborder"], 3); g.text(LX + 233, y + 16, sg, 14, t["text"], "middle", 700)
        g.rect(LX + 252, y + 8, 64, 6, t["track"], None, 3); g.circle(LX + 252 + cal * 64, y + 11, 6.5, t["knob"], t["accent"], 1.5)
        g.text(LX + 348, y + 15, f"{cal:.2f}", 12.5, t["text"], "end", 600)
    slider(LX + 12, 446, LW - 22, "Release", .25, "150 ms", lw=80, dim=True)
    slider(LX + 12, 474, LW - 22, "Strength", 1.0, "100 %", lw=80)

    # ---------- centre: group ----------
    PX, PW = 384, 412
    section(PX, 54, PW, 446, "Group", "relations between sounds · one value per pair", "#3DA5FF")
    def block(y, h, title, sub, colr, rows, note, now):
        g.rect(PX + 10, y, PW - 20, h, t["field"] if key != "C" else "#F7FAFD", t["fborder"], 5)
        g.rect(PX + 10, y, 4, h, colr, None, 2)
        g.text(PX + 24, y + 19, title, 13.5, t["text"], weight=700)
        g.text(PX + 26 + len(title) * 7.9, y + 19, sub, 11, t["text3"])
        toggle(PX + PW - 66, y + 6, 46, 18, True)
        yy = y + 32
        for r in rows:
            slider(PX + 24, yy, PW - 44, *r[:3], bip=r[3] if len(r) > 3 else False, lw=96)
            yy += 36 if (len(r) > 3 and r[3]) else 24
        g.text(PX + 24, yy + 8, note, 10.8, t["text3"]); yy += 16
        meter(PX + 24, yy, PW - 44, now[0], now[1], colr)
    block(84, 200, "Spectral overlap", "colour · shared spectrum", "#4C9BFF",
          [("Rule", 1.0, "+1.00", True), ("Strength", .5, "50 %"), ("Sensitivity", .6, "0.60"),
           ("Join", .1, "1.00 s"), ("Separate", .03, "0.30 s")],
          "below 0.35: each in its place · above 0.85: one point", ("now: mean overlap", .64))
    block(292, 200, "Temporal proximity", "rhythm · events close in time", "#7FDBFF",
          [("Rule", 1.0, "+1.00", True), ("Sensitivity", .5, "0.50"), ("Memory", .3, "1.50 s"),
           ("Join", .03, "0.30 s"), ("Separate", .03, "0.30 s")],
          "1 together · 0.4 independent · 0 alternating", ("now: mean proximity", .78))

    # ---------- right: space ----------
    SX, SW = 808, 360
    section(SX, 54, SW, 446, "Space", "", "#8CCBFF")
    lg = [("○", "start"), ("·", "single"), ("●", "output"), ("◎", "carrier")]
    for i, (sym, nm) in enumerate(lg):
        g.text(SX + 80 + i * 66, 74 if key != "C" else 72, f"{sym} {nm}", 11.5, "#BFD3E6" if key == "C" else t["text2"])
    rx_, ry_, rw_, rh_ = SX + 10, 88, SW - 20, 360
    g.rect(rx_, ry_, rw_, rh_, t["radar"], t["ring"] if key != "A" else None, 4)
    cx, cy, RX, RY, UP = rx_ + rw_ / 2, ry_ + 230, 150, 56, 150
    for f in (1, .75, .5, .25): g.ellipse(cx, cy, RX * f, RY * f, t["ring"], 1)
    g.line(cx - RX, cy, cx + RX, cy, t["axis"]); g.line(cx, cy - RY, cx, cy + RY, t["axis"])
    arc = [(cx + RX * math.cos(a), cy - UP * math.sin(a)) for a in [i * math.pi / 40 for i in range(41)]]
    g.poly(arc, t["ring"]); g.line(cx, cy, cx, cy - UP, t["ring"], 1)
    for (x_, y_, s_, a_) in [(cx, cy - RY - 8, "Front", "middle"), (cx, cy + RY + 16, "Back", "middle"),
                             (cx - RX - 6, cy + 4, "L", "end"), (cx + RX + 6, cy + 4, "R", "start"), (cx, cy - UP - 6, "Up", "middle")]:
        g.text(x_, y_, s_, 11.5, t["rtext"], a_, 600)
    def sp(az, el, r=.85):
        a, e = math.radians(az), math.radians(el)
        return cx + RX * r * math.sin(a) * math.cos(e), cy - RY * r * math.cos(a) * math.cos(e) - UP * r * math.sin(e)
    outs = []
    for k, s in enumerate(SOURCES):
        p0, p1, ps = sp(s[1], s[2]), sp(s[3], s[2]), sp(*s[4])
        g.line(*p0, *p1, t["axis"], 1.2)
        g.circle(*p0, 6, "none", TRACK[k], 1.8)
        g.circle(*ps, 2.5, t["axis"])
        outs.append(p1)
    g.line(*outs[0], *outs[1], t["accent"] if key != "A" else "#2F6F94", 2, "5,4")
    for k, p1 in enumerate(outs):
        if k == SEL: g.circle(*p1, 11, "none", t["accent"] if key != "A" else "#14202A", 2)
        g.circle(*p1, 7, TRACK[k], "#FFFFFF", 1.5)
        g.text(p1[0] + 9, p1[1] - 9, str(k + 1), 11.5, t["rtext"], weight=700)
    g.text(rx_ + 8, ry_ + 16, "joined: 1–2 (overlap 0.71, proximity 0.92)", 11, t["rtext"])
    for i, b in enumerate(["3D", "Front", "Top", "Side"]):
        g.rect(SX + 10 + i * 62, 458, 56, 24, t["field"] if key != "C" else "#FFFFFF", t["fborder"], 4)
        g.text(SX + 38 + i * 62, 474, b, 12, t["text2"], "middle")
    g.text(SX + SW - 12, 474, "drag to rotate", 11, t["text3"], "end")

    # ---------- carrier band ----------
    section(12, 508, 1156, 62, "Carrier", "", "#B9A6FF")
    g.rect(110, 524, 170, 26, t["on_bg"] if False else t["off_bg"], t["fborder"], 13 if key == "C" else 5)
    g.circle(128, 537, 5, "none", t["off_tx"], 1.5); g.text(140, 542, "Follow the carrier", 12.5, t["off_tx"], weight=700)
    g.rect(292, 524, 22, 26, t["field"], t["fborder"], 4); g.text(303, 541, "◀", 9, t["text2"], "middle")
    g.rect(316, 524, 110, 26, t["field"], t["fborder"], 4)
    g.rect(322, 532, 10, 10, TRACK[1], None, 2); g.text(384, 542, "track 2", 12.5, t["text"], "middle", 600)
    g.rect(428, 524, 22, 26, t["field"], t["fborder"], 4); g.text(439, 541, "▶", 9, t["text2"], "middle")
    slider(470, 528, 300, "Max delay", .37, "1.5 s", lw=80, dim=True)
    g.text(790, 534, "On: all move towards the carrier, which stays still. In agreement whoever", 11, t["text3"])
    g.text(790, 548, "resembles it arrives at once, whoever differs later or never.", 11, t["text3"])
    g.text(790, 562, "Off: each moves towards whoever resembles it (clusters).", 11, t["text3"])

    # ---------- sources table ----------
    section(12, 578, 1156, 264, "Sources", "position, strength, descriptors and relations of each sound", "#42A2C8")
    TX, TY, TW = 22, 610, 1136
    g.rect(TX, TY, TW, 24, t["th_bg"], None, 3)
    cols = [("CH", 26, "start"), ("", 52, None), ("Name", 66, "start"), ("X", 232, "end"), ("Y", 280, "end"), ("Z", 328, "end"),
            ("Δ", 372, "end"), ("strength", 432, "end")]
    for nm, x, a in cols:
        if nm: g.text(TX + x, TY + 16, nm, 12, t["th_tx"], a, 700)
    dx0 = TX + 452
    for i, (_, sh, col) in enumerate(DESC):
        x = dx0 + i * 64
        g.rect(x + 4, TY + 4, 58, 16, col, None, 3, op=0.9)
        g.text(x + 33, TY + 16, sh + (" X" if i == 4 else " Y" if i == 1 else " Z" if i == 3 else ""), 11.5, "#0D1A22", "middle", 700)
    rx0 = dx0 + 7 * 64 + 8
    for i, (nm, col) in enumerate([("overlap", "#4C9BFF"), ("proximity", "#7FDBFF"), ("link", t["th_tx"])]):
        x = rx0 + i * 78
        if i < 2: g.rect(x + 2, TY + 4, 72, 16, col, None, 3, op=0.9)
        g.text(x + 38, TY + 16, nm, 11.5, "#0D1A22" if i < 2 else t["th_tx"], "middle", 700)
    for k, s in enumerate(SOURCES):
        y = TY + 24 + k * 24
        g.rect(TX, y, TW, 24, t["row_sel"] if k == SEL else (t["row_a"] if k % 2 == 0 else t["row_b"]))
        g.text(TX + 26, y + 16, str(k + 1), 12.5, t["text"], "start", 600)
        g.rect(TX + 50, y + 5, 14, 14, TRACK[k], "#FFFFFF" if key != "C" else None, 3)
        g.text(TX + 72, y + 16, s[0], 12.5, t["text"])
        az, el = math.radians(s[3]), math.radians(s[2])
        for v, x in [(math.sin(az) * -1, 232), (math.cos(az), 280), (math.sin(el), 328), (s[3] - s[1], 372)]:
            g.text(TX + x, y + 16, f"{v:+.2f}" if x != 372 else f"{v:+.0f}°", 12.5, t["text2"], "end")
        g.text(TX + 432, y + 16, f"{int(s[5] * 100)} %", 12.5, t["text2"], "end")
        for i, v in enumerate(s[6]):
            x = dx0 + i * 64
            if v is None:
                g.text(x + 33, y + 16, "—", 12.5, t["text3"], "middle"); continue
            g.rect(x + 6, y + 15, 54 * v, 4, DESC[i][2], None, 2)
            g.text(x + 33, y + 12, f"{v:.2f}", 11.5, t["text"] if i in (1, 3, 4) else t["text2"], "middle", 700 if i in (1, 3, 4) else 400)
        for i, v in enumerate(s[7:10]):
            x = rx0 + i * 78
            g.text(x + 38, y + 16, f"{v:.2f}", 12.5, t["text"], "middle")
    g.text(TX, TY + 24 + len(SOURCES) * 24 + 20, "Bold descriptors drive an axis (X, Y, Z). Overlap and proximity: mean over the other sounds; link: strongest pair link.", 11, t["text3"])
    # empty rows hint
    for k in range(4, 8):
        y = TY + 24 + k * 24 + 30
    # ---------- status bar ----------
    g.rect(0, 850, W, 40, t["status"])
    g.text(16, 875, "Ready. Choose the axis descriptors and the group rules, then Preview (look) or WRITE (write automation).", 12.5,
           "#FFFFFF" if key == "C" else t["text2"])
    g.text(W - 14, 875, "Timbre and Space 3 · ICST 2026", 11.5, "#BFD3E6" if key == "C" else t["text3"], "end")
    svg = "\n".join(g.o)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Timbre and Space 3 · {t['name']}</title>
<style>html,body{{margin:0;background:{t['bg']}}} svg{{display:block;font-family:'{t['font']}',Helvetica,Arial,sans-serif}}</style></head>
<body><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{svg}</svg></body></html>"""

for k in THEMES:
    open(f"proposal_{k}.html", "w").write(build(k))
print("ok")
