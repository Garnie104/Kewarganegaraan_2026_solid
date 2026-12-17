import docx

doc = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx')
print('Total paragraphs:', len(doc.paragraphs))
for i, p in enumerate(doc.paragraphs):
    for r in p.runs:
        if 'drawing' in r._r.xml:
            print(f'Drawing found in P{i}: text="{p.text}"')

# Also check related parts
for rel in doc.part.related_parts.values():
    if "image" in rel.content_type:
        print(f"Image part: {rel.partname}, size={len(rel.blob)} bytes")

