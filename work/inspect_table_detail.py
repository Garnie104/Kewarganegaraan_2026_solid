import docx

doc = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx')
t = doc.tables[0]

print('=== TABLE INFO ===')
print('Alignment:', t.alignment)
print('Style:', t.style.name if t.style else None)
print('Rows:', len(t.rows), 'Cols:', len(t.columns))

for r_idx, row in enumerate(t.rows):
    print(f'\n--- Row {r_idx} ---')
    for c_idx, cell in enumerate(row.cells):
        tcPr = cell._tc.get_or_add_tcPr()
        borders = tcPr.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}tcBorders')
        shd = tcPr.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}shd')
        border_xml = borders.xml if borders is not None else 'None'
        shd_fill = shd.attrib.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}fill') if shd is not None else 'None'
        p = cell.paragraphs[0]
        runs_info = [(r.text, r.font.name, r.font.size.pt if r.font.size else None, r.font.bold) for r in p.runs]
        print(f'Cell ({r_idx}, {c_idx}): width={cell.width}, fill={shd_fill}, align={p.alignment}, runs={runs_info}')

