import pypdf

reader = pypdf.PdfReader('dokumen fix/Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.pdf')
print('=== PDF PAGE AUDIT ===')
print('Total pages:', len(reader.pages))

full_text = ''
for i, page in enumerate(reader.pages):
    t = page.extract_text()
    full_text += t + '\n'
    lines = [l for l in t.split('\n') if l.strip()]
    first_line = lines[0] if lines else 'EMPTY'
    last_line = lines[-1] if lines else 'EMPTY'
    print(f'Page {i+1}: {len(lines)} lines | Header: {first_line[:40]} | Footer: {last_line[:40]}')

print('\n=== KEYWORD AUDIT ===')
print('astacala in full_text:', 'astacala' in full_text.lower())
print('Fraud Triangle mentioned:', 'fraud triangle' in full_text.lower())
print('Dr. Epin mentioned:', 'epin' in full_text.lower())
print('Gambar 1 mentioned:', 'gambar 1' in full_text.lower())
print('Tabel 1 mentioned:', 'tabel 1' in full_text.lower())

