import pypdf
import sys
sys.stdout.reconfigure(encoding='utf-8')

reader = pypdf.PdfReader('dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.pdf')
print('Page count:', len(reader.pages))
for i, page in enumerate(reader.pages):
    lines = [l.strip() for l in page.extract_text().splitlines() if l.strip()]
    first = lines[1] if len(lines) > 1 and lines[0].isdigit() else lines[0] if lines else ''
    last = lines[-1] if lines else ''
    print(f'Page {i+1} ({len(lines)} lines): Top="{first[:45]}" | Btm="{last[:45]}"')

