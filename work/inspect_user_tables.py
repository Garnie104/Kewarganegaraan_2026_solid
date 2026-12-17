import docx

doc = docx.Document('dokumen fix/Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.docx')
print('Number of tables:', len(doc.tables))

for t_idx, t in enumerate(doc.tables):
    print(f'=== TABLE {t_idx} === ({len(t.rows)} rows, {len(t.columns)} cols)')
    for r_idx, row in enumerate(t.rows):
        cells = [c.text.strip().replace('\n', ' ') for c in row.cells]
        print(f'  Row {r_idx}: {cells[:3]}')

