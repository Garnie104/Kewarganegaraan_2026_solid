import docx

doc = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx')
t = doc.tables[0]
print('=== TBL PR XML ===')
print(t._tbl.tblPr.xml)

print('=== TBL GRID XML ===')
print(t._tbl.tblGrid.xml if t._tbl.tblGrid is not None else 'No tblGrid')

for i, row in enumerate(t.rows):
    trPr = row._tr.trPr
    print(f'Row {i} trPr: {trPr.xml if trPr is not None else "None"}')
    for j, cell in enumerate(row.cells):
        tcPr = cell._tc.tcPr
        print(f'  Cell ({i},{j}) tcPr: {tcPr.xml}')

