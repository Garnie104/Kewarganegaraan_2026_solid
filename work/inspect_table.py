import docx
import sys

doc = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx')
print(f'Total tables: {len(doc.tables)}')
for t_idx, t in enumerate(doc.tables):
    print(f'Table {t_idx} alignment: {t.alignment}')
    for r_idx, row in enumerate(t.rows):
        cells_info = []
        for c_idx, cell in enumerate(row.cells):
            tcPr = cell._tc.get_or_add_tcPr()
            shd = tcPr.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}shd')
            shd_val = shd.attrib.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}fill') if shd is not None else None
            p_align = cell.paragraphs[0].alignment if cell.paragraphs else None
            text = cell.text.strip().replace('\n', ' ')
            cells_info.append(f'C{c_idx}[w={cell.width}, align={p_align}, fill={shd_val}]: {text}')
        print(f'Row {r_idx}: ' + ' | '.join(cells_info))

