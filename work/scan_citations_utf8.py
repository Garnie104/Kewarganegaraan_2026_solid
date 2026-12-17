import docx
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
doc = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx')

print("=== SCANNING ALL IN-TEXT CITATIONS & STATUTORY REFERENCES ===")
for i, p in enumerate(doc.paragraphs):
    if i >= 6: # skip cover
        matches = re.findall(r'\([^)]*\)', p.text)
        statutes = re.findall(r'(?:UU|Undang-Undang|Permen|Peraturan|KPK|ICW|Mardiasmo|Kaelan|IAI|ISAK)[^,\.\(\)]*', p.text)
        if matches or statutes:
            print(f"P{i}:")
            print(f"   Matches: {matches}")
            print(f"   Statutes/Names: {statutes}")
            print(f"   Text: {p.text}\n")

