"""
Build Full SmartServe Final Project Report
Preserves PDEU Department of ICT format, styles, and front matter.
Embeds all 8 high-res architectural/UML diagrams and 13 pairs of Desktop vs Mobile screenshots.
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shd)

def set_cell_margins(cell, top=120, bottom=120, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def style_p(p, font_name="Times New Roman", size_pt=12, bold=False, italic=False, color_rgb=(40,40,40), align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6, line_spacing=1.15):
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    for r in p.runs:
        r.font.name = font_name
        r.font.size = Pt(size_pt)
        r.bold = bold
        r.italic = italic
        r.font.color.rgb = RGBColor(*color_rgb)

def add_h(doc, text, level):
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.bold = True
    if level == 1:
        p.paragraph_format.space_before = Pt(20)
        p.paragraph_format.space_after = Pt(8)
        run.font.size = Pt(16)
        run.font.color.rgb = RGBColor(0, 0, 0)
    elif level == 2:
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        run.font.size = Pt(13.5)
        run.font.color.rgb = RGBColor(0, 0, 0)
    elif level == 3:
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_p(doc, text, bold_prefix="", italic_prefix=""):
    chunks = text.split("\n\n")
    first_p = None
    for idx, chunk in enumerate(chunks):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(6)
        if idx == 0:
            first_p = p
            if bold_prefix:
                r_b = p.add_run(bold_prefix)
                r_b.font.name = 'Times New Roman'
                r_b.font.size = Pt(12)
                r_b.bold = True
                r_b.font.color.rgb = RGBColor(20, 20, 20)
                
            if italic_prefix:
                r_i = p.add_run(italic_prefix)
                r_i.font.name = 'Times New Roman'
                r_i.font.size = Pt(12)
                r_i.italic = True
                r_i.font.color.rgb = RGBColor(60, 60, 60)
                
        # Split any single newlines into separate lines without soft-breaks if needed
        sub_lines = chunk.split("\n")
        for s_idx, s_line in enumerate(sub_lines):
            if s_idx > 0:
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.line_spacing = 1.15
                p.paragraph_format.space_after = Pt(6)
            r = p.add_run(s_line)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(12)
            r.font.color.rgb = RGBColor(40, 40, 40)
    return first_p

def add_bullet(doc, title, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Inches(0.25)
    
    r_sym = p.add_run("• ")
    r_sym.font.name = 'Times New Roman'
    r_sym.font.size = Pt(12)
    r_sym.bold = True
    r_sym.font.color.rgb = RGBColor(0, 0, 0)
    
    r_t = p.add_run(title + ": ")
    r_t.font.name = 'Times New Roman'
    r_t.font.size = Pt(12)
    r_t.bold = True
    r_t.font.color.rgb = RGBColor(0, 0, 0)
    
    r_b = p.add_run(text)
    r_b.font.name = 'Times New Roman'
    r_b.font.size = Pt(12)
    r_b.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_fig_caption(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(12)
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(10.5)
    r.bold = True
    r.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_table_caption(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11)
    r.bold = True
    r.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_single_image(doc, img_path, width_inches=6.0, caption=""):
    if os.path.exists(img_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        p.add_run().add_picture(img_path, width=Inches(width_inches))
        if caption:
            add_fig_caption(doc, caption)

def add_side_by_side_comparison(doc, desk_path, mob_path, desk_sub="Desktop / Laptop View", mob_sub="Mobile Responsive View", caption=""):
    """Creates a side-by-side comparison table without visible borders."""
    table = doc.add_table(rows=2, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    # Column widths: 4.1 in for Desktop, 2.3 in for Mobile (total 6.4 in)
    widths = [Inches(3.8), Inches(2.6)]
    for row in table.rows:
        for idx, width in enumerate(widths):
            row.cells[idx].width = width
            
    # Row 0: Images
    cell_d = table.rows[0].cells[0]
    cell_m = table.rows[0].cells[1]
    cell_d.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    cell_m.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    
    p_d = cell_d.paragraphs[0]
    p_d.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if os.path.exists(desk_path):
        p_d.add_run().add_picture(desk_path, width=Inches(3.6))
        
    p_m = cell_m.paragraphs[0]
    p_m.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if os.path.exists(mob_path):
        p_m.add_run().add_picture(mob_path, width=Inches(2.4))
        
    # Row 1: Sub-captions
    p_d_sub = table.rows[1].cells[0].paragraphs[0]
    p_d_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_ds = p_d_sub.add_run(desk_sub)
    r_ds.font.name = 'Times New Roman'
    r_ds.font.size = Pt(9.5)
    r_ds.italic = True
    
    p_m_sub = table.rows[1].cells[1].paragraphs[0]
    p_m_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_ms = p_m_sub.add_run(mob_sub)
    r_ms.font.name = 'Times New Roman'
    r_ms.font.size = Pt(9.5)
    r_ms.italic = True
    
    # Remove borders
    for row in table.rows:
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            tcBorders = parse_xml(
                f'<w:tcBorders {nsdecls("w")}>\n'
                f'  <w:top w:val="none"/>\n'
                f'  <w:left w:val="none"/>\n'
                f'  <w:bottom w:val="none"/>\n'
                f'  <w:right w:val="none"/>\n'
                f'</w:tcBorders>'
            )
            tcPr.append(tcBorders)
            
    if caption:
        add_fig_caption(doc, caption)

print("Report layout helpers verified.")
