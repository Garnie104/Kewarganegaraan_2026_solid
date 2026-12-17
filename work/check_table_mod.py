import docx

doc = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx')
for i, p in enumerate(doc.paragraphs):
    if 'Tabel 1' in p.text:
        print(f'P{i}: {p.text}')
        print(f'  align: {p.alignment}, sb: {p.paragraph_format.space_before}, sa: {p.paragraph_format.space_after}')
        if i > 0:
            prev = doc.paragraphs[i-1]
            print(f'P{i-1}: {prev.text[:40]}... (sa: {prev.paragraph_format.space_after})')
        if i < len(doc.paragraphs)-1:
            nxt = doc.paragraphs[i+1]
            print(f'P{i+1}: {nxt.text[:40]}... (sb: {nxt.paragraph_format.space_before})')

t = doc.tables[0]
for r_i, r in enumerate(t.rows):
    print(f'Row {r_i} heights: {r.height}')
    for c_i, c in enumerate(r.cells):
        p = c.paragraphs[0]
        print(f'  ({r_i},{c_i}) [w={c.width}] align={p.alignment}, sb={p.paragraph_format.space_before}, sa={p.paragraph_format.space_after}, text={p.text[:30]}')

