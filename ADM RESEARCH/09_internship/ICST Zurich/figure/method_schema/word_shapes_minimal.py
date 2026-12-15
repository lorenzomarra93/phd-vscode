#!/usr/bin/env python3
"""Method schema, minimal style, as native Word shapes (same content as method_schema_tikz.tex).

Usage: python3 word_shapes_minimal.py <unpacked_docx_dir> <fallback_png_name_in_media>
Replaces the run of Figure 2 (the earlier group "Method schema", or the picture method_schema.png)
with an mc:AlternateContent run: Choice = editable group of shapes, Fallback = picture.
Font: Academico, as the document; lambda and minus in Times New Roman (Academico lacks them).
15 Dec 2026.
"""
import re
import sys
from xml.sax.saxutils import escape

MM = 36000
FONT = "Academico"
GREEK = "Times New Roman"
INK = "000000"
GREY = "808080"

_id = [200]


def nid():
    _id[0] += 1
    return _id[0]


def e(v):
    return int(round(v * MM))


def run(text, size, italic=False, color=INK, font=FONT):
    i = "<w:i/><w:iCs/>" if italic else ""
    return (f'<w:r><w:rPr><w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}"/>{i}'
            f'<w:color w:val="{color}"/><w:sz w:val="{int(size * 2)}"/><w:szCs w:val="{int(size * 2)}"/>'
            f'<w:lang w:val="en-GB"/></w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r>')


def para(segs, size, jc="center", color=INK, after=0):
    """segs: list of (text, italic) or (text, italic, font)."""
    runs = "".join(run(s[0], size, s[1], color, s[2] if len(s) > 2 else FONT) for s in segs)
    return (f'<w:p><w:pPr><w:spacing w:before="0" w:after="{after}" w:line="240" w:lineRule="auto"/>'
            f'<w:ind w:left="0" w:right="0" w:firstLine="0"/><w:jc w:val="{jc}"/></w:pPr>{runs}</w:p>')


def textshape(x, y, w, h, paras, border=True, radius=1.2, name="Box"):
    if border:
        geom = f'<a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val {int(radius / min(w, h) * 100000)}"/></a:avLst></a:prstGeom>'
        fill = '<a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill>'
        ln = f'<a:ln w="7620"><a:solidFill><a:srgbClr val="{INK}"/></a:solidFill></a:ln>'
        ins = (e(2), e(0.8), e(2), e(0.8))
        jc_anchor = "ctr"
    else:
        geom = '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
        fill = "<a:noFill/>"
        ln = "<a:ln><a:noFill/></a:ln>"
        ins = (0, 0, 0, 0)
        jc_anchor = "ctr"
    return (f'<wps:wsp><wps:cNvPr id="{nid()}" name="{name}"/><wps:cNvSpPr txBox="{0 if border else 1}"/><wps:spPr>'
            f'<a:xfrm><a:off x="{e(x)}" y="{e(y)}"/><a:ext cx="{e(w)}" cy="{e(h)}"/></a:xfrm>{geom}{fill}{ln}</wps:spPr>'
            f'<wps:txbx><w:txbxContent>{"".join(paras)}</w:txbxContent></wps:txbx>'
            f'<wps:bodyPr rot="0" vert="horz" wrap="square" lIns="{ins[0]}" tIns="{ins[1]}" rIns="{ins[2]}" bIns="{ins[3]}" '
            f'anchor="{jc_anchor}" anchorCtr="0" upright="1"><a:noAutofit/></wps:bodyPr></wps:wsp>')


def arrow(x, y1, y2):
    return (f'<wps:wsp><wps:cNvPr id="{nid()}" name="Arrow"/><wps:cNvCnPr/><wps:spPr>'
            f'<a:xfrm><a:off x="{e(x)}" y="{e(y1)}"/><a:ext cx="0" cy="{e(y2 - y1)}"/></a:xfrm>'
            f'<a:prstGeom prst="straightConnector1"><a:avLst/></a:prstGeom><a:noFill/>'
            f'<a:ln w="11430"><a:solidFill><a:srgbClr val="{INK}"/></a:solidFill>'
            f'<a:tailEnd type="arrow" w="med" len="med"/></a:ln></wps:spPr><wps:bodyPr/></wps:wsp>')


TITLE, SUB, LAB = 11, 9, 9
W = 134.0
GAP = 7.0
H1, H2 = 12.5, 16.5  # boxes with one or two lines under the title

