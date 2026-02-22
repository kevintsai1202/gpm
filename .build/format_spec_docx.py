from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, Cm

doc = Document('spec.docx')

# 頁面邊界
for section in doc.sections:
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(2.5)

for p in doc.paragraphs:
    style = p.style.name if p.style else ''
    pf = p.paragraph_format

    if style == 'Heading 1':
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf.first_line_indent = None
        pf.space_before = Pt(12)
        pf.space_after = Pt(12)
        continue

    if style == 'Heading 2':
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf.first_line_indent = None
        pf.space_before = Pt(10)
        pf.space_after = Pt(8)
        continue

    if style in ('Captioned Figure', 'Image Caption'):
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf.first_line_indent = None
        pf.space_before = Pt(6)
        pf.space_after = Pt(6)
        continue

    if style == 'Source Code':
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.first_line_indent = None
        pf.space_before = Pt(6)
        pf.space_after = Pt(6)
        continue

    # 正文段落：首行縮排 + 左右對齊
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.first_line_indent = Pt(24)
    pf.line_spacing = 1.5
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)

doc.save('spec.docx')
print('formatted spec.docx')
