from docx import Document

doc = Document('spec.docx')

def align_name(v):
    return {None:'None',0:'LEFT',1:'CENTER',2:'RIGHT',3:'JUSTIFY',4:'DISTRIBUTE'}.get(v,str(v))

for i,p in enumerate(doc.paragraphs[:80],1):
    style = p.style.name if p.style else ''
    ind = p.paragraph_format.first_line_indent
    ind_pt = f"{ind.pt:.1f}pt" if ind else 'None'
    print(f"{i:03d} | {style:14} | align={align_name(p.alignment):8} | indent={ind_pt}")
