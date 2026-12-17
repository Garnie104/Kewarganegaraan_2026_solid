import docx

doc = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx')
for i in range(25, 34):
    print(f'P{i}: {doc.paragraphs[i].text}')

