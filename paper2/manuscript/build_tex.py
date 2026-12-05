"""Build paper2-manuscript.tex from paper2-manuscript.md, word for word.

Rules:
- Keep the md as the single source of truth. The tex must match it exactly
  where they overlap: same sentences, same numbers, same order.
- Escape LaTeX specials in prose (_, %, &, #, $). Bare URLs become \\url{}.
- ## becomes \\section*{}, ### becomes \\subsection*{}.
- Numbered list items stay as "1. text" paragraphs, matching the md.
- The three figure legends get a figure environment after the legend text.
- The preamble and author block mirror paper 1 (final-plos-one.tex, master).
"""
import re
import sys

MD = "/home/hatch/workspace/mtor-paper/manuscript/paper2-manuscript.md"
TEX = "/home/hatch/workspace/mtor-paper/manuscript/paper2-manuscript.tex"

FIGS = {
    "Figure 1": ("../figures/fig1-mtor-trajectories.pdf",
                 "fig1-mtor-trajectories.png"),
    "Figure 2": ("../figures/fig2-transport.pdf",
                 "fig2-transport.png"),
    "Figure S1": ("../figures/figS1-xiao-phospho.pdf",
                  "figS1-xiao-phospho.png"),
}

PREAMBLE = r"""\documentclass[11pt]{article}

\usepackage[letterpaper,margin=2.0cm]{geometry}

\usepackage{graphicx}

\usepackage{booktabs}

\usepackage{longtable}

\usepackage{array}

\usepackage{hyperref}

\usepackage{xurl}

\usepackage{caption}

\captionsetup{font=small}

\begin{document}

"""

URL_RE = re.compile(r"(https?://[^\s\),]+)")

def esc(text):
    # protect URLs first; a trailing period belongs to the sentence, not the URL
    parts = URL_RE.split(text)
    out = []
    for i, p in enumerate(parts):
        if i % 2 == 1:
            if p.endswith("."):
                out.append("\\url{" + p[:-1] + "}.")
            else:
                out.append("\\url{" + p + "}")
        else:
            p = p.replace("\\", "\\textbackslash{}")
            p = p.replace("_", "\\_")
            p = p.replace("%", "\\%")
            p = p.replace("&", "\\&")
            p = p.replace("#", "\\#")
            p = p.replace("$", "\\$")
            out.append(p)
    return "".join(out)

lines = open(MD).read().split("\n")
# The md title/author block (lines up to the first "## Abstract") is the
# source of truth for the tex title block too. Never hardcode the title
# here: an earlier version did, and the tex kept the old title after the
# md title changed. Parse "# <title>" plus the author lines below it.
start = next(i for i, l in enumerate(lines) if l.startswith("## Abstract"))
header = [l for l in lines[:start] if l.strip()]
assert header[0].startswith("# "), header[0]
title = header[0][2:].strip()
author_lines = header[1:]
tex = [PREAMBLE]
tex.append("{\\Large\\bfseries %s\\par}\\vspace{12pt}\n" % esc(title))
for al in author_lines:
    tex.append(esc(al) + "\n")
tex.append("")
body = lines[start:]
current_fig = None
for line in body:
    if line.startswith("## "):
        tex.append("\\section*{%s}\n" % esc(line[3:].strip()))
        current_fig = None
    elif line.startswith("### "):
        head = line[4:].strip()
        tex.append("\\subsection*{%s}\n" % esc(head))
        m = re.match(r"(Figure (?:1|2|S1))\.", head)
        current_fig = m.group(1) if m else None
    elif line.strip() == "":
        tex.append("")
    else:
        tex.append(esc(line))
        if current_fig and line.strip() and not line.startswith("###"):
            pass
    # after a legend paragraph block ends, insert the figure env before the next heading
    if current_fig and line.strip() == "" and tex[-2].strip() not in ("",):
        pass

# Insert figure environments: find each legend subsection and append the env
# after its last paragraph (before the next \section or \subsection).
out = []
i = 0
pending_fig = None
while i < len(tex):
    line = tex[i]
    is_heading = line.startswith(("\\section", "\\subsection"))
    if is_heading and pending_fig:
        pdf, png = FIGS[pending_fig]
        out.append("\\begin{figure}[h]\n\\centering\n\\includegraphics[width=\\textwidth]{%s}\n\\end{figure}\n" % pdf)
        pending_fig = None
    out.append(line)
    m = re.match(r"\\subsection\*\{Figure (1|2|S1)\.", line)
    if m:
        pending_fig = "Figure " + m.group(1)
    i += 1
if pending_fig:
    pdf, png = FIGS[pending_fig]
    out.append("\\begin{figure}[h]\n\\centering\n\\includegraphics[width=\\textwidth]{%s}\n\\end{figure}\n" % pdf)

text = "\n".join(out)
if not text.endswith("\n"):
    text += "\n"
text += "\n\\end{document}\n"
open(TEX, "w").write(text)
print("wrote", TEX, len(text), "chars")
