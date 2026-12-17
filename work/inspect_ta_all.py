import docx, sys

doc_ta = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Normalisasi_Titip_Absen_Civic_Integrity.docx')
out = []
for i, p in enumerate(doc_ta.paragraphs):
    out.append(f'{i}: [{p.alignment}] style={p.style.name} text={p.text[:50]}')

sys.stdout.buffer.write('\n'.join(out).encode('utf-8'))

