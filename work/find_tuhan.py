import pypdf

reader = pypdf.PdfReader('dokumen fix/Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.pdf')
for i, page in enumerate(reader.pages):
    text = page.extract_text()
    if 'Tuhan' in text:
        print(f'Page {i+1} contains "Tuhan":')
        for line in text.splitlines():
            if 'Tuhan' in line:
                print('  ', line)

