import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

doc = docx.Document()

BLACK = RGBColor(0x00, 0x00, 0x00)

for sec in doc.sections:
    sec.page_width = Inches(8.27)
    sec.page_height = Inches(11.69)
    sec.top_margin = Inches(0.6)
    sec.bottom_margin = Inches(0.6)
    sec.left_margin = Inches(0.8)
    sec.right_margin = Inches(0.8)

normal = doc.styles['Normal']
normal.font.name = 'Times New Roman'
normal.font.size = Pt(10.5)
normal.font.color.rgb = BLACK

def set_p(p, before=0, after=3, line=1.12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=0.0, left_indent=0.0, keep_next=False):
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    pf.keep_with_next = keep_next
    if first_indent:
        pf.first_line_indent = Inches(first_indent)
    if left_indent:
        pf.left_indent = Inches(left_indent)

def add_heading(text):
    p = doc.add_paragraph()
    set_p(p, before=7, after=2.5, line=1.12, align=WD_ALIGN_PARAGRAPH.LEFT, keep_next=True)
    r = p.add_run(text)
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11.5)
    r.font.color.rgb = BLACK
    return p

def add_para(text, bold_prefix=None, after=3):
    p = doc.add_paragraph()
    set_p(p, before=0, after=after, line=1.12, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.color.rgb = BLACK
    r = p.add_run(text)
    r.font.color.rgb = BLACK
    return p

def add_item(label, bold_prefix, text):
    p = doc.add_paragraph()
    set_p(p, before=0, after=2, line=1.12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=-0.22, left_indent=0.4)
    rl = p.add_run(f"{label} ")
    rl.font.color.rgb = BLACK
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.color.rgb = BLACK
    r = p.add_run(text)
    r.font.color.rgb = BLACK
    return p

def set_bw_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '<w:left w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '<w:right w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '</w:tblBorders>'
    )
    tblPr.append(borders)

def style_bw_cell(cell, text, bold=False, size=9.2, keep_next=False):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="FFFFFF"/>'))
    tcPr.append(parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        '<w:top w:w="55" w:type="dxa"/>'
        '<w:bottom w:w="55" w:type="dxa"/>'
        '<w:left w:w="80" w:type="dxa"/>'
        '<w:right w:w="80" w:type="dxa"/>'
        '</w:tcMar>'
    ))
    p = cell.paragraphs[0]
    set_p(p, before=0, after=0, line=1.1, align=WD_ALIGN_PARAGRAPH.LEFT, keep_next=keep_next)
    r = p.add_run(text)
    r.bold = bold
    r.font.name = 'Times New Roman'
    r.font.size = Pt(size)
    r.font.color.rgb = BLACK

def set_row_props(row, is_header=False):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
    if is_header:
        trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

