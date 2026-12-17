import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

# Start from the already-verified Tahap 1 + Pembagian Peran DOCX so Bagian 1-4 & Tabel 1-2 stay 100% consistent
src_path = "dokumen fix/Tahap 1_Konsep Konten dan Pembagian Peran_Kelompok 1.docx"
doc = docx.Document(src_path)

BLACK = RGBColor(0x00, 0x00, 0x00)

def set_p(p, before=0, after=2.5, line=1.1, align=WD_ALIGN_PARAGRAPH.LEFT, first_indent=0.0, left_indent=0.0, keep_next=False):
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

def add_heading(text, before=6):
    p = doc.add_paragraph()
    set_p(p, before=before, after=2.5, line=1.1, align=WD_ALIGN_PARAGRAPH.LEFT, keep_next=True)
    r = p.add_run(text)
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11.5)
    r.font.color.rgb = BLACK
    return p

def add_subheading(text):
    p = doc.add_paragraph()
    set_p(p, before=4.5, after=1.5, line=1.1, align=WD_ALIGN_PARAGRAPH.LEFT, keep_next=True)
    r = p.add_run(text)
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(10.5)
    r.font.color.rgb = BLACK
    return p

def add_item(label, bold_prefix, text):
    p = doc.add_paragraph()
    set_p(p, before=0, after=1.8, line=1.08, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=-0.22, left_indent=0.4)
    rl = p.add_run(f"{label} ")
    rl.font.name = 'Times New Roman'
    rl.font.size = Pt(9.6)
    rl.font.color.rgb = BLACK
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = 'Times New Roman'
        rb.font.size = Pt(9.6)
        rb.font.color.rgb = BLACK
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(9.6)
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

def style_bw_cell(cell, text, bold=False, size=9.0, keep_next=False):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="FFFFFF"/>'))
    tcPr.append(parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        '<w:top w:w="50" w:type="dxa"/>'
        '<w:bottom w:w="50" w:type="dxa"/>'
        '<w:left w:w="75" w:type="dxa"/>'
        '<w:right w:w="75" w:type="dxa"/>'
        '</w:tcMar>'
    ))
    p = cell.paragraphs[0]
    set_p(p, before=0, after=0, line=1.08, align=WD_ALIGN_PARAGRAPH.LEFT, keep_next=keep_next)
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

# Start Section 5 on a fresh clean page
doc.add_page_break()

add_heading("5. Catatan Sumber Angka, Pernyataan, dan Dasar Penetapan", before=0)

