import os, shutil

src_docx = 'work/test_revised.docx'
src_pdf = 'work/test_revised.pdf'

dst_docx = 'dokumen fix/Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.docx'
dst_pdf = 'dokumen fix/Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.pdf'

shutil.copy2(src_docx, dst_docx)
shutil.copy2(src_pdf, dst_pdf)

print('Updated files in dokumen fix successfully:')
for f in os.listdir('dokumen fix'):
    path = os.path.join('dokumen fix', f)
    print(f'{f} | {os.path.getsize(path)} bytes')

