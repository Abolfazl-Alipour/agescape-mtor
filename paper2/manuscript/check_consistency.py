"""Check md vs tex vs pdf vs docx consistency for paper 2.

1. Numbers: every number-like token in the md must appear in the tex,
   the PDF text, and the docx text (same value, allowing LaTeX escaping).
2. Sentences: the set of sentences in the md body must match the set in
   the tex body (after stripping tex commands), ignoring the figure
   environments and the preamble.
3. Structural: section headings identical and in the same order.
"""
import re
import subprocess
from docx import Document

MD = "/home/hatch/workspace/mtor-paper/manuscript/paper2-manuscript.md"
TEX = "/home/hatch/workspace/mtor-paper/manuscript/paper2-manuscript.tex"
PDF = "/home/hatch/workspace/mtor-paper/manuscript/paper2-manuscript.pdf"
DOCX = "/home/hatch/workspace/mtor-paper/manuscript/paper2-manuscript.docx"

md = open(MD).read()
tex = open(TEX).read()
pdf = subprocess.run(["pdftotext", PDF, "-"], capture_output=True, text=True).stdout
docx = "\n".join(p.text for p in Document(DOCX).paragraphs)

# --- 0. title and author block (added Dec 5: the tex builder and the PDF
# header both hardcoded the old title once, and the numbers/sentence
# checks did not catch it because the title has no numbers) ---
title = next(l[2:].strip() for l in md.splitlines() if l.startswith("# "))
print("title:", title)
print("title words:", len(title.split()), "(cap 25)")
def norm(s):
    return re.sub(r"\s+", " ", s)
for name, other in [("tex", tex), ("pdf", pdf), ("docx", docx)]:
    print(f"title in {name}:", norm(title) in norm(other))
author_lines = [l.strip() for l in md.splitlines()[1:md.splitlines().index("## Abstract")] if l.strip()]
for al in author_lines:
    print(f"author line in tex: {al[:50]!r} ->", al in tex)

# --- 1. headings ---
md_heads = re.findall(r"^#{2,3} (.+)$", md, flags=re.M)
tex_heads = re.findall(r"\\(?:sub)?section\*\{(.+)\}", tex)
print("md headings:", len(md_heads), "| tex headings:", len(tex_heads))
mismatch = [(a, b) for a, b in zip(md_heads, tex_heads) if a != b]
print("heading mismatches:", len(mismatch))
for a, b in mismatch[:10]:
    print("  MD :", a)
    print("  TEX:", b)

# --- 2. numbers ---
def numbers(text):
    # numbers with decimals, scientific notation, or thousands separators
    return set(re.findall(r"\d[\d,]*(?:\.\d+)?(?:e-?\d+)?", text))
md_nums = numbers(md)
for name, other in [("tex", tex), ("pdf", pdf), ("docx", docx)]:
    o = numbers(other)
    missing = sorted(n for n in md_nums if n not in o)
    print(f"numbers in md: {len(md_nums)}; missing from {name}: {len(missing)}")
    for n in missing[:20]:
        # show the md context for the first few
        m = re.search(r".{0,60}" + re.escape(n) + r".{0,60}", md)
        print("   ", n, "->", (m.group(0).replace("\n", " ") if m else "?")[:130])

# --- 3. sentences ---
def sents(text):
    text = re.sub(r"\\(section|subsection)\*\{([^}]*)\}", r"\2", text)
    text = re.sub(r"\\begin\{figure\}.*?\\end\{figure\}", " ", text, flags=re.S)
    text = re.sub(r"\\includegraphics\[[^\]]*\]\{[^}]*\}", " ", text)
    text = re.sub(r"\\url\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\[a-zA-Z]+", " ", text)
    text = text.replace("\\_", "_").replace("\\%", "%").replace("\\&", "&")
    text = re.sub(r"\s+", " ", text)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if len(s.strip()) > 30]

md_s = set(sents(md))
tex_s = set(sents(tex))
print("md sentences:", len(md_s), "| tex sentences:", len(tex_s))
only_md = sorted(md_s - tex_s)
only_tex = sorted(tex_s - md_s)
print("in md but not tex:", len(only_md))
for s in only_md[:10]:
    print("  -", s[:160])
print("in tex but not md:", len(only_tex))
for s in only_tex[:10]:
    print("  +", s[:160])
