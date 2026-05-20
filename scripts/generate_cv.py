#!/usr/bin/env python3
"""
generate_cv.py - Generate a consulting CV as .docx (ATS-compatible)
Usage: python3 generate_cv.py input.json output.docx

Supported JSON keys:
  lang         "fr" (default) or "en"
  name         Full name
  contact      List of contact strings (joined with ·)
  experiences  List of experience objects
  projects     List of project objects (same schema as experiences, optional)
  education    List of education objects
  skills       List of {label, content} objects
  activities   List of activity strings (joined with ·)

Experience / project object schema:
  title, company, location (may be empty), dates, context (optional), bullets
"""

import json
import sys
from docx import Document
from docx.shared import Pt, RGBColor, Twips
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _font(run, size_pt, bold=False, italic=False, color_hex=None):
    run.font.name = 'Arial'
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    if color_hex:
        r = int(color_hex[0:2], 16)
        g = int(color_hex[2:4], 16)
        b = int(color_hex[4:6], 16)
        run.font.color.rgb = RGBColor(r, g, b)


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


def _bottom_border(para):
    pPr = para._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '4')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), '000000')
    pBdr.append(bottom)
    pPr.append(pBdr)


def _add_tab(para, val, pos_dxa):
    pPr = para._p.get_or_add_pPr()
    tabs_el = pPr.find(qn('w:tabs'))
    if tabs_el is None:
        tabs_el = OxmlElement('w:tabs')
        pPr.append(tabs_el)
    tab = OxmlElement('w:tab')
    tab.set(qn('w:val'), val)
    tab.set(qn('w:pos'), str(pos_dxa))
    tabs_el.append(tab)


def _right_tab(para, pos_dxa):
    _add_tab(para, 'right', pos_dxa)


def _indent(para, left_dxa, hanging_dxa):
    pPr = para._p.get_or_add_pPr()
    ind = pPr.find(qn('w:ind'))
    if ind is None:
        ind = OxmlElement('w:ind')
        pPr.append(ind)
    ind.set(qn('w:left'), str(left_dxa))
    ind.set(qn('w:hanging'), str(hanging_dxa))


# ---------------------------------------------------------------------------
# Block builders
# ---------------------------------------------------------------------------

def section_title(doc, title):
    p = doc.add_paragraph()
    _spacing(p, before=100, after=20)
    run = p.add_run(title.upper())
    _font(run, 11, bold=True)
    _bottom_border(p)
    return p


def experience_header(doc, title, company, location, dates, content_width=10106):
    p = doc.add_paragraph()
    _spacing(p, before=100, after=20)
    _right_tab(p, content_width)

    run_t = p.add_run(title + '  |  ')
    _font(run_t, 10, bold=True)

    run_c = p.add_run(company)
    _font(run_c, 10, bold=True, italic=True)

    p.add_run('\t')

    right = f'{location} — {dates}' if location else f'— {dates}'
    run_r = p.add_run(right)
    _font(run_r, 9, color_hex='444444')
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style='Normal')
    _spacing(p, before=20, after=20)
    _indent(p, 360, 180)
    _add_tab(p, 'left', 360)
    r_bul = p.add_run('•\t')
    _font(r_bul, 10)
    r_txt = p.add_run(text)
    _font(r_txt, 10)
    return p


def skills_line(doc, label, content, lang='fr', first=False):
    p = doc.add_paragraph()
    before = 80 if first else 20
    _spacing(p, before=before, after=20)
    sep = ' : ' if lang == 'fr' else ': '
    r1 = p.add_run(label + sep)
    _font(r1, 10, bold=True)
    r2 = p.add_run(content)
    _font(r2, 10)
    return p


def render_experience_block(doc, entry, content_w):
    experience_header(
        doc,
        entry['title'], entry['company'],
        entry['location'], entry['dates'],
        content_w
    )
    if entry.get('context'):
        p = doc.add_paragraph()
        _spacing(p, before=0, after=20)
        _font(p.add_run(entry['context']), 10, italic=True)
    for b in entry.get('bullets', []):
        bullet(doc, b)


# ---------------------------------------------------------------------------
# Section labels per language
# ---------------------------------------------------------------------------

LABELS = {
    'fr': {
        'experiences': 'Expériences professionnelles',
        'projects':    'Projets',
        'education':   'Formation',
        'skills':      'Compétences',
        'activities':  'Activités',
    },
    'en': {
        'experiences': 'Professional Experience',
        'projects':    'Projects',
        'education':   'Education',
        'skills':      'Skills',
        'activities':  'Activities',
    },
}


# ---------------------------------------------------------------------------
# Main generator
# ---------------------------------------------------------------------------

def generate_cv(data, output_path):
    doc = Document()
    lang = data.get('lang', 'fr')
    lbl = LABELS.get(lang, LABELS['fr'])

    # --- Page layout (A4, margins matching original) ---
    sec = doc.sections[0]
    sec.page_width    = Twips(11906)
    sec.page_height   = Twips(16838)
    sec.top_margin    = Twips(720)
    sec.bottom_margin = Twips(720)
    sec.left_margin   = Twips(900)
    sec.right_margin  = Twips(900)

    content_w = 11906 - 900 - 900  # 10106 DXA

    normal = doc.styles['Normal']
    normal.font.name = 'Arial'
    normal.font.size = Pt(10)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after  = Pt(0)

    # --- Header ---
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _spacing(p, before=0, after=40)
    _font(p.add_run(data['name']), 14, bold=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _spacing(p, before=0, after=20)  # 1pt after, matching original
    _font(p.add_run(' · '.join(data['contact'])), 9)

    # --- Experiences ---
    section_title(doc, lbl['experiences'])
    for exp in data['experiences']:
        render_experience_block(doc, exp, content_w)

    # --- Projects (optional) ---
    if data.get('projects'):
        section_title(doc, lbl['projects'])
        for proj in data['projects']:
            render_experience_block(doc, proj, content_w)

    # --- Education ---
    section_title(doc, lbl['education'])
    for edu in data['education']:
        p = doc.add_paragraph()
        _spacing(p, before=100, after=20)
        _font(p.add_run(edu['degree']), 10, bold=True)

        p = doc.add_paragraph()
        _spacing(p, before=0, after=20)
        _font(p.add_run(edu['school']), 9)

        for detail in edu.get('details', []):
            bullet(doc, detail)

    # --- Skills ---
    section_title(doc, lbl['skills'])
    for i, sk in enumerate(data['skills']):
        skills_line(doc, sk['label'], sk['content'], lang=lang, first=(i == 0))

    # --- Activities ---
    if data.get('activities'):
        section_title(doc, lbl['activities'])
        p = doc.add_paragraph()
        _spacing(p, before=20, after=20)
        _font(p.add_run(' · '.join(data['activities'])), 10)

    doc.save(output_path)
    print(f'CV saved: {output_path}')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('Usage: python3 generate_cv.py input.json output.docx')
        sys.exit(1)
    with open(sys.argv[1], encoding='utf-8') as f:
        data = json.load(f)
    generate_cv(data, sys.argv[2])
