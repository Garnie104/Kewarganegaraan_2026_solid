with open('work/create_essay_donasi_ormawa.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print('Total lines in create_essay_donasi_ormawa.py:', len(lines))
for i, l in enumerate(lines):
    if any(k in l for k in ['def build_paper', 'I. Ringkasan', 'II. Latar Belakang', 'III. Cara', 'IV. Analisa', 'V. Dasar Hukum', 'VI. Penilaian', 'VII. Rekomendasi', 'VIII. Kesimpulan', 'Daftar Pustaka', 'Lampiran']):
        print(f'Line {i+1}: {l.strip()[:80]}')

