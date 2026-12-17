import pypdf

reader = pypdf.PdfReader('dokumen fix/Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.pdf')

print('=== BOTTOM OF PAGE 3 ===')
lines_p3 = [l for l in reader.pages[2].extract_text().split('\n') if l.strip()]
for l in lines_p3[-6:]:
    print(l)

print('\n=== TOP OF PAGE 4 ===')
lines_p4 = [l for l in reader.pages[3].extract_text().split('\n') if l.strip()]
for l in lines_p4[:6]:
    print(l)

print('\n=== BOTTOM OF PAGE 4 ===')
for l in lines_p4[-6:]:
    print(l)

print('\n=== TOP OF PAGE 5 ===')
lines_p5 = [l for l in reader.pages[4].extract_text().split('\n') if l.strip()]
for l in lines_p5[:6]:
    print(l)

