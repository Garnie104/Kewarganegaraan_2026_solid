import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

doc = docx.Document()

BLACK = RGBColor(0x00, 0x00, 0x00)

# Page setup: A4, compact margins for clean 2-page layout
for sec in doc.sections:
    sec.page_width = Inches(8.27)
    sec.page_height = Inches(11.69)
    sec.top_margin = Inches(0.65)
    sec.bottom_margin = Inches(0.65)
    sec.left_margin = Inches(0.85)
    sec.right_margin = Inches(0.85)

normal = doc.styles['Normal']
normal.font.name = 'Times New Roman'
normal.font.size = Pt(11)
normal.font.color.rgb = BLACK

def set_p(p, before=0, after=4, line=1.12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=0.0, left_indent=0.0, keep_next=False):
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

def add_sec_heading(text):
    p = doc.add_paragraph()
    set_p(p, before=8, after=3, line=1.12, align=WD_ALIGN_PARAGRAPH.LEFT, keep_next=True)
    r = p.add_run(text)
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(11.5)
    r.font.color.rgb = BLACK
    return p

def add_para(text, indent=False, bold_prefix=None, after=4):
    p = doc.add_paragraph()
    set_p(p, before=0, after=after, line=1.12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=(0.4 if indent else 0.0))
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.color.rgb = BLACK
    r = p.add_run(text)
    r.font.color.rgb = BLACK
    return p

def add_item(label, bold_prefix, text):
    p = doc.add_paragraph()
    set_p(p, before=0, after=2.5, line=1.12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=-0.22, left_indent=0.4)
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

