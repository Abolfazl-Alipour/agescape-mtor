"""Build paper2-manuscript.docx and paper2-manuscript.pdf from paper2-manuscript.md.

The md is the single source of truth. The docx and PDF must match it exactly
where they overlap: same sentences, same numbers, same order. The tex file is
built separately by build_tex.py from the same md.

Figures are inserted after each legend subsection, from the PNG files.
"""
import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from fpdf import FPDF

MD = "/home/hatch/workspace/mtor-paper/manuscript/paper2-manuscript.md"
DOCX = "/home/hatch/workspace/mtor-paper/manuscript/paper2-manuscript.docx"
PDF = "/home/hatch/workspace/mtor-paper/manuscript/paper2-manuscript.pdf"
FIGS = {
    "Figure 1": "/home/hatch/workspace/mtor-paper/figures/fig1-mtor-trajectories.png",
    "Figure 2": "/home/hatch/workspace/mtor-paper/figures/fig2-transport.png",
    "Figure S1": "/home/hatch/workspace/mtor-paper/figures/figS1-xiao-phospho.png",
}

lines = open(MD).read().split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("## Abstract"))
body = lines[start:]
title = lines[0].lstrip("# ").strip()

# ---------------- docx ----------------
doc = Document()
style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(11)
doc.add_heading(title, level=0)
for line in lines[1:start]:
    if line.strip():
        doc.add_paragraph(line.strip().replace("**", ""))

pending_fig = None
for line in body:
    if line.startswith("## "):
        if pending_fig:
            doc.add_picture(FIGS[pending_fig], width=Inches(6.5))
            pending_fig = None
        doc.add_heading(line[3:].strip(), level=1)
    elif line.startswith("### "):
        if pending_fig:
            doc.add_picture(FIGS[pending_fig], width=Inches(6.5))
            pending_fig = None
        head = line[4:].strip()
        doc.add_heading(head, level=2)
        m = re.match(r"(Figure (?:1|2|S1))\.", head)
        pending_fig = m.group(1) if m else None
    elif line.strip() == "":
        continue
    else:
        doc.add_paragraph(line.strip())
if pending_fig:
    doc.add_picture(FIGS[pending_fig], width=Inches(6.5))
doc.save(DOCX)
print("wrote", DOCX)

# ---------------- pdf ----------------
class PDFDoc(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font("Helvetica", "I", 8)
            # Title comes from the md, never hardcoded: an earlier version
            # kept the old title in this header after the md title changed.
            self.cell(0, 6, title + " (working draft)", new_x="LMARGIN", new_y="NEXT", align="C")
    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

pdf = PDFDoc(format="Letter")
pdf.alias_nb_pages()
pdf.set_margins(20, 20, 20)
pdf.set_auto_page_break(auto=True, margin=20)
pdf.add_page()
pdf.set_font("Helvetica", "B", 16)
pdf.multi_cell(0, 8, title, new_x="LMARGIN", new_y="NEXT")
pdf.ln(2)
pdf.set_font("Helvetica", "", 11)
for line in lines[1:start]:
    if line.strip():
        pdf.multi_cell(0, 6, line.strip().replace("**", ""), new_x="LMARGIN", new_y="NEXT")
pdf.ln(4)

pending_fig = None
for line in body:
    if line.startswith("## "):
        if pending_fig:
            pdf.image(FIGS[pending_fig], w=170)
            pdf.ln(2)
            pending_fig = None
        pdf.ln(4)
        pdf.set_font("Helvetica", "B", 14)
        pdf.multi_cell(0, 8, line[3:].strip(), new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2)
        pdf.set_font("Helvetica", "", 11)
    elif line.startswith("### "):
        if pending_fig:
            pdf.image(FIGS[pending_fig], w=170)
            pdf.ln(2)
            pending_fig = None
        head = line[4:].strip()
        pdf.ln(3)
        pdf.set_font("Helvetica", "B", 12)
        pdf.multi_cell(0, 7, head, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(1)
        pdf.set_font("Helvetica", "", 11)
        m = re.match(r"(Figure (?:1|2|S1))\.", head)
        pending_fig = m.group(1) if m else None
    elif line.strip() == "":
        continue
    else:
        pdf.multi_cell(0, 6, line.strip(), new_x="LMARGIN", new_y="NEXT")
        pdf.ln(1)
if pending_fig:
    pdf.image(FIGS[pending_fig], w=170)
pdf.output(PDF)
print("wrote", PDF)
