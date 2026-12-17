import docx
import re

doc = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx')

print("=== SCANNING IN-TEXT CITATIONS ===")
for i, p in enumerate(doc.paragraphs):
    matches = re.findall(r'\([^)]*\d{4}[^)]*\)', p.text)
    if matches:
        print(f"P{i}: {matches}")
        print(f"   Text: {p.text}\n")

