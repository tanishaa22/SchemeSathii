# ==============================================================================
# SchemeSaathi: 50-Page Master of Computer Applications (MCA) Project Report
# Birla Institute of Technology, Mesra, Ranchi - 835215
# Course: CA550 Small Industrial Training / Small Project / MOOC
# Student: Tanisha Agarwala (Roll No: MCA/10026/25)
# Supervisor: Dr. Amritanjali, Assistant Professor, Dept. of CSE
# ==============================================================================

import os
import sys
import subprocess
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Set inner margins (padding) for a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    """Set background color of a cell."""
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    """Set borders of a cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    borders = {'top': top, 'bottom': bottom, 'left': left, 'right': right}
    for b_name, b_val in borders.items():
        if b_val:
            node = OxmlElement(f'w:{b_name}')
            node.set(qn('w:val'), b_val.get('val', 'single'))
            node.set(qn('w:sz'), str(b_val.get('sz', 4)))
            node.set(qn('w:space'), '0')
            node.set(qn('w:color'), b_val.get('color', 'CCCCCC'))
            tcBorders.append(node)
    tcPr.append(tcBorders)

class ReportBuilder:
    def __init__(self):
        self.doc = docx.Document()
        self.setup_page_geometry()
        self.setup_styles()

    def setup_page_geometry(self):
        # A4: 8.27 x 11.69 inches, Margins: 2.54 cm (1 inch)
        for section in self.doc.sections:
            section.page_width = Inches(8.27)
            section.page_height = Inches(11.69)
            section.top_margin = Inches(1.0)
            section.bottom_margin = Inches(1.0)
            section.left_margin = Inches(1.0)
            section.right_margin = Inches(1.0)

    def setup_styles(self):
        styles = self.doc.styles
        normal_style = styles['Normal']
        normal_style.font.name = 'Times New Roman'
        normal_style.font.size = Pt(12)
        normal_style.font.color.rgb = RGBColor(0, 0, 0)
        normal_style.paragraph_format.line_spacing = 1.5
        normal_style.paragraph_format.space_after = Pt(6)
        normal_style.paragraph_format.space_before = Pt(0)
        normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def add_p(self, text, bold_prefix=None, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, space_before=0, italic=False):
        p = self.doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.space_before = Pt(space_before)
        if bold_prefix:
            r_bold = p.add_run(bold_prefix)
            r_bold.font.name = 'Times New Roman'
            r_bold.font.size = Pt(12)
            r_bold.font.bold = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        r.font.italic = italic
        return p

    def add_bullet(self, text, bold_prefix=None):
        p = self.doc.add_paragraph(style='List Bullet')
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.space_before = Pt(0)
        if bold_prefix:
            r_bold = p.add_run(bold_prefix)
            r_bold.font.name = 'Times New Roman'
            r_bold.font.size = Pt(12)
            r_bold.font.bold = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        return p

    def add_chapter_heading(self, chapter_num, chapter_title):
        self.doc.add_page_break()
        p1 = self.doc.add_paragraph()
        p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p1.paragraph_format.space_before = Pt(28)
        p1.paragraph_format.space_after = Pt(6)
        r1 = p1.add_run(f"CHAPTER {chapter_num}")
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(16)
        r1.font.bold = True

        p2 = self.doc.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.space_before = Pt(0)
        p2.paragraph_format.space_after = Pt(18)
        r2 = p2.add_run(chapter_title.upper())
        r2.font.name = 'Times New Roman'
        r2.font.size = Pt(16)
        r2.font.bold = True

    def add_heading2(self, text):
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(14)
        r.font.bold = True
        return p

    def add_heading3(self, text):
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        r.font.bold = True
        return p

    def add_figure(self, image_path, caption, width=Inches(5.4)):
        if os.path.exists(image_path):
            p_img = self.doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(12)
            p_img.paragraph_format.space_after = Pt(4)
            p_img.paragraph_format.keep_with_next = True
            run_img = p_img.add_run()
            run_img.add_picture(image_path, width=width)

            p_cap = self.doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(0)
            p_cap.paragraph_format.space_after = Pt(12)
            r_cap = p_cap.add_run(caption)
            r_cap.font.name = 'Times New Roman'
            r_cap.font.size = Pt(11)
            r_cap.font.bold = True
            r_cap.font.italic = True
        else:
            p_cap = self.doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r_cap = p_cap.add_run(f"[{caption} - Image not found]")
            r_cap.font.name = 'Times New Roman'
            r_cap.font.size = Pt(11)

    def add_table(self, title, headers, data, col_widths=None):
        p_t = self.doc.add_paragraph()
        p_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_t.paragraph_format.space_before = Pt(12)
        p_t.paragraph_format.space_after = Pt(4)
        p_t.paragraph_format.keep_with_next = True
        r_t = p_t.add_run(title)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(11)
        r_t.font.bold = True

        table = self.doc.add_table(rows=len(data) + 1, cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False

        # Header row
        hdr_cells = table.rows[0].cells
        for idx, text in enumerate(headers):
            hdr_cells[idx].text = text
            set_cell_shading(hdr_cells[idx], "1A365D")
            set_cell_margins(hdr_cells[idx], top=120, bottom=120, left=150, right=150)
            set_cell_borders(hdr_cells[idx],
                             top={'val': 'single', 'sz': 8, 'color': '0F2338'},
                             bottom={'val': 'single', 'sz': 8, 'color': '0F2338'},
                             left={'val': 'single', 'sz': 4, 'color': 'D0D7DE'},
                             right={'val': 'single', 'sz': 4, 'color': 'D0D7DE'})
            for p in hdr_cells[idx].paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.line_spacing = 1.15
                p.paragraph_format.space_after = Pt(0)
                for r in p.runs:
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(10)
                    r.font.bold = True
                    r.font.color.rgb = RGBColor(255, 255, 255)

        # Data rows
        for row_idx, row_data in enumerate(data):
            row_cells = table.rows[row_idx + 1].cells
            shading = "F7FAFC" if row_idx % 2 == 1 else "FFFFFF"
            for col_idx, text in enumerate(row_data):
                row_cells[col_idx].text = str(text)
                set_cell_shading(row_cells[col_idx], shading)
                set_cell_margins(row_cells[col_idx], top=80, bottom=80, left=120, right=120)
                set_cell_borders(row_cells[col_idx],
                                 top={'val': 'single', 'sz': 4, 'color': 'E2E8F0'},
                                 bottom={'val': 'single', 'sz': 4, 'color': 'E2E8F0'},
                                 left={'val': 'single', 'sz': 4, 'color': 'E2E8F0'},
                                 right={'val': 'single', 'sz': 4, 'color': 'E2E8F0'})
                for p in row_cells[col_idx].paragraphs:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT if col_idx > 0 else WD_ALIGN_PARAGRAPH.CENTER
                    p.paragraph_format.line_spacing = 1.15
                    p.paragraph_format.space_after = Pt(0)
                    for r in p.runs:
                        r.font.name = 'Times New Roman'
                        r.font.size = Pt(9.5)

        if col_widths:
            for row in table.rows:
                for idx, width in enumerate(col_widths):
                    row.cells[idx].width = Inches(width)

        p_after = self.doc.add_paragraph()
        p_after.paragraph_format.space_before = Pt(0)
        p_after.paragraph_format.space_after = Pt(6)

    def add_equation_box(self, eq_num, formula_text, description_text=""):
        table = self.doc.add_table(rows=1, cols=2)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        table.rows[0].cells[0].width = Inches(5.4)
        table.rows[0].cells[1].width = Inches(0.8)

        cell_eq = table.rows[0].cells[0]
        set_cell_margins(cell_eq, top=80, bottom=80, left=100, right=100)
        set_cell_shading(cell_eq, "F8FAFC")
        set_cell_borders(cell_eq, left={'val': 'single', 'sz': 12, 'color': '2B6CB0'})
        p_eq = cell_eq.paragraphs[0]
        p_eq.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_eq = p_eq.add_run(formula_text)
        r_eq.font.name = 'Times New Roman'
        r_eq.font.size = Pt(11)
        r_eq.font.bold = True
        r_eq.font.italic = True

        cell_num = table.rows[0].cells[1]
        set_cell_margins(cell_num, top=80, bottom=80, left=100, right=100)
        set_cell_shading(cell_num, "F8FAFC")
        p_num = cell_num.paragraphs[0]
        p_num.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_num = p_num.add_run(f"({eq_num})")
        r_num.font.name = 'Times New Roman'
        r_num.font.size = Pt(11)
        r_num.font.bold = True

        if description_text:
            self.add_p(description_text, italic=True, space_after=6)

    def add_algorithm(self, title, steps):
        p_t = self.doc.add_paragraph()
        p_t.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_t.paragraph_format.space_before = Pt(10)
        p_t.paragraph_format.space_after = Pt(2)
        p_t.paragraph_format.keep_with_next = True
        r_t = p_t.add_run(title)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(11)
        r_t.font.bold = True

        table = self.doc.add_table(rows=len(steps) + 1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        table.rows[0].cells[0].width = Inches(6.2)

        hdr_cell = table.rows[0].cells[0]
        hdr_cell.text = "Algorithm Specification & Pseudocode Sequence"
        set_cell_shading(hdr_cell, "2D3748")
        set_cell_margins(hdr_cell, top=80, bottom=80, left=120, right=120)
        p = hdr_cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r in p.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(10)
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)

        for idx, step_text in enumerate(steps):
            cell = table.rows[idx + 1].cells[0]
            cell.width = Inches(6.2)
            cell.text = f"{idx + 1:02d}.  {step_text}"
            set_cell_shading(cell, "F7FAFC" if idx % 2 == 1 else "FFFFFF")
            set_cell_margins(cell, top=50, bottom=50, left=120, right=120)
            set_cell_borders(cell,
                             top={'val': 'single', 'sz': 4, 'color': 'E2E8F0'},
                             bottom={'val': 'single', 'sz': 4, 'color': 'E2E8F0'},
                             left={'val': 'single', 'sz': 8, 'color': '4A5568'},
                             right={'val': 'single', 'sz': 4, 'color': 'E2E8F0'})
            p_step = cell.paragraphs[0]
            p_step.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p_step.paragraph_format.line_spacing = 1.15
            p_step.paragraph_format.space_after = Pt(0)
            for r in p_step.runs:
                r.font.name = 'Courier New' if ('=' in step_text or '(' in step_text or '[' in step_text) else 'Times New Roman'
                r.font.size = Pt(9.0)

        p_after = self.doc.add_paragraph()
        p_after.paragraph_format.space_after = Pt(6)

def generate_full_report():
    print("Initializing SchemeSaathi 50-Page Project Report Builder...")
    builder = ReportBuilder()

    # Import and add modules
    from report_frontmatter import add_front_matter
    from report_chapter1_2 import add_chapter1_and_2
    from report_chapter3 import add_chapter3
    from report_chapter4_5 import add_chapter4_and_5_and_refs
    from report_appendix import add_appendix

    print("Adding Front Matter (Title, Approval, Declaration, Certificate, Abstract, Ack, TOC, LOF, LOT, LOA)...")
    add_front_matter(builder)

    print("Adding Chapter 1: Introduction and Chapter 2: Literature Review...")
    add_chapter1_and_2(builder)

    print("Adding Chapter 3: Methodology and System Architecture...")
    add_chapter3(builder)

    print("Adding Chapter 4: Experimental Results, Chapter 5: Conclusion & References...")
    add_chapter4_and_5_and_refs(builder)

    print("Adding Appendix A: Artifacts, Code Listings, Benchmark Logs & Catalog...")
    add_appendix(builder)

    docx_path = r"c:\Users\TANISHA AGARWALA\Desktop\minor projrct mca\SchemeSaathi_BIT_Mesra_Minor_Project_Report.docx"
    pdf_path = r"c:\Users\TANISHA AGARWALA\Desktop\minor projrct mca\SchemeSaathi_BIT_Mesra_Minor_Project_Report.pdf"

    builder.doc.save(docx_path)
    print(f"Report DOCX successfully generated at:\n  {docx_path}")

    # Convert to PDF via Word COM
    print("Initiating Microsoft Word COM for high-definition PDF export...")
    ps_cmd = f"""
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $doc = $word.Documents.Open('{docx_path}')
    $pages = $doc.ComputeStatistics(2)
    Write-Host "Total Rendered Page Count: $pages"
    $doc.ExportAsFixedFormat('{pdf_path}', 17)
    $doc.Close($false)
    $word.Quit()
    Write-Host "PDF Export Complete: {pdf_path}"
    """
    res = subprocess.run(["powershell", "-Command", ps_cmd], capture_output=True, text=True)
    print("PowerShell Output:\n", res.stdout)
    if res.stderr:
        print("PowerShell Error:\n", res.stderr)

if __name__ == "__main__":
    generate_full_report()
