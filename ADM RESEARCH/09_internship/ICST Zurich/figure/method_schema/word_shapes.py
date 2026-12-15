#!/usr/bin/env python3
"""Method schema in six stages as native Word shapes (DrawingML group).

Usage: python3 word_shapes.py <unpacked_docx_dir>
Replaces the picture run of Figure 2 (method_schema.png) in word/document.xml with an
mc:AlternateContent run: Choice = editable group of shapes, Fallback = the same picture.
15 Dec 2026, after the Miro board "ICST Zurich".
"""
import re
import sys
from xml.sax.saxutils import escape

MM = 36000  # EMU per mm
FONT = "Helvetica Neue"
INK = "1F1F1F"

C = {
    "blue": ("6F8FDC", "EEF3FC", "C8D7F4"),
    "blue5": ("B9C9EE", "EDF1FA", "C8D7F4"),
    "orange": ("F0A35A", "FDF3E9", "F6D2A8"),
    "violet": ("8A7BE0", "ECEAFB", "C8D7F4"),
}
NUM_ORANGE = "A65A1E"

_id = [100]


def nid():
    _id[0] += 1
    return _id[0]


def e(v):
    return int(round(v * MM))


def run(text, bold=False, size=8, color=INK):
    b = "<w:b/><w:bCs/>" if bold else ""
    return (f'<w:r><w:rPr><w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}"/>{b}'
            f'<w:color w:val="{color}"/><w:sz w:val="{size * 2}"/><w:szCs w:val="{size * 2}"/>'
            f'<w:lang w:val="en-GB"/></w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r>')


def para(runs, jc="left"):
    return (f'<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>'
            f'<w:ind w:left="0" w:right="0" w:firstLine="0"/><w:jc w:val="{jc}"/></w:pPr>{"".join(runs)}</w:p>')


def shape(x, y, w, h, prst, fill, line, lw_pt, paras=None, anchor="t", ins=(2.2, 1.8, 2.2, 1.0),
          radius=None, name="Shape"):
    av = "<a:avLst/>"
    if radius is not None:
        adj = int(round(radius / min(w, h) * 100000))
        av = f'<a:avLst><a:gd name="adj" fmla="val {adj}"/></a:avLst>'
    fill_xml = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else "<a:noFill/>"
    ln = f'<a:ln w="{int(lw_pt * 12700)}"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>'
    txbx = ""
    if paras:
        txbx = f'<wps:txbx><w:txbxContent>{"".join(paras)}</w:txbxContent></wps:txbx>'
    l, t, r, b = (e(v) for v in ins)
    body = (f'<wps:bodyPr rot="0" vert="horz" wrap="square" lIns="{l}" tIns="{t}" rIns="{r}" bIns="{b}" '
            f'anchor="{anchor}" anchorCtr="0" upright="1"><a:noAutofit/></wps:bodyPr>')
    return (f'<wps:wsp><wps:cNvPr id="{nid()}" name="{name}"/><wps:cNvSpPr/><wps:spPr>'
            f'<a:xfrm><a:off x="{e(x)}" y="{e(y)}"/><a:ext cx="{e(w)}" cy="{e(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="{prst}">{av}</a:prstGeom>{fill_xml}{ln}</wps:spPr>{txbx}{body}</wps:wsp>')


def arrow(x1, y1, x2, y2, name="Arrow"):
    flip = ""
    return (f'<wps:wsp><wps:cNvPr id="{nid()}" name="{name}"/><wps:cNvCnPr/><wps:spPr>'
            f'<a:xfrm{flip}><a:off x="{e(min(x1, x2))}" y="{e(min(y1, y2))}"/>'
            f'<a:ext cx="{e(abs(x2 - x1))}" cy="{e(abs(y2 - y1))}"/></a:xfrm>'
            f'<a:prstGeom prst="straightConnector1"><a:avLst/></a:prstGeom><a:noFill/>'
            f'<a:ln w="19050"><a:solidFill><a:srgbClr val="{INK}"/></a:solidFill>'
            f'<a:tailEnd type="triangle" w="med" len="med"/></a:ln></wps:spPr><wps:bodyPr/></wps:wsp>')


# ---------------------------------------------------------------- layout (mm)
W = 155.0
BX, BW = 14.0, 141.0          # stage boxes
PAD, GAP_IN = 3.5, 5.0        # inner padding and gap between inner boxes
IW = (BW - 2 * PAD - GAP_IN) / 2
IX1, IX2 = BX + PAD, BX + PAD + IW + GAP_IN
TITLE_H = 7.6
ARROW_GAP = 6.0
CIRCLE = 8.0

