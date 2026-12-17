import pypdf

reader = pypdf.PdfReader('dokumen fix/Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.pdf')
for i, page in enumerate(reader.pages):
    print(f'============================== PAGE {i+1} ==============================')
    print(page.extract_text())