p_intro = doc.add_paragraph()
set_p(p_intro, before=0, after=4, line=1.12, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
ri = p_intro.add_run(
    "Bagian ini memuat rincian sumber resmi, hasil olah data primer, serta alasan pemilihan setiap angka dan "
    "pernyataan yang tercantum pada Bagian 1–4 sebagai pegangan pertanggungjawaban akademik Kelompok 1."
)
ri.font.name = 'Times New Roman'
ri.font.size = Pt(10)
ri.font.color.rgb = BLACK

# Sub A: Tabel Catatan Bagian 1 (Format Luaran)
add_subheading("A. Sumber dan Alasan Angka pada Bagian 1 (Format Luaran)")

t3 = doc.add_table(rows=5, cols=3)
t3.alignment = WD_TABLE_ALIGNMENT.CENTER
t3.autofit = False
set_bw_table_borders(t3)
w3 = [Inches(1.85), Inches(2.25), Inches(2.57)]
h3 = ["Angka / Pernyataan", "Diperoleh dari Mana", "Kenapa Digunakan"]
r3 = [
    [
        "Video lanskap 16:9, min. 720p, maks. 5 menit (target 3,5–4 menit)",
        "Dokumen resmi Panduan dan Ketentuan Luaran Proyek (Hal. 2, Poin 2.d–g).",
        "Mengikuti syarat teknis wajib panduan. Target 3,5–4 menit dipilih agar materi padat dan aman tidak melewati batas 5 menit saat editing."
    ],
    [
        "Tag wajib @dcs.telkomuniversity @telkomuniversity #SDGS16# #kampusberdampak#",
        "Panduan tugas Proyek Sosial-PKN.docx (Paragraf 24).",
        "Syarat wajib penilaian saat video diunggah ke media sosial untuk pengumpulan Pertemuan 15."
    ],
    [
        "Poster Kegiatan (8 unsur), PPT Pertemuan 14, & Laporan poin a–f",
        "Panduan dan Ketentuan Luaran Proyek (Hal. 1–2, Poin 1 & 3) dan Proyek Sosial-PKN.docx (P13, P21).",
        "Merupakan paket luaran wajib (PPT Pertemuan 14, Video, Poster, & Laporan akhir)."
    ],
    [
        "Testimoni singkat 2–3 mahasiswa sasaran",
        "Adaptasi praktis syarat testimoni penerima manfaat pada Panduan Hal. 2 Poin 2.b.",
        "Jumlah 2–3 orang cukup mewakili tanggapan audiens kampus tanpa membuat durasi video meluber melewati batas 5 menit."
    ]
]
set_row_props(t3.rows[0], is_header=True)
for j, txt in enumerate(h3):
    t3.columns[j].width = w3[j]
    t3.rows[0].cells[j].width = w3[j]
    style_bw_cell(t3.rows[0].cells[j], txt, bold=True, size=9.0, keep_next=True)
for i, rdata in enumerate(r3):
    row = t3.rows[i+1]
    set_row_props(row)
    for j, txt in enumerate(rdata):
        row.cells[j].width = w3[j]
        style_bw_cell(row.cells[j], txt, bold=(j==0), size=8.8)

# Sub B: Catatan Bagian 2 (Data Empiris Survei & Wawancara)
add_subheading("B. Sumber dan Alasan Data & Pernyataan pada Bagian 2 (Poin Pesan Utama)")

p_bintro = doc.add_paragraph()
set_p(p_bintro, before=0, after=2.5, line=1.08, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
rbi = p_bintro.add_run(
    "Seluruh angka persentase diperoleh dari olah data primer 30 responden (N = 30) pada dataset "
    "Google Forms Kelompok 1 (Survei Transparansi Donasi Bencana Ormawa Tel-U.csv) dan Laporan Riset Tahap 1:"
)
rbi.font.name = 'Times New Roman'
rbi.font.size = Pt(9.6)
rbi.font.color.rgb = BLACK

notes_b = [
    ("1.", "Alasan pemilihan jumlah sampel N = 30 responden (bukan 60 atau 70): ",
     "Terdiri dari 30 mahasiswa aktif Telkom University lintas 5 fakultas (FTE 86,7%, FEB 3,3%, FIF 3,3%, FKB 3,3%, FIT 3,3%; 26,7% pernah berdonasi & 73,3% calon donatur). Dipilih angka 30 dan tidak memaksakan 60–70 karena: (a) dalam kaidah statistik deskriptif dan metodologi riset sosial (prinsip Central Limit Theorem / aturan Roscoe), N = 30 adalah batas minimum standar agar sebaran data cukup stabil dan tidak mudah bergeser hanya karena 1–2 jawaban; (b) riset ini memakai metode kombinasi (mixed-methods) yang diperdalam lewat wawancara 4 informan kunci sehingga tidak hanya bertumpu pada jumlah kuesioner besar, apalagi pola jawaban pada N = 30 sudah sangat konsisten (76,7%–93,3% sepakat); serta (c) keterbatasan waktu pengumpulan data sebelum tenggat publikasi Minggu ke-6."),
    ("2.", "76,7% khawatir dana masuk rekening pribadi panitia: ",
     "Diperoleh dari Kolom 8 kuesioner (skala Likert 1–5): 23 dari 30 mahasiswa memilih skor 4 (5 orang) dan skor 5 (18 orang) = 23/30 = 76,7%. Dipakai untuk membuktikan kekhawatiran soal rekening pribadi adalah keresahan mayoritas responden, bukan asumsi pribadi."),
    ("3.", "43,3% pernah ragu menyumbang karena status rekening tidak jelas: ",
     "Diperoleh dari Kolom 6 kuesioner (alasan paling membuat ragu menyumbang): 13 dari 30 mahasiswa (13/30 = 43,3%) memilih 'Takut uangnya masuk rekening pribadi / disalahgunakan'. Dipakai untuk menunjukkan dampak nyata keraguan terhadap niat berdonasi."),
    ("4.", "93,3% ingin informasi saldo dibuka secara berkala: ",
     "Diperoleh dari Kolom 7 kuesioner (skala 1–5): 28 dari 30 mahasiswa memilih skor 4 (10 orang) dan skor 5 (18 orang) = 28/30 = 93,3%. Merupakan angka kesepakatan tertinggi di survei sebagai dasar pesan utama transparansi saldo."),
    ("5.", "40,0% berharap pembaruan lewat media sosial tiap 1–2 hari: ",
     "Diperoleh dari Kolom 11 kuesioner (solusi paling mendesak): 12 dari 30 mahasiswa (12/30 = 40,0%) memilih 'Update rutin di medsos tiap 1–2 hari' (peringkat pertama terbanyak). Menjadi dasar kuat pemilihan media sosial sebagai jalur edukasi utama."),
    ("6.", "Pengelola sebenarnya sudah memakai rekening yayasan resmi, kode unik, & nota resmi (Ormawa X): ",
     "Diperoleh dari wawancara kualitatif Kelompok 1 bersama Bendahara dan Sekretaris Ormawa X pada Proyek Riset Tahap 1 (Bab IV Laporan Riset & folder Dokumentasi). Dipakai agar edukasi tetap objektif, berimbang, dan tidak menyudutkan pengurus ormawa."),
    ("7.", "76,7% mahasiswa jarang memantau LPJ akhir: ",
     "Diperoleh dari Kolom 10 kuesioner: 23 dari 30 mahasiswa (23/30 = 76,7%) menjawab 'Tidak memperhatikan / tidak mengikuti' pantauan LPJ. Dipakai untuk mendorong mahasiswa agar tidak pasif setelah transfer dan ikut memantau laporan."),
    ("8.", "Kaitan Sila 2, Sila 5 Pancasila, dan SDGs 16: ",
     "Diperoleh dari tema wajib kelas di Proyek Sosial-PKN.docx (P7 & P17) dan analisis Bab IV.B Laporan Riset Kelompok 1. Dipakai untuk mengaitkan praktik cek rekening dan bukti nota dengan moral Pancasila (Sila 2 & Sila 5) serta budaya antikorupsi (SDGs 16).")
]
for lbl, pref, body in notes_b:
    add_item(lbl, pref, body)

# Sub C: Durasi Tabel 1 & Tanggal Bagian 4
add_subheading("C. Dasar Pembagian Durasi Video (Tabel 1) dan Tanggal Tahap 2 (Bagian 4)")
add_item(
    "1.",
    "Total Durasi ±4 Menit (20 + 45 + 75 + 40 + 35 + 25 = 240 detik): ",
    "Dirancang internal agar berada di kisaran 4 menit (aman di bawah batas maksimal 5 menit / 300 detik pada Panduan Poin 2.d). Porsi terbesar (75 detik) diletakkan di bagian Pesan Inti Edukasi agar substansi riset & nilai Pancasila jelas; 40–45 detik untuk latar belakang & pelaksanaan; 35 detik untuk testimoni sasaran agar suara penerima manfaat utuh; serta 20–25 detik untuk pembuka dan penutup yang ringkas."
)
add_item(
    "2.",
    "Tanggal 27–30 November 2026 (Bagian 4 & Tabel 2): ",
    "Menyesuaikan sisa rentang jadwal Tahap 2 (25–30 November 2026) pada Laporan Progress Proyek Sosial Kelompok 1 terhitung sejak tanggal penyusunan dokumen ini (27 November 2026)."
)

out_path = "dokumen fix/Tahap 1_Konsep Konten, Pembagian Peran, dan Catatan Sumber_Kelompok 1.docx"
doc.save(out_path)
print("Saved Tahap 1 + Notes DOCX:", out_path)
