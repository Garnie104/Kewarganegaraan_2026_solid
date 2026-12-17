import docx

doc = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx')
p67 = doc.paragraphs[67]
print('P67 xml runs:', len(p67.runs))
for i, r in enumerate(p67.runs):
    print(f'Run {i}: text="{r.text}" has_img={"drawing" in r._r.xml} has_br={"br" in r._r.xml}')