stages = [
    ([("Sources", False)],
     [[("one dry mono track per sound, with base positions written by the composer", False)]]),
    ([("Audio analysis ", False), ("(low-level, each sound)", True)],
     [[("temporal: events (attacks, entries), loudness envelope (5 ms)", False)],
      [("spectral: energy in 24 critical bands, brightness, noisiness", False)]]),
    ([("Relations between sounds ", False), ("(mid-level, one value per pair)", True)],
     [[("spectral overlap (colour)  ·  temporal proximity (time)", False)]]),
    ([("Rule ", False), ("(sign set by the composer)", True)],
     [[("agreement (+): alike together, different apart", False)],
      [("contradiction (", False), ("−", False, GREEK), ("): alike apart, different together", False)]]),
    ([("Relations in space", False)],
     [[("distance over time: states, not trajectories", False)],
      [("the composer keeps, corrects or reverses each proposal", False)]]),
    ([("Ambisonic encoding ", False), ("(ICST AmbiEncoder)", True)],
     [[("X", True), (", ", False), ("Y", True), (", ", False), ("Z", True), (" written as automation curves in Reaper", False)]]),
]
labels = [
    [("mono files", False)],
    [("features of each sound", False)],
    [("similarity ", False), ("s", True), ("(", False), ("t", True), (")", False)],
    [("link ", False), ("λ", True, GREEK), ("(", False), ("t", True), (")", False)],
    [("positions", False)],
]


def build():
    shapes, arrows, labs = [], [], []
    y = 0.0
    bottoms = []
    for k, (title, subs) in enumerate(stages):
        h = H1 if len(subs) == 1 else H2
        ps = [para(title, TITLE, after=40)] + [para(s, SUB) for s in subs]
        shapes.append(textshape(0, y, W, h, ps, name=f"Stage {k + 1}"))
        if bottoms:
            yb = bottoms[-1]
            arrows.append(arrow(W / 2, yb, y))
            labs.append(textshape(W / 2 + 1.8, yb + GAP / 2 - 2.3, 60, 4.6,
                                  [para(labels[k - 1], LAB, jc="left", color=GREY)], border=False, name="Label"))
        bottoms.append(y + h)
        y += h + GAP
    return "".join(shapes + arrows + labs), bottoms[-1]


def group_run(fallback_drawing):
    children, H = build()
    cx, cy = e(W), e(H)
    grp = (f'<wpg:wgp><wpg:cNvGrpSpPr/><wpg:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/>'
           f'<a:chOff x="0" y="0"/><a:chExt cx="{cx}" cy="{cy}"/></a:xfrm></wpg:grpSpPr>{children}</wpg:wgp>')
    drawing = (f'<w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
               f'<wp:effectExtent l="0" t="0" r="0" b="0"/>'
               f'<wp:docPr id="3" name="Method schema" descr="The method: sources, audio analysis, relations between '
               f'sounds, rule, relations in space, Ambisonic encoding."/><wp:cNvGraphicFramePr/>'
               f'<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
               f'<a:graphicData uri="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup">{grp}'
               f'</a:graphicData></a:graphic></wp:inline></w:drawing>')
    return (f'<w:r><w:rPr><w:noProof/></w:rPr><mc:AlternateContent><mc:Choice Requires="wpg">{drawing}</mc:Choice>'
            f'<mc:Fallback>{fallback_drawing}</mc:Fallback></mc:AlternateContent></w:r>'), cx, cy


def main(unpacked):
    path = f"{unpacked}/word/document.xml"
    d = open(path, encoding="utf-8").read()
    # current Figure 2 run: AlternateContent with the group, or a plain picture run
    m = re.search(r'<w:r><w:rPr><w:noProof/></w:rPr><mc:AlternateContent><mc:Choice Requires="wpg">.*?</mc:AlternateContent></w:r>', d, re.S)
    if m:
        fb = re.search(r'<mc:Fallback>(.*?)</mc:Fallback>', m.group(0), re.S).group(1)
    else:
        m = re.search(r'<w:r><w:rPr><w:noProof/></w:rPr>(<w:drawing>(?:(?!</w:drawing>).)*?method_schema\.png.*?</w:drawing>)</w:r>', d, re.S)
        if not m:
            sys.exit("Figure 2 run not found")
        fb = m.group(1)
    new, cx, cy = group_run("")
    # fallback picture: width of the group, height from the aspect of media/image2.png
    import struct
    with open(f"{unpacked}/word/media/image2.png", "rb") as f:
        pw, ph = struct.unpack(">II", f.read(24)[16:24])
    fy = int(round(cx * ph / pw))
    fb = re.sub(r'<wp:extent cx="\d+" cy="\d+"/>', f'<wp:extent cx="{cx}" cy="{fy}"/>', fb)
    fb = re.sub(r'<a:ext cx="\d+" cy="\d+"/>', f'<a:ext cx="{cx}" cy="{fy}"/>', fb)
    fb = fb.replace('name="method_schema.png"', 'name="method_schema_minimal.png"')
    new = new.replace("<mc:Fallback></mc:Fallback>", f"<mc:Fallback>{fb}</mc:Fallback>")
    d = d[:m.start()] + new + d[m.end():]
    open(path, "w", encoding="utf-8").write(d)
    print("minimal group inserted", cx, cy)


if __name__ == "__main__":
    main(sys.argv[1])
