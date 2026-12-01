"""lint_tex.py -- controlli statici su un sorgente LaTeX (in assenza di un compilatore).

Uso: python lint_tex.py FILE.tex [references.bib] [figures_dir]

Controlla: graffe bilanciate, \\begin/\\end appaiati, \\ref/\\eqref con \\label,
\\cite con chiave nel .bib, file di \\includegraphics esistenti, caratteri speciali
(&, #, _, ^) fuori dalla modalita' matematica e dagli ambienti tabellari, numero di
em-dash nel testo, parole del corpo (stima delle pagine).
"""

import re
import sys
from pathlib import Path

tex_path = Path(sys.argv[1])
bib_path = Path(sys.argv[2]) if len(sys.argv) > 2 else tex_path.with_name("references.bib")
fig_dir = Path(sys.argv[3]) if len(sys.argv) > 3 else tex_path.parent / "figures"

src = tex_path.read_text(encoding="utf-8")
problems = []


def strip_comments(text):
    out = []
    for line in text.split("\n"):
        res, i = [], 0
        while i < len(line):
            c = line[i]
            if c == "\\" and i + 1 < len(line):
                res.append(line[i:i + 2]); i += 2; continue
            if c == "%":
                break
            res.append(c); i += 1
        out.append("".join(res))
    return "\n".join(out)


body = strip_comments(src)
lines = body.split("\n")

# 1. braces
depth = 0
for ln, line in enumerate(lines, 1):
    i = 0
    while i < len(line):
        c = line[i]
        if c == "\\":
            i += 2; continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth < 0:
                problems.append(f"line {ln}: closing brace without opening"); depth = 0
        i += 1
if depth != 0:
    problems.append(f"unbalanced braces at end of file: depth {depth}")

# 2. environments
stack = []
for ln, line in enumerate(lines, 1):
    for m in re.finditer(r"\\(begin|end)\{([^}]+)\}", line):
        kind, env = m.groups()
        if kind == "begin":
            stack.append((env, ln))
        else:
            if not stack:
                problems.append(f"line {ln}: \\end{{{env}}} without begin")
            else:
                top, l0 = stack.pop()
                if top != env:
                    problems.append(f"line {ln}: \\end{{{env}}} closes \\begin{{{top}}} (line {l0})")
for env, l0 in stack:
    problems.append(f"unclosed \\begin{{{env}}} at line {l0}")

# 3. labels / refs
labels = set(re.findall(r"\\label\{([^}]+)\}", body))
for m in re.finditer(r"\\(?:eq)?ref\{([^}]+)\}", body):
    if m.group(1) not in labels:
        ln = body[:m.start()].count("\n") + 1
        problems.append(f"line {ln}: undefined reference {m.group(1)}")
dup = [l for l in labels if len(re.findall(r"\\label\{" + re.escape(l) + r"\}", body)) > 1]
for d in dup:
    problems.append(f"duplicate label {d}")

# 4. citations
bib = bib_path.read_text(encoding="utf-8") if bib_path.exists() else ""
keys = set(re.findall(r"@\w+\{([^,\s]+),", bib))
cited = []
for m in re.finditer(r"\\cite\{([^}]+)\}", body):
    for k in m.group(1).split(","):
        k = k.strip(); cited.append(k)
        if k not in keys:
            ln = body[:m.start()].count("\n") + 1
            problems.append(f"line {ln}: citation key not in bib: {k}")

# 5. figures
for m in re.finditer(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", body):
    f = m.group(1)
    if not (fig_dir / f).exists() and not (tex_path.parent / f).exists():
        problems.append(f"missing figure file: {f}")

# 6. special characters outside math / tabular / tikz
math_envs = {"equation", "equation*", "align", "align*", "tabular", "tikzpicture", "displaymath"}
in_env = []
for ln, line in enumerate(lines, 1):
    for m in re.finditer(r"\\(begin|end)\{([^}]+)\}", line):
        pass
    # crude per-line scan with math toggling on $
    envs_here = re.findall(r"\\(begin|end)\{([^}]+)\}", line)
    for kind, env in envs_here:
        if env in math_envs:
            if kind == "begin":
                in_env.append(env)
            elif in_env and in_env[-1] == env:
                in_env.pop()
    if in_env and not any(k == "end" and e in math_envs for k, e in envs_here):
        continue
    if re.match(r"\s*\\(newcommand|renewcommand|def)\b", line):
        continue
    line = re.sub(r"\\(cite|label|ref|eqref|includegraphics|bibliography|bibliographystyle|graphicspath|usetikzlibrary|usepackage|url)(\[[^\]]*\])?\{[^}]*\}", " ", line)
    inmath = False
    i = 0
    while i < len(line):
        c = line[i]
        if c == "\\":
            i += 2; continue
        if c == "$":
            inmath = not inmath
        elif not inmath and c in "&#_^":
            ctx = line[max(0, i - 25): i + 15]
            if "\\url" in line or "\\texttt" in line or "\\nota" in line and c == "&":
                pass
            problems.append(f"line {ln}: '{c}' outside math: ...{ctx}...")
        i += 1

# 7. em-dashes, words
text_only = re.sub(r"\\begin\{(tikzpicture|tabular|equation)\}.*?\\end\{\1\}", " ", body, flags=re.S)
emd = [(body[:m.start()].count("\n") + 1) for m in re.finditer(r"(?<!-)---(?!-)", text_only)]
notes = re.findall(r"\\nota\{", body)
main = re.sub(r"\\nota\{(?:[^{}]|\{[^{}]*\})*\}", " ", text_only)
words = len(re.findall(r"[A-Za-z][A-Za-z'\-]*", re.sub(r"\\[a-zA-Z]+", " ", main)))

# 8. characters that pdfLaTeX + inputenc(utf8) + T1 may not accept
allowed = set("àèéìòùÀÈÉÌÒÙçÇ±°–’‘“”äöüÄÖÜßñ")
for ln, line in enumerate(src.split("\n"), 1):
    for ch in line:
        if ord(ch) > 127 and ch not in allowed:
            problems.append(f"line {ln}: non-ASCII char {ch!r} (U+{ord(ch):04X}) may break pdfLaTeX")

print(f"file: {tex_path.name}")
print(f"labels: {len(labels)}  refs ok  | cited keys: {len(set(cited))} / bib keys: {len(keys)}")
print(f"\\nota count: {len(notes)}  | em-dashes (---) in text: {len(emd)}  | approx words (no notes): {words}")
if problems:
    print(f"\n{len(problems)} PROBLEMS:")
    for p in problems:
        print("  -", p)
else:
    print("no structural problems found")
