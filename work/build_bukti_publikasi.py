import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import os

doc = docx.Document()

# Page Margins 1.5 cm / 0.6 in
for sec in doc.sections:
    sec.top_margin = Inches(0.5)
    sec.bottom_margin = Inches(0.5)
    sec.left_margin = Inches(0.7)
    sec.right_margin = Inches(0.7)

# Set base styles
normal = doc.styles['Normal']
normal.font.name = 'Times New Roman'
normal.font.size = Pt(10)
normal.font.color.rgb = RGBColor(0x22, 0x22, 0x22)

def set_spacing(p, before=0, after=2, line=1.05):
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = line

# HEADER TITLE
p_title = doc.add_paragraph()
set_spacing(p_title, before=0, after=1)
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p_title.add_run("BUKTI PUBLIKASI PROYEK RISET")
r.bold = True
r.font.size = Pt(14)
r.font.color.rgb = RGBColor(0x8B, 0x00, 0x00) # Maroon

p_sub = doc.add_paragraph()
set_spacing(p_sub, before=0, after=5)
p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_sub = p_sub.add_run("Mata Kuliah: Pendidikan Kewarganegaraan | Dosen Pengampu: Dr. Epin Saepudin, M.Pd.\nProgram Studi S1 Teknik Komputer, Fakultas Teknik Elektro, Telkom University (2026)")
r_sub.font.size = Pt(8.5)
r_sub.font.italic = True
r_sub.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

# IDENTITY BOX TABLE
tbl_id = doc.add_table(rows=1, cols=1)
tbl_id.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_id.autofit = False
tbl_id.columns[0].width = Inches(7.1)

cell = tbl_id.cell(0, 0)
tcPr = cell._tc.get_or_add_tcPr()
shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F4F6F9"/>')
tcPr.append(shd)

p_id = cell.paragraphs[0]
set_spacing(p_id, before=2, after=2)
r_id_head = p_id.add_run("KELOMPOK 1 — KELAS BS1TK-47-REG-03\n")
r_id_head.bold = True
r_id_head.font.size = Pt(9.5)

id_text = (
    "1. Rahmad Hamdi Siregar (101032330026)      4. Muhammad Azhar Ismail (101032300061)\n"
    "2. Muhammad Al Qarnie (101032330043)        5. Ahmad Ghazali El-Faruqi Hsb (101032330080)\n"
    "3. Daffa Hermansyah (101032330090)          6. Farrel Erza Farandi (101032330169)"
)
r_members = p_id.add_run(id_text)
r_members.font.size = Pt(8.5)

# SECTION 1: RESEARCHGATE
p_sec1 = doc.add_paragraph()
set_spacing(p_sec1, before=5, after=2)
r1 = p_sec1.add_run("1. Publikasi Repositori Ilmiah Akademik — ResearchGate (Status: PUBLISHED / Nilai A)")
r1.bold = True
r1.font.size = Pt(11)
r1.font.color.rgb = RGBColor(0x00, 0x56, 0x91)

p_rg_meta = doc.add_paragraph()
set_spacing(p_rg_meta, before=0, after=4)
p_rg_meta.add_run("• Judul Publikasi : ").bold = True
p_rg_meta.add_run("Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa: Pencegahan Celah Korupsi Dana Publik di Lingkungan Kampus\n")
p_rg_meta.add_run("• Kategori & Akses : ").bold = True
p_rg_meta.add_run("Preprint / Technical Report (Full-Text Public Available, Lisensi CC BY 4.0)\n")
p_rg_meta.add_run("• DOI Resmi : ").bold = True
r_doi = p_rg_meta.add_run("10.13140/RG.2.2.25792.49927 (https://doi.org/10.13140/RG.2.2.25792.49927)\n")
r_doi.font.color.rgb = RGBColor(0x00, 0x44, 0xCC)
r_doi.underline = True
p_rg_meta.add_run("• Tautan Publikasi : ").bold = True
r_link = p_rg_meta.add_run("https://www.researchgate.net/publication/417559862_Transparansi_Pengelolaan_Donasi_Kemanusiaan_pada_Organisasi_Mahasiswa_Pencegahan_Celah_Korupsi_Dana_Publik_di_Lingkungan_Kampus")
r_link.font.color.rgb = RGBColor(0x00, 0x44, 0xCC)
r_link.underline = True

