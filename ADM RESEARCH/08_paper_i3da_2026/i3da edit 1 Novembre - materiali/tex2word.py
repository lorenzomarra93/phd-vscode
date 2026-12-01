#!/usr/bin/env python3
"""Converte i due .tex del paper I3DA in .docx con commenti Word veri.

Uso (dalla cartella 08_paper_i3da_2026):
    python3 "i3da edit 1 Novembre - materiali/tex2word.py"

Servono pandoc, tectonic e pdftoppm (Homebrew). Per ogni paper:
  1. compila il .tex con tectonic in una cartella temporanea e legge dal .aux
     i numeri di sezioni, figure, tabelle, equazioni e citazioni, dal .bbl la
     bibliografia: in Word i numeri sono quelli del PDF;
  2. renderizza ogni tikzpicture in PNG;
  3. riscrive il LaTeX in una forma che pandoc capisce: \\nota{} e
     \\revisore{}{} ecc. diventano ambienti CMT*, \\ref e \\cite diventano numeri;
  4. pandoc + word_comments.lua producono il .docx; ogni ambiente CMT* diventa
     un commento Word ancorato al paragrafo (o figura, tabella, elenco) che lo
     precede.

Uscita in "i3da Word/": i due .docx, una copia di base in "_base (non
modificare)/" per il confronto al ritorno su LaTeX, e mappa_*.json con le
corrispondenze numero -> etichetta / chiave bibtex.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent           # 08_paper_i3da_2026
HERE = Path(__file__).resolve().parent
OUT = ROOT / "i3da Word"
LUA = HERE / "word_comments.lua"

PAPERS = [
    ("i3da edit 1 Novembre", ROOT / "i3da edit 1 Novembre" / "i3da edit 1 Novembre.tex"),
    ("i3da v1 commentato", ROOT / "i3da v1 commentato" / "i3da v1 commentato.tex"),
]

COMMENT_CMDS = {"nota": 1, "revisore": 2, "critico": 2, "medio": 2, "minore": 2}

# in Word il tipo di commento è l'autore, non il colore del riquadro
LEGENDA_WORD = [
    ("Azzurro: commento", "Autore \\emph{Revisore} (azzurro nel PDF): commento"),
    ("Rosso: errore", "\\emph{Critico} (rosso): errore"),
    ("Arancio: imprecisione", "\\emph{Medio} (arancio): imprecisione"),
    ("Giallo: forma", "\\emph{Minore} (giallo): forma"),
]


# --------------------------------------------------------------------------
# LaTeX: gruppi bilanciati
# --------------------------------------------------------------------------
def group_end(s, i):
    """s[i] == '{': indice subito dopo la graffa che chiude."""
    assert s[i] == "{", s[i:i + 30]
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    raise ValueError("graffa non chiusa: " + s[i:i + 60])


def replace_command(s, name, nargs, fn):
    """Sostituisce \\name{a}{b}... con fn(args); salta \\name seguito da lettere."""
    pat = re.compile(r"\\" + name + r"(?![A-Za-z])\s*(?=\{)")
    out, pos = [], 0
    while True:
        m = pat.search(s, pos)
        if not m:
            out.append(s[pos:])
            return "".join(out)
        args, j = [], m.end()
        for _ in range(nargs):
            while s[j].isspace():
                j += 1
            k = group_end(s, j)
            args.append(s[j + 1:k - 1])
            j = k
        out.append(s[pos:m.start()])
        out.append(fn(*args))
        pos = j


def strip_comments(tex):
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", line) for line in tex.splitlines())


def roman(n):
    vals = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    r = ""
    for v, sym in vals:
        while n >= v:
            r, n = r + sym, n - v
    return r


# --------------------------------------------------------------------------
# compilazione: numeri dal .aux, bibliografia dal .bbl, figure TikZ
# --------------------------------------------------------------------------
def compile_paper(tex_path, build):
    for item in tex_path.parent.iterdir():
        dest = build / item.name
        if item.is_dir():
            shutil.copytree(item, dest)
        else:
            shutil.copy2(item, dest)
    main = build / "paper.tex"
    shutil.copy2(tex_path, main)
    r = subprocess.run(["tectonic", "--keep-intermediates", "paper.tex"], cwd=build,
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("tectonic non compila %s:\n%s" % (tex_path.name, r.stderr[-3000:]))
    aux = (build / "paper.aux").read_text()
    labels = {}
    for m in re.finditer(r"\\newlabel\{([^}]*)\}\{\{(.*?)\}\{", aux):
        val = re.sub(r"\\mbox\s*\{(.*)\}", r"\1", m.group(2)).strip()
        labels[m.group(1)] = val
    cites = {m.group(1): int(m.group(2))
             for m in re.finditer(r"\\bibcite\{([^}]*)\}\{(\d+)\}", aux)}
    bbl = (build / "paper.bbl").read_text()
    return labels, cites, bbl


def bbl_entries(bbl):
    body = bbl.split("\\BIBdecl", 1)[1].split("\\end{thebibliography}")[0]
    parts = re.split(r"\\bibitem\{([^}]*)\}", body)
    entries = []
    for key, text in zip(parts[1::2], parts[2::2]):
        text = re.sub(r"\\hskip[^\\]*\\relax", " ", text)
        text = re.sub(r"\\BIBentry(ALT|STD)interwordspacing", "", text)
        text = text.replace("\\newblock", "")
        text = re.sub(r"\s+", " ", text).strip()
        entries.append((key, text))
    return entries


TIKZ_DOC = r"""\documentclass[border=4pt]{standalone}
\usepackage[T1]{fontenc}
\usepackage{mathptmx}
\usepackage{amsmath,amssymb,textcomp,xcolor}
\usepackage{tikz}
\usetikzlibrary{arrows.meta, positioning}
\begin{document}
%s
\end{document}
"""


def render_tikz(code, png, build):
    tex = build / (png.stem + ".tex")
    tex.write_text(TIKZ_DOC % code)
    r = subprocess.run(["tectonic", tex.name], cwd=build, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("TikZ non compila (%s):\n%s" % (png.stem, r.stderr[-2000:]))
    subprocess.run(["pdftoppm", "-png", "-r", "300", "-singlefile",
                    str(build / (png.stem + ".pdf")), str(png.with_suffix(""))], check=True)


# --------------------------------------------------------------------------
# riscrittura del LaTeX per pandoc
# --------------------------------------------------------------------------
def cite_text(keys, cites):
    nums = sorted(cites[k.strip()] for k in keys.split(","))
    out, i = [], 0
    while i < len(nums):              # come il pacchetto cite: 3+ consecutivi -> intervallo
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        if j - i >= 2:
            out.append("%d--%d" % (nums[i], nums[j]))
        else:
            out.extend(str(n) for n in nums[i:j + 1])
        i = j + 1
    return "[" + ",".join(out) + "]"


def preprocess(tex, labels, cites, bbl, figdir, build, stem):
    tex = strip_comments(tex)
    title = tex[tex.index("\\title{") + 6:]
    title = title[1:group_end(title, 0) - 1]
    title = re.sub(r"\s*\\\\\s*", " ", title)
    body = tex.split("\\begin{document}", 1)[1].split("\\end{document}", 1)[0]

    body = replace_command(body, "title", 1, lambda a: "")
    body = replace_command(body, "author", 1, lambda a: "")
    body = re.sub(r"\\maketitle|\\listoftodos(\[[^\]]*\])?", "", body)

    # commenti -> ambienti CMT*
    for cmd, n in COMMENT_CMDS.items():
        if n == 1:
            fn = (lambda c: lambda x: "\n\n\\begin{CMT%s}\n%s\n\\end{CMT%s}\n\n" % (c, x, c))(cmd)
        else:
            fn = (lambda c: lambda t, x: "\n\n\\begin{CMT%s}\n\\textbf{%s.} %s\n\\end{CMT%s}\n\n"
                  % (c, t, x, c))(cmd)
        body = replace_command(body, cmd, n, fn)
    for old, new in LEGENDA_WORD:
        body = body.replace(old, new)

    # abstract e parole chiave come testo normale
    body = body.replace("\\begin{abstract}", "\\section*{Abstract}\n")
    body = body.replace("\\end{abstract}", "")
    body = re.sub(r"\\begin\{IEEEkeywords\}(.*?)\\end\{IEEEkeywords\}",
                  lambda m: "\n\n\\textit{Index Terms}: " + m.group(1).strip() + "\n\n",
                  body, flags=re.S)

    # titoli numerati come in IEEEtran: I., A., 1)
    counters = [0, 0, 0]

    def heading(m):
        level = {"section": 0, "subsection": 1, "subsubsection": 2}[m.group(1)]
        counters[level] += 1
        for k in range(level + 1, 3):
            counters[k] = 0
        num = [roman(counters[0]) + ".", chr(64 + counters[1]) + ".", "%d)" % counters[2]][level]
        return "\\%s{%s " % (m.group(1), num)

    body = re.sub(r"\\(section|subsection|subsubsection)\{", heading, body)

    # figure e tabelle: numero nella didascalia, TikZ -> PNG
    def float_env(m):
        env, content = m.group(1), m.group(2)
        lab = re.search(r"\\label\{([^}]*)\}", content)
        num = labels[lab.group(1)] if lab else "?"
        prefix = ("TABLE %s. " if env.startswith("table") else "Fig.~%s. ") % num
        content = content.replace("\\caption{", "\\caption{" + prefix, 1)

        def tikz(t):
            png = figdir / ("tikz_%s_%s.png" % (stem, lab.group(1).replace(":", "_")))
            render_tikz(t.group(0), png, build)
            return "\\includegraphics[width=\\columnwidth]{%s}" % png.name

        content = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", tikz, content, flags=re.S)
        return "\\begin{%s}%s\\end{%s}" % (env, content, env)

    body = re.sub(r"\\begin\{(figure\*?|table\*?)\}(.*?)\\end\{\1\}", float_env, body, flags=re.S)

    # equazioni numerate -> display math con il numero accanto
    def equation(m):
        content = m.group(1)
        lab = re.search(r"\\label\{([^}]*)\}", content)
        content = re.sub(r"\\label\{[^}]*\}", "", content).strip()
        num = labels[lab.group(1)] if lab else "?"
        return "\\[ %s \\qquad (%s) \\]" % (content, num)

    body = re.sub(r"\\begin\{equation\}(.*?)\\end\{equation\}", equation, body, flags=re.S)

    body = re.sub(r"\\eqref\{([^}]*)\}", lambda m: "(" + labels[m.group(1)] + ")", body)
    body = re.sub(r"\\ref\{([^}]*)\}", lambda m: labels[m.group(1)], body)
    body = re.sub(r"\\cite\{([^}]*)\}", lambda m: cite_text(m.group(1), cites), body)

    # bibliografia dal .bbl; il commento "Riferimenti" va sotto il titolo "References"
    refs = "\n\n".join("[%d]~%s" % (i + 1, t) for i, (_, t) in enumerate(bbl_entries(bbl)))
    m = re.search(r"((?:\\begin\{CMT\w+\}\s*\\textbf\{Riferimenti\.\}"
                  r"(?:(?!\\begin\{CMT).)*?\\end\{CMT\w+\}\s*)?)"
                  r"\\bibliographystyle\{[^}]*\}\s*\\bibliography\{[^}]*\}", body, re.S)
    body = body[:m.start()] + "\\section*{References}\n\n" + m.group(1) + "\n\n" + refs + body[m.end():]

    preamble = ("\\documentclass{article}\n"
                "\\newcommand{\\dacompletare}[1]{\\textcolor{red}{#1}}\n"
                "\\begin{document}\n")
    return title, preamble + body + "\n\\end{document}\n"


# --------------------------------------------------------------------------
# documento di riferimento (stili): Times, titoli neri, stile "Da completare"
# --------------------------------------------------------------------------
def make_reference_docx(path):
    default = subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"],
                             capture_output=True, check=True).stdout
    tmp = path.with_suffix(".in.docx")
    tmp.write_bytes(default)
    times = ('<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" '
             'w:eastAsia="Times New Roman" w:cs="Times New Roman" />')
    with zipfile.ZipFile(tmp) as zin, zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/styles.xml":
                s = data.decode("utf-8")
                s = re.sub(r"<w:rFonts [^>]*/>", times, s)
                s = re.sub(r'(<w:rPrDefault>.*?)<w:sz w:val="24" />\s*<w:szCs w:val="24" />',
                           r'\1<w:sz w:val="22" /><w:szCs w:val="22" />', s, flags=re.S)

                def black(m):
                    return re.sub(r"<w:color [^>]*/>", '<w:color w:val="000000" />', m.group(0))

                s = re.sub(r'<w:style [^>]*w:styleId="(Heading\d|Title|Heading\dChar|TitleChar)".*?</w:style>',
                           black, s, flags=re.S)
                s = re.sub(r'(w:styleId="Title".*?)<w:sz w:val="56" />\s*<w:szCs w:val="56" />',
                           r'\1<w:sz w:val="36" /><w:szCs w:val="36" />', s, flags=re.S)
                s = s.replace("</w:styles>",
                              '<w:style w:type="character" w:customStyle="1" w:styleId="DaCompletare">'
                              '<w:name w:val="Da completare" /><w:rPr><w:b /><w:color w:val="C00000" />'
                              "</w:rPr></w:style></w:styles>")
                data = s.encode("utf-8")
            zout.writestr(item, data)
    tmp.unlink()


def declare_png(docx):
    """pandoc dichiara le PNG una per una (Override); aggiunge il Default per estensione."""
    tmp = docx.with_suffix(".tmp")
    with zipfile.ZipFile(docx) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "[Content_Types].xml" and b'Extension="png"' not in data:
                data = re.sub(rb"(<Types[^>]*>)", rb'\1<Default Extension="png" ContentType="image/png" />',
                              data, count=1)
            zout.writestr(item, data)
    tmp.replace(docx)


# --------------------------------------------------------------------------
def main():
    for tool in ("pandoc", "tectonic", "pdftoppm"):
        if not shutil.which(tool):
            sys.exit("manca %s (brew install %s)" % (tool, tool))
    OUT.mkdir(exist_ok=True)
    base = OUT / "_base (non modificare)"
    base.mkdir(exist_ok=True)
    for name, _ in PAPERS:                 # non sovrascrivere il lavoro fatto in Word
        docx, orig = OUT / (name + ".docx"), base / (name + ".docx")
        if docx.exists() and (not orig.exists() or docx.read_bytes() != orig.read_bytes()):
            sys.exit("%s è stato modificato in Word: spostalo o rinominalo prima di rigenerare."
                     % docx.relative_to(ROOT))
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        ref = td / "reference.docx"
        make_reference_docx(ref)
        for name, tex_path in PAPERS:
            build = td / name.replace(" ", "_")
            build.mkdir()
            labels, cites, bbl = compile_paper(tex_path, build)
            figdir = build / "figures"
            stem = "new" if "Novembre" in name else "old"
            title, pre = preprocess(tex_path.read_text(), labels, cites, bbl, figdir, build, stem)
            (build / "for_pandoc.tex").write_text(pre)
            docx = OUT / (name + ".docx")
            subprocess.run(["pandoc", "for_pandoc.tex", "-f", "latex", "-t", "docx",
                            "--reference-doc", str(ref), "--lua-filter", str(LUA),
                            "--resource-path", str(figdir),
                            "-M", "papertitle=" + title,
                            "-M", "paperkind=" + stem,
                            "-o", str(docx)], cwd=build, check=True)
            declare_png(docx)
            shutil.copy2(docx, base / docx.name)
            mappa = {
                "sorgente": str(tex_path.relative_to(ROOT)),
                "nota": "Numeri del PDF compilato -> etichette e chiavi del .tex, per riportare su LaTeX.",
                "etichette": labels,
                "citazioni": {str(v): k for k, v in sorted(cites.items(), key=lambda kv: kv[1])},
            }
            (OUT / ("mappa_" + stem + ".json")).write_text(json.dumps(mappa, indent=1, ensure_ascii=False))
            print("scritto", docx.relative_to(ROOT))


if __name__ == "__main__":
    main()
