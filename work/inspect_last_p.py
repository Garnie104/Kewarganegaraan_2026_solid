import docx

doc = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx')
print('Total paragraphs:', len(doc.paragraphs))
for i in range(len(doc.paragraphs)-7, len(doc.paragraphs)):
    p = doc.paragraphs[i]
    has_pb = any('pageBreak' in r._r.xml or 'w:br w:type="page"' in r._r.xml for r in p.runs) or 'w:br w:type="page"' in p._p.xml
    has_img = any('drawing' in r._r.xml for r in p.runs)
    print(f'P{i:02d}: text="{p.text[:35]}" pb={has_pb} img={has_img} pbb={p.paragraph_format.page_break_before}')