def style_bw_cell(cell, text, bold=False, size=9.5, keep_next=False):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="FFFFFF"/>'))
    tcPr.append(parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        '<w:top w:w="60" w:type="dxa"/>'
        '<w:bottom w:w="60" w:type="dxa"/>'
        '<w:left w:w="85" w:type="dxa"/>'
        '<w:right w:w="85" w:type="dxa"/>'
        '</w:tcMar>'
    ))
    p = cell.paragraphs[0]
    set_p(p, before=0, after=0, line=1.12, align=WD_ALIGN_PARAGRAPH.LEFT, keep_next=keep_next)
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
set_p(p_h1, before=0, after=6, line=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
r_h1 = p_h1.add_run("Laporan Progress")
r_h1.bold = True
r_h1.font.size = Pt(16)
r_h1.font.color.rgb = BLACK

p_h3 = doc.add_paragraph()
set_p(p_h3, before=0, after=10, line=1.15, align=WD_ALIGN_PARAGRAPH.CENTER)
r_h3 = p_h3.add_run(
    "Kelompok 1 (Kelas BS1TK-47-REG-03)\n"
    "Rahmad Hamdi Siregar (101032330026), Muhammad Al Qarnie (101032330043),\n"
    "Daffa Hermansyah (101032330090), Muhammad Azhar Ismail (101032300061),\n"
    "Ahmad Ghazali El-Faruqi Hsb (101032330080), Farrel Erza Farandi (101032330169)"
)
r_h3.font.size = Pt(10.5)
r_h3.font.color.rgb = BLACK

# ================= A. RINGKASAN =================
add_sec_heading("A. Ringkasan")
add_para(
    "Laporan ini merupakan lanjutan dari riset Kelompok 1 tentang keterbukaan dana donasi bencana pada "
    "organisasi mahasiswa yang sudah terbit di ResearchGate (Siregar et al., 2026). Hingga saat ini, kelompok "
    "kami sudah mendiskusikan rencana aksi sosial berupa edukasi publik lewat konten media sosial agar "
    "mahasiswa lebih paham cara mengecek donasi yang jelas dan aman. Rencana ini dibuat sederhana dan fleksibel "
    "supaya mudah dijalankan sesuai kondisi di lapangan."
)

# ================= B. LATAR BELAKANG MASALAH =================
add_sec_heading("B. Latar Belakang Masalah")
add_para(
    "Banyak mahasiswa ingin membantu korban bencana lewat donasi, tetapi masih ragu karena tidak tahu apakah "
    "aliran uangnya dicatat dengan jelas. Jika keraguan ini dibiarkan, minat mahasiswa untuk berdonasi bisa "
    "menurun dan nama baik organisasi mahasiswa ikut dirugikan."
)
add_item(
    "1.",
    "Temuan Riset Awal (Survei, Wawancara, & Dokumen): ",
    "Dari survei ke 30 mahasiswa Telkom University, 93,3% ingin info saldo donasi dibuka secara rutin, 86,7% "
    "minta bukti nota belanja, dan 76,7% khawatir jika uang masuk ke rekening pribadi panitia. Sebanyak 43,3% "
    "juga sempat ragu menyumbang karena status rekening tidak jelas, 76,7% jarang mengecek laporan akhir (LPJ), "
    "dan 40,0% lebih suka melihat pembaruan di media sosial tiap 1–2 hari. Dari wawancara pengurus Ormawa X dan "
    "cek dokumen, pengelola sebenarnya sudah memakai rekening yayasan resmi, kode transfer unik, dan nota resmi. "
    "Masalahnya ada pada catatan manual yang kadang kurang sinkron serta banyak mahasiswa yang belum tahu cara "
    "memastikan kejelasan saluran donasi tersebut (Siregar et al., 2026)."
)
add_item(
    "2.",
    "Dasar Pemikiran dan Nilai: ",
    "Pengelolaan dana publik perlu terbuka agar tidak menimbulkan kecurigaan (Mardiasmo, 2018) dan sesuai aturan "
    "laporan lembaga sosial ISAK 35 (IAI, 2019). Menutup celah informasi yang tidak jelas juga menjadi langkah "
    "awal mencegah penyalahgunaan dana (Kemenristekdikti & KPK, 2018). Edukasi ini sejalan dengan Sila Kedua "
    "dan Kelima Pancasila serta tujuan lembaga yang bersih pada SDGs 16 (United Nations, 2015)."
)

# ================= C. TUJUAN DAN MANFAAT =================
add_sec_heading("C. Tujuan dan Manfaat")
add_item(
    "1.",
    "Tujuan: ",
    "Memberi pemahaman sederhana kepada mahasiswa tentang ciri-ciri penggalangan donasi yang jelas dan aman "
    "(memakai rekening resmi lembaga, ada bukti pengeluaran, dan ada laporan berkala) lewat konten media sosial."
)
add_item(
    "2.",
    "Manfaat: ",
    "Membantu mahasiswa berdonasi dengan tenang tanpa rasa ragu, sekaligus mendukung organisasi kampus agar "
    "semakin dipercaya dengan cara pelaksanaan yang ringan dan tidak rumit."
)

# ================= D. RENCANA PELAKSANAAN KEGIATAN =================
add_sec_heading("D. Rencana Pelaksanaan Kegiatan")
add_item(
    "1.",
    "Sasaran Kegiatan: ",
    "Mahasiswa aktif dan calon donatur di lingkungan kampus melalui media sosial. Kelompok juga membuka peluang "
    "melibatkan beberapa teman mahasiswa atau perwakilan organisasi kampus untuk diminta pendapat dan testimoninya."
)
add_item(
    "2.",
    "Bentuk Kegiatan (Fleksibel): ",
    "Kegiatan utama difokuskan pada pembuatan konten edukasi di media sosial tentang cara berdonasi yang aman "
    "dan transparan. Detail bentuk konten, media pendukung, serta cara mengumpulkan tanggapan atau testimoni "
    "penonton dibuat fleksibel menyesuaikan situasi saat produksi berlangsung."
)
add_item(
    "3.",
    "Progres Saat Ini (20 November 2026): ",
    "Kelompok sudah menyepakati tema edukasi media sosial berdasarkan hasil riset, merangkum pesan inti yang "
    "akan disampaikan, dan menyusun garis besar jadwal kerja pada Tabel 1."
)

p_tcap = doc.add_paragraph()
set_p(p_tcap, before=5, after=2, line=1.1, align=WD_ALIGN_PARAGRAPH.LEFT, keep_next=True)
rtcap = p_tcap.add_run("Tabel 1. Rencana Garis Besar Tahapan Kerja Kelompok 1 (Fleksibel)")
rtcap.bold = True
rtcap.font.size = Pt(10.5)
rtcap.font.color.rgb = BLACK

t = doc.add_table(rows=5, cols=4)
t.alignment = WD_TABLE_ALIGNMENT.CENTER
t.autofit = False
set_bw_table_borders(t)
widths = [Inches(1.22), Inches(1.38), Inches(2.72), Inches(1.25)]
headers = ["Tahap & Perkiraan", "Fokus", "Rencana Aktivitas (Fleksibel)", "Peran Tim"]
rows = [
    ["Tahap 1 — Persiapan\n(20–24 Nov 2026)", "Pemantapan Ide", "Menyusun konsep konten media sosial, poin pesan utama, dan pilihan format luaran.", "Tim Konsep &\nMateri"],
    ["Tahap 2 — Produksi\n(25–30 Nov 2026)", "Pembuatan Konten", "Membuat draf konten edukasi serta menghubungi beberapa sasaran untuk tanggapan/testimoni.", "Tim Produksi &\nMedia"],
    ["Tahap 3 — Rilis\n(1–7 Des 2026)", "Publikasi & Rekap", "Mengunggah konten di media sosial, mengumpulkan testimoni/respons, & menyiapkan bahan PPT.", "Tim Publikasi &\nDokumentasi"],
    ["Tahap 4 — Akhir\n(Menjelang P15)", "Laporan & Evaluasi", "Melihat hasil respons penonton, merapikan Laporan Kegiatan, Poster, & Video Akhir untuk LMS.", "Seluruh Anggota\nKelompok 1"]
]
set_row_props(t.rows[0], is_header=True)
for j, txt in enumerate(headers):
    t.columns[j].width = widths[j]
    t.rows[0].cells[j].width = widths[j]
    style_bw_cell(t.rows[0].cells[j], txt, bold=True, size=9.5, keep_next=True)
for i, rdata in enumerate(rows):
    row = t.rows[i+1]
    set_row_props(row)
    for j, txt in enumerate(rdata):
        row.cells[j].width = widths[j]
        style_bw_cell(row.cells[j], txt, bold=False, size=9.2)

# ================= E. EVALUASI DAN KEBERLANJUTAN =================
add_sec_heading("E. Evaluasi Awal dan Strategi Keberlanjutan")
add_para(
    "Menjelang akhir semester, jadwal kuliah dan tugas cukup padat sehingga kegiatan tatap muka dalam jumlah "
    "besar berisiko sulit dilaksanakan. Karena itu, edukasi lewat media sosial dipilih sebagai cara paling "
    "praktis, hemat biaya, dan bertahan lama: video maupun gambar edukasi akan tetap tersimpan dan bisa ditonton "
    "kembali kapan saja oleh mahasiswa lain. Keberhasilan konten nantinya dapat dilihat dari tanggapan penonton "
    "dan testimoni, dengan pembagian kerja yang dibagi rata bersama."
)

# ================= F. REFLEKSI AWAL =================
add_sec_heading("F. Refleksi Awal")
add_para(
    "Dari diskusi awal ini, anggota kelompok belajar menyampaikan hasil riset dengan bahasa yang sopan, mudah "
    "dimengerti, dan tidak menyudutkan pihak mana pun. Seluruh isi rencana dan jadwal dalam laporan progres ini "
    "masih bersifat fleksibel dan bisa disesuaikan sewaktu-waktu sebelum kegiatan dijalankan."
)

# ================= DAFTAR PUSTAKA =================
add_sec_heading("Daftar Pustaka")
refs = [
    "Ikatan Akuntan Indonesia. (2019). Interpretasi Standar Akuntansi Keuangan 35: Penyajian Laporan Keuangan Entitas Berorientasi Nonlaba. Jakarta: Dewan Standar Akuntansi Keuangan IAI.",
    "Kementerian Riset, Teknologi, dan Pendidikan Tinggi, & Komisi Pemberantasan Korupsi. (2018). Pendidikan Antikorupsi untuk Perguruan Tinggi (Edisi Revisi). Jakarta: Ditjen Belmawa Kemenristekdikti RI.",
    "Mardiasmo. (2018). Akuntansi Sektor Publik (Edisi Terbaru). Yogyakarta: Penerbit Andi.",
    "Siregar, R. H., Al Qarnie, M., Hermansyah, D., Ismail, M. A., Hsb, A. G. E.-F., & Farandi, F. E. (2026, November 6). Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa: Pencegahan Celah Korupsi Dana Publik di Lingkungan Kampus. ResearchGate. https://doi.org/10.13140/RG.2.2.25792.49927",
    "United Nations. (2015). Transforming our world: The 2030 Agenda for Sustainable Development. https://sdgs.un.org/2030agenda"
]
for ref in refs:
    p = doc.add_paragraph()
    set_p(p, before=0, after=3, line=1.12, align=WD_ALIGN_PARAGRAPH.LEFT, first_indent=-0.4, left_indent=0.4)
    r = p.add_run(ref)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(10.5)
    r.font.color.rgb = BLACK

out_path = "dokumen fix/Laporan Progress Proyek Sosial_Kelompok 1.docx"
doc.save(out_path)
print("Saved Simple & Clean B&W DOCX:", out_path)
