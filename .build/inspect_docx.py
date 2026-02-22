from docx import Document

doc = Document('spec.docx')
for i,p in enumerate(doc.paragraphs[:120],1):
    t = p.text.strip().replace('\n',' ')
    if len(t)>50:
        t=t[:50]+'...'
    print(f"{i:03d} | {p.style.name} | {t}")
