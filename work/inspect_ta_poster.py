import docx

doc = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Normalisasi_Titip_Absen_Civic_Integrity.docx')
print('Total paragraphs:', len(doc.paragraphs))
for rel in doc.part.related_parts.values():
    if 'image' in rel.content_type:
        print('Image part:', rel.partname, len(rel.blob))
for i in range(len(doc.paragraphs)-5, len(doc.paragraphs)):
    p = doc.paragraphs[i]
    print(f'P{i}: text="{p.text}"')

