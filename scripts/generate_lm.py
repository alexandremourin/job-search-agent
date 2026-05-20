#!/usr/bin/env python3
"""
generate_lm.py - Generate a consulting cover letter as .docx (ATS-compatible)
Usage: python3 generate_lm.py input.json output.docx

Input JSON schema:
{
  "sender": {
    "name": "Jane Doe",
    "details": ["+33 6 00 00 00 00", "jane.doe@example.com", "Paris"]
  },
  "recipient": {
    "name": "Recruiting Team",
    "details": ["Example Company", "Paris"]
  },
  "date": "17 April 2026",
  "subject": "Application — Junior Consultant",
  "body": [
    "Paragraphe 1...",
    "Paragraphe 2...",
    "Paragraphe 3...",
    "Formule de politesse."
  ]
}
"""

import json
import sys
from docx import Document
from docx.shared import Pt, Twips
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _font(run, size_pt, bold=False, italic=False, underline=False):
    run.font.name = 'Arial'
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.underline = underline


def _spacing(para, before=0, after=0):
    pPr = para._p.get_or_add_pPr()
    spc = pPr.find(qn('w:spacing'))
    if spc is None:
        spc = OxmlElement('w:spacing')
        pPr.append(spc)
    spc.set(qn('w:before'), str(before))
    spc.set(qn('w:after'), str(after))
    spc.set(qn('w:beforeAutospacing'), '0')
    spc.set(qn('w:afterAutospacing'), '0')


def _right_tab(para, pos_dxa):
    pPr = para._p.get_or_add_pPr()
    tabs_el = pPr.find(qn('w:tabs'))
    if tabs_el is None:
        tabs_el = OxmlElement('w:tabs')
        pPr.append(tabs_el)
    tab = OxmlElement('w:tab')
    tab.set(qn('w:val'), 'right')
    tab.set(qn('w:pos'), str(pos_dxa))
    tabs_el.append(tab)


# ---------------------------------------------------------------------------
# Main generator
# ---------------------------------------------------------------------------

def generate_lm(data, output_path):
    doc = Document()

    # --- Page layout: A4, 1134 DXA margins (~2 cm) ---
    sec = doc.sections[0]
    sec.page_width  = Twips(11906)
    sec.page_height = Twips(16838)
    sec.top_margin    = Twips(1134)
    sec.bottom_margin = Twips(1134)
    sec.left_margin   = Twips(1134)
    sec.right_margin  = Twips(1134)

    content_w = 11906 - 1134 - 1134  # 9638 DXA

    normal = doc.styles['Normal']
    normal.font.name = 'Arial'
    normal.font.size = Pt(10)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after  = Pt(0)

    # --- Sender block (top left) + Date (top right, same first line) ---
    # First line: name left / date right
    p = doc.add_paragraph()
    _spacing(p, before=0, after=80)
    _right_tab(p, content_w)
    _font(p.add_run(data['sender']['name']), 9, bold=True)
    p.add_run('\t')
    _font(p.add_run(data.get('date_header', f"Paris, le {data['date']}")), 10)

    for line in data['sender']['details']:
        p = doc.add_paragraph()
        _spacing(p, before=0, after=80)
        _font(p.add_run(line), 9)

    # Spacer
    p = doc.add_paragraph()
    _spacing(p, before=0, after=400)

    # --- Recipient block ---
    if data['recipient'].get('name'):
        p = doc.add_paragraph()
        _spacing(p, before=0, after=80)
        _font(p.add_run(data['recipient']['name']), 9)

    for line in data['recipient'].get('details', []):
        p = doc.add_paragraph()
        _spacing(p, before=0, after=80)
        _font(p.add_run(line), 9)

    # Spacer after recipient
    p = doc.add_paragraph()
    _spacing(p, before=0, after=400)

    # --- Objet ---
    p = doc.add_paragraph()
    _spacing(p, before=0, after=400)
    r1 = p.add_run(data.get('subject_label', 'Objet\u00a0: '))
    _font(r1, 10, bold=True)
    r2 = p.add_run(data['subject'])
    _font(r2, 10, bold=True, underline=True)

    # --- Salutation ---
    p = doc.add_paragraph()
    _spacing(p, before=0, after=200)
    _font(p.add_run(data.get('salutation', 'Madame, Monsieur,')), 10)

    # --- Body paragraphs ---
    for para_text in data['body']:
        p = doc.add_paragraph()
        _spacing(p, before=0, after=200)
        _font(p.add_run(para_text), 10)

    # --- Signature space ---
    p = doc.add_paragraph()
    _spacing(p, before=0, after=200)

    p = doc.add_paragraph()
    _spacing(p, before=0, after=0)
    _font(p.add_run(data['sender']['name']), 10, bold=True)

    doc.save(output_path)
    print(f'LM saved: {output_path}')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('Usage: python3 generate_lm.py input.json output.docx')
        sys.exit(1)
    with open(sys.argv[1], encoding='utf-8') as f:
        data = json.load(f)
    generate_lm(data, sys.argv[2])
