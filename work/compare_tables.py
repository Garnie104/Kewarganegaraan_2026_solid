import docx

doc_t = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Normalisasi_Titip_Absen_Civic_Integrity.docx')
doc_o = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx')

print('=== TITIP ABSEN TABLE XML ===')
print(doc_t.tables[0]._tbl.tblPr.xml[:500])

print('=== DONASI ORMAWA TABLE XML ===')
print(doc_o.tables[0]._tbl.tblPr.xml[:500])

print('=== ROW 0 CELLS XML COMPARISON ===')
print('Titip Absen Row 0 Cell 0:', doc_t.tables[0].rows[0].cells[0]._tc.tcPr.xml)
print('Donasi Ormawa Row 0 Cell 0:', doc_o.tables[0].rows[0].cells[0]._tc.tcPr.xml)