# Add Screenshot ResearchGate
rg_img_path = "work/rg_crop.png"
if os.path.exists(rg_img_path):
    p_img1 = doc.add_paragraph()
    set_spacing(p_img1, before=2, after=2)
    p_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_picture(rg_img_path, width=Inches(5.0))
    p_cap1 = doc.add_paragraph()
    set_spacing(p_cap1, before=1, after=0)
    p_cap1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap1 = p_cap1.add_run("Gambar 1. Tangkapan Layar Publikasi Resmi di ResearchGate Lengkap dengan DOI dan Akses Terbuka")
    r_cap1.font.size = Pt(8)
    r_cap1.font.italic = True

# SECTION 2: KUMPARAN (MEDIA MASSA)
doc.add_page_break()

p_sec2 = doc.add_paragraph()
set_spacing(p_sec2, before=4, after=2)
r2 = p_sec2.add_run("2. Publikasi Opini Populer Media Massa — Kumparan.com (Status: SUBMITTED)")
r2.bold = True
r2.font.size = Pt(11)
r2.font.color.rgb = RGBColor(0x00, 0x56, 0x91)

p_kum_meta = doc.add_paragraph()
set_spacing(p_kum_meta, before=0, after=4)
p_kum_meta.add_run("• Judul Esai Opini : ").bold = True
p_kum_meta.add_run("Menambal Celah Rekening Pribadi: Mengapa Donasi Mahasiswa Butuh Open Ledger?\n")
p_kum_meta.add_run("• Media Publikasi : ").bold = True
p_kum_meta.add_run("Kumparan.com (Kanal News & Opini Mahasiswa)\n")
p_kum_meta.add_run("• Penulis & Kontributor : ").bold = True
p_kum_meta.add_run("Muhammad Al Qarnie & Kelompok 1 S1 Teknik Komputer Telkom University\n")
p_kum_meta.add_run("• Status Keterbitan : ").bold = True
p_kum_meta.add_run("Submitted (Dalam Antrean Kurasi Redaksi / Dimoderasi)")

# Add Screenshot Kumparan
kum_img_path = "work/kumparan_screenshot.png"
if os.path.exists(kum_img_path):
    p_img2 = doc.add_paragraph()
    set_spacing(p_img2, before=2, after=2)
    p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_picture(kum_img_path, width=Inches(5.8))
    p_cap2 = doc.add_paragraph()
    set_spacing(p_cap2, before=1, after=8)
    p_cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap2 = p_cap2.add_run("Gambar 2. Bukti Pengiriman Naskah Esai Opini di Portal Media Massa Nasional Kumparan.com")
    r_cap2.font.size = Pt(8)
    r_cap2.font.italic = True

# SECTION 3: POSTER
p_sec3 = doc.add_paragraph()
set_spacing(p_sec3, before=6, after=2)
r3 = p_sec3.add_run("3. Luaran Tambahan: Poster Infografis Proyek Riset PKn")
r3.bold = True
r3.font.size = Pt(11)
r3.font.color.rgb = RGBColor(0x00, 0x56, 0x91)

p_poster_meta = doc.add_paragraph()
set_spacing(p_poster_meta, before=0, after=2)
p_poster_meta.add_run("Sesuai ketentuan silabus tugas Proyek Riset, poster infografis dirancang memuat Latar Belakang Masalah, Metode Riset, Dasar Hukum & Nilai Pancasila, Temuan Empiris Kuesioner (N = 30 Mahasiswa), serta Solusi Digital Open Ledger. Berkas poster beresolusi tinggi disertakan terpisah sebagai kelengkapan penilaian.")

# Save docx
out_docx = "dokumen fix/Bukti_Publikasi_Proyek_Riset_Kelompok 1.docx"
doc.save(out_docx)
print("Saved DOCX:", out_docx)