# ================= HEADER =================
p_h1 = doc.add_paragraph()
set_p(p_h1, before=0, after=4, line=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
r_h1 = p_h1.add_run("Hasil Tahap 1 — Konsep Konten, Pesan Utama, dan Format Luaran")
r_h1.bold = True
r_h1.font.size = Pt(14)
r_h1.font.color.rgb = BLACK

p_h2 = doc.add_paragraph()
set_p(p_h2, before=0, after=8, line=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
r_h2 = p_h2.add_run(
    "Proyek Sosial Pendidikan Kewarganegaraan | Kelompok 1 (Kelas BS1TK-47-REG-03)\n"
    "Rahmad Hamdi Siregar (101032330026), Muhammad Al Qarnie (101032330043), "
    "Daffa Hermansyah (101032330090),\nMuhammad Azhar Ismail (101032300061), "
    "Ahmad Ghazali El-Faruqi Hsb (101032330080), Farrel Erza Farandi (101032330169)"
)
r_h2.font.size = Pt(10)
r_h2.font.color.rgb = BLACK

# ================= 1. PENETAPAN FORMAT LUARAN =================
add_heading("1. Pilihan Format Luaran Proyek Sosial (Sesuai Ketentuan Resmi)")
add_para(
    "Berdasarkan hasil penyelarasan rencana Tahap 1 dan ketentuan resmi mata kuliah Pendidikan Kewarganegaraan, "
    "Kelompok 1 menetapkan format luaran yang ringan, terukur, dan memenuhi seluruh syarat pengumpulan:"
)
add_item(
    "a.",
    "Konten Video Edukasi & Dokumentasi Proyek: ",
    "Format video lanskap (rasio 16:9, resolusi minimal 720p, durasi 3,5–4 menit atau maksimal 5 menit) dengan "
    "gaya penyampaian gabungan penjelasan langsung mahasiswa (talking head), infografis data riset, dan cuplikan "
    "tanggapan/testimoni. Video diunggah ke media sosial anggota/kelompok (Instagram Reels/YouTube/TikTok) dengan "
    "tag wajib @dcs.telkomuniversity @telkomuniversity #SDGS16# #kampusberdampak#."
)
add_item(
    "b.",
    "Media Pendukung & Poster Kegiatan: ",
    "Satu Poster Kegiatan (A4/A3) yang memuat judul, tim pelaksana (nama & NIM), gambaran umum, tujuan & manfaat, "
    "lokasi & sasaran penerima manfaat, bentuk kegiatan, hasil kegiatan, serta foto dokumentasi, ditambah slide PPT "
    "untuk pelaporan di Pertemuan 14."
)
add_item(
    "c.",
    "Laporan Kegiatan & Pengukuran Dampak: ",
    "Laporan pelaksanaan kegiatan (format ringkas mengikuti poin a–f panduan luaran) yang dilengkapi bukti respons "
    "audiens (tangkapan layar analitik/komentar media sosial dan testimoni singkat 2–3 mahasiswa kampus sebagai "
    "penerima manfaat edukasi)."
)

# ================= 2. POIN PESAN UTAMA =================
add_heading("2. Poin Pesan Utama Edukasi (Berbasis Data Riset & Nilai Pancasila)")
add_para(
    "Seluruh konten video dan media pendukung berpusat pada tiga poin pesan sederhana yang mudah dipahami mahasiswa awam:"
)
add_item(
    "1.",
    "Fakta Keraguan Donatur di Kampus (Data Survei N = 30): ",
    "Kepedulian mahasiswa untuk berdonasi sangat tinggi, namun 76,7% responden khawatir jika dana masuk ke rekening "
    "pribadi panitia, 43,3% pernah ragu menyumbang karena ketidakjelasan status rekening, dan 93,3% menginginkan "
    "informasi saldo dibuka secara berkala (40,0% berharap pembaruan lewat media sosial setiap 1–2 hari)."
)
add_item(
    "2.",
    "Fakta Pengelolaan di Lapangan (Belajar dari Wawancara Ormawa X): ",
    "Di sisi pengelola, beberapa organisasi mahasiswa sebenarnya sudah menerapkan praktik baik seperti memakai "
    "rekening yayasan resmi, kode transfer unik, dan nota pengadaan resmi, namun kurang tersosialisasi dengan baik. "
    "Artinya, keterbukaan informasi perlu dijembatani agar pengelola dan donatur sama-sama saling percaya."
)
add_item(
    "3.",
    "Tiga Langkah Donatur Cerdas (Implementasi Sila 2 & Sila 5 Pancasila): ",
    "(a) Cek rekening tujuan sebelum transfer—pastikan atas nama resmi lembaga/yayasan, bukan pribadi (wujud adil "
    "dan beradab, Sila 2); (b) Perhatikan kode unik dan bukti pengeluaran/nota agar dana tepat sasaran (wujud "
    "keadilan informasi, Sila 5); serta (c) Biasakan ikut memantau kabar penyaluran (karena 76,7% mahasiswa jarang "
    "memantau LPJ akhir) sebagai bentuk dukungan nyata pada budaya antikorupsi (SDGs 16)."
)

# ================= 3. KONSEP KONTEN & ALUR STORYBOARD =================
add_heading("3. Konsep Alur Konten Video Edukasi (Kerangka Produksi Tahap 2)")
add_para(
    "Untuk memudahkan perekaman pada Tahap 2, alur video dirancang menjadi 6 bagian ringkas (total ±4 menit) "
    "sebagaimana tercantum pada Tabel 1."
)

p_cap = doc.add_paragraph()
set_p(p_cap, before=3, after=2, line=1.1, align=WD_ALIGN_PARAGRAPH.LEFT, keep_next=True)
rcap = p_cap.add_run("Tabel 1. Konsep Alur Video Edukasi dan Dokumentasi Proyek Sosial Kelompok 1")
rcap.bold = True
rcap.font.size = Pt(10)
rcap.font.color.rgb = BLACK

t = doc.add_table(rows=7, cols=4)
t.alignment = WD_TABLE_ALIGNMENT.CENTER
t.autofit = False
set_bw_table_borders(t)
w = [Inches(0.85), Inches(1.30), Inches(2.87), Inches(1.65)]
hdr = ["Bagian", "Durasi & Visual", "Isi Materi / Pesan yang Disampaikan", "Syarat Panduan Terpenuhi"]
rows = [
    ["1. Pembuka\n(Opening)", "±20 detik\nTeks layar + Narasi", "Judul proyek sosial, daftar nama anggota Kelompok 1, & nama dosen pengampu (Dr. Epin Saepudin, M.Pd.).", "Identitas awal video wajib (Panduan 2c)."],
    ["2. Masalah &\nPersiapan", "±45 detik\nGrafis data N=30 + Klip diskusi tim", "Cuplikan diskusi persiapan tim & paparan singkat mengapa donasi kampus butuh keterbukaan (data 76,7% & 43,3%).", "Proses persiapan & latar belakang masalah."],
    ["3. Pesan Inti\nEdukasi", "±75 detik\nPenjelasan 2–3 anggota + Infografis", "Menyampaikan 3 langkah Donatur Cerdas (rekening lembaga, kode unik/nota, pantau laporan) & praktik baik wawancara.", "Metode, data riset, nilai Pancasila & SDGs 16."],
    ["4. Aksi &\nPelaksanaan", "±40 detik\nRekaman sosialisasi singkat / rilis konten", "Menunjukkan konten edukasi yang dibagikan di medsos & sesi pengenalan singkat ke mahasiswa sasaran di kampus.", "Proses pelaksanaan proyek (Panduan 2a)."],
    ["5. Testimoni\nSasaran", "±35 detik\nWawancara singkat 2–3 mahasiswa", "Tanggapan mahasiswa/penerima manfaat tentang manfaat edukasi cara mengecek donasi yang aman dan transparan.", "Testimoni masyarakat/penerima manfaat (Panduan 2b)."],
    ["6. Refleksi &\nPenutup", "±25 detik\nTestimoni singkat tim + Call to action", "Pelajaran berharga dari anggota kelompok (empati & integritas) serta ajakan mengawal donasi kampus secara kritis.", "Evaluasi, refleksi, & testimoni mahasiswa (2a & 2b)."]
]
set_row_props(t.rows[0], is_header=True)
for j, txt in enumerate(hdr):
    t.columns[j].width = w[j]
    t.rows[0].cells[j].width = w[j]
    style_bw_cell(t.rows[0].cells[j], txt, bold=True, size=9.2, keep_next=True)
for i, rdata in enumerate(rows):
    row = t.rows[i+1]
    set_row_props(row)
    for j, txt in enumerate(rdata):
        row.cells[j].width = w[j]
        style_bw_cell(row.cells[j], txt, bold=(j==0), size=8.9)

# ================= 4. PEMBAGIAN TUGAS MASUK TAHAP 2 =================
add_heading("4. Kesiapan Masuk ke Tahap 2 (Produksi & Pengambilan Tanggapan)")
add_para(
    "Dengan selesainya konsep konten, poin pesan utama, dan penetapan format luaran pada dokumen ini, Tahap 1 "
    "dinyatakan tuntas. Mulai hari ini (27–30 November 2026), Kelompok 1 langsung melanjutkan ke Tahap 2: "
    "(1) membagi naskah bicara per bagian agar setiap anggota tampil bergantian dalam video; (2) menyiapkan bahan "
    "visual/slide singkat dari data riset; serta (3) menghubungi 2–3 rekan mahasiswa di kampus untuk sesi penayangan "
    "singkat sekaligus perekaman testimoni penerima manfaat."
)

out_path = "dokumen fix/Tahap 1_Konsep Konten dan Poin Pesan_Kelompok 1.docx"
doc.save(out_path)
print("Saved Tahap 1 DOCX:", out_path)
