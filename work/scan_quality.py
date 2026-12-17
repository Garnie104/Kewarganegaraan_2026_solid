import pypdf

reader = pypdf.PdfReader('dokumen fix/Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.pdf')
full_text = '\n'.join([p.extract_text() for p in reader.pages])

print('=== SCANNING FOR MORALIZING/BIASED PHRASES ===')
flagged = ['pantang', 'niat jahat', 'Tuhan', 'keluhuran budi', 'marwah keadilan', 'adab memuliakan']
for term in flagged:
    if term.lower() in full_text.lower():
        print(f'WARNING: Found "{term}"')
    else:
        print(f'CLEAN: "{term}" not found')

print('\n=== SCANNING FOR CITATION NUMBERS [1] TO [14] ===')
for num in range(1, 15):
    citation = f'[{num}]'
    count = full_text.count(citation)
    print(f'Citation {citation:4}: {count} occurrences')