stages = [
    dict(n="1", col="blue", h=9.0, title=[("Sources", True), ("  |  audio signals, one dry mono track per sound", False)]),
    dict(n="2", col="blue", h=28.0, title=[("Audio analysis", True), ("  |  low-level features of each sound", False)],
         inner=[[[("Temporal", True)], [("events (attacks, entries)", False)], [("loudness envelope (5 ms)", False)]],
                [[("Spectral", True)], [("energy in 24 critical bands", False)], [("brightness, noisiness", False)]]]),
    dict(n="3", col="blue", h=23.5, title=[("Relations between sounds", True), ("  |  mid-level, one value per pair at every moment", False)],
         inner=[[[("Spectral overlap", True), (" (colour)", False)], [("shared energy across the 24 bands", False)]],
                [[("Temporal proximity", True), (" (time)", False)], [("how close in time their events fall", False)]]]),
    dict(n="4", col="orange", h=23.5, title=[("Rule  |  similarity becomes distance, with a sign set by the composer", True)],
         inner=[[[("Agreement (+)", True)], [("alike together, different apart", False)]],
                [[("Contradiction (−)", True)], [("alike apart, different together", False)]]]),
    dict(n="5", col="blue5", h=23.5, title=[("Relations in space", True), ("  |  the proposal: states, not trajectories", False)],
         inner=[[[("Distance", True)], [("together or apart, over time", False)]],
                [[("Composer", True)], [("keeps, corrects or reverses it", False)]]], harrow=True),
    dict(n="6", col="violet", h=13.5, title=[("Ambisonic encoding", True), ("  |", False)],
         title2=[("ICST AmbiEncoder X, Y, Z, written as automation curves in REAPER", False)]),
]


def build():
    boxes, inners, circles, arrows = [], [], [], []
    y = 0.0
    prev_bottom = None
    for s in stages:
        line, fill, inner_line = C[s["col"]]
        if prev_bottom is not None:
            arrows.append(arrow(BX + BW / 2, prev_bottom, BX + BW / 2, y, name=f"Arrow {s['n']}"))
        tparas = [para([run(t, b, 9) for t, b in s["title"]])]
        if "title2" in s:
            tparas.append(para([run(t, b, 9) for t, b in s["title2"]]))
        boxes.append(shape(BX, y, BW, s["h"], "roundRect", fill, line, 1.25, tparas,
                           anchor="t" if "inner" in s else "ctr",
                           ins=(2.4, 1.9 if "inner" in s else 0.6, 2.4, 0.6), radius=2.2,
                           name=f"Stage {s['n']}"))
        if "inner" in s:
            ih = s["h"] - TITLE_H - 3.2
            for k, lines in enumerate(s["inner"]):
                ix = IX1 if k == 0 else IX2
                ps = [para([run(t, b, 8) for t, b in ln], jc="center") for ln in lines]
                inners.append(shape(ix, y + TITLE_H, IW, ih, "roundRect", "FFFFFF", inner_line, 1.0, ps,
                                    anchor="ctr", ins=(1.2, 0.6, 1.2, 0.6), radius=1.6,
                                    name=f"Stage {s['n']} box {k + 1}"))
            if s.get("harrow"):
                cy = y + TITLE_H + ih / 2
                arrows.append(arrow(IX1 + IW + 0.3, cy, IX2 - 0.2, cy, name="Arrow Distance to Composer"))
        num_col = NUM_ORANGE if s["col"] == "orange" else INK
        circles.append(shape(1.5, y + (s["h"] - CIRCLE) / 2, CIRCLE, CIRCLE, "ellipse", "FFFFFF", num_col, 1.25,
                             [para([run(s["n"], True, 10, num_col)], jc="center")], anchor="ctr",
                             ins=(0, 0, 0, 0), name=f"Number {s['n']}"))
        prev_bottom = y + s["h"]
        y += s["h"] + ARROW_GAP
    H = prev_bottom
    return "".join(boxes + inners + circles + arrows), H


def group_run(fallback_drawing):
    children, H = build()
    cx, cy = e(W), e(H)
    grp = (f'<wpg:wgp><wpg:cNvGrpSpPr/><wpg:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/>'
           f'<a:chOff x="0" y="0"/><a:chExt cx="{cx}" cy="{cy}"/></a:xfrm></wpg:grpSpPr>{children}</wpg:wgp>')
    drawing = (f'<w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
               f'<wp:effectExtent l="0" t="0" r="0" b="0"/>'
               f'<wp:docPr id="3" name="Method schema" descr="The method in six stages: sources, audio analysis, '
               f'relations between sounds, rule, relations in space, Ambisonic encoding."/><wp:cNvGraphicFramePr/>'
               f'<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
               f'<a:graphicData uri="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup">{grp}'
               f'</a:graphicData></a:graphic></wp:inline></w:drawing>')
    return (f'<w:r><w:rPr><w:noProof/></w:rPr><mc:AlternateContent><mc:Choice Requires="wpg">{drawing}</mc:Choice>'
            f'<mc:Fallback>{fallback_drawing}</mc:Fallback></mc:AlternateContent></w:r>')


def main(unpacked):
    path = f"{unpacked}/word/document.xml"
    d = open(path, encoding="utf-8").read()
    m = re.search(r'<w:r><w:rPr><w:noProof/></w:rPr>(<w:drawing>(?:(?!</w:drawing>).)*?method_schema\.png.*?</w:drawing>)</w:r>', d, re.S)
    if not m:
        sys.exit("picture run of method_schema.png not found")
    d = d[:m.start()] + group_run(m.group(1)) + d[m.end():]
    open(path, "w", encoding="utf-8").write(d)
    print("group inserted")


if __name__ == "__main__":
    main(sys.argv[1])
