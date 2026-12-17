import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

doc_path = "dokumen fix/Tahap 1_Konsep Konten dan Poin Pesan_Kelompok 1.docx"
doc = docx.Document(doc_path)

BLACK = RGBColor(0x00, 0x00, 0x00)

def set_p(p, before=0, after=3, line=1.12, align=WD_ALIGN_PARAGRAPH.LEFT, keep_next=False):
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    pf.keep_with_next = keep_next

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

# Update paragraph P16 slightly or keep intact and append Table 2 cleanly
p_cap = doc.add_paragraph()
set_p(p_cap, before=4, after=2, line=1.1, align=WD_ALIGN_PARAGRAPH.LEFT, keep_next=True)
rcap = p_cap.add_run("Tabel 2. Pembagian Peran Tim Kelompok 1 untuk Pelaksanaan Tahap 2–4")
rcap.bold = True
rcap.font.name = 'Times New Roman'
rcap.font.size = Pt(10)
rcap.font.color.rgb = BLACK

t2 = doc.add_table(rows=4, cols=3)
t2.alignment = WD_TABLE_ALIGNMENT.CENTER
t2.autofit = False
set_bw_table_borders(t2)

widths = [Inches(1.45), Inches(1.85), Inches(3.37)]
headers = ["Sub-Tim", "Anggota & NIM", "Rincian Tugas Utama (Tahap 2–4)"]
rows = [
    [
        "1. Tim Konsep\n& Materi",
        "• Muhammad Al Qarnie\n  (101032330043)\n• Rahmad Hamdi Siregar\n  (101032330026)",
        "Menyusun naskah bicara 6 segmen video, daftar pertanyaan singkat untuk testimoni sasaran, garis besar isi slide PPT (Pertemuan 14), & draf narasi Laporan Kegiatan."
    ],
    [
        "2. Tim Produksi\n& Media",
        "• Daffa Hermansyah\n  (101032330090)\n• Farrel Erza Farandi\n  (101032330169)",
        "Menyiapkan alat rekam (mode landscape 16:9, min. 720p), membuat grafis data N=30 & infografis Donatur Cerdas, menyunting video (maks. 5 menit), & mendesain Poster Kegiatan."
    ],
    [
        "3. Tim Publikasi\n& Dokumentasi",
        "• Ahmad Ghazali El-Faruqi Hsb\n  (101032330080)\n• Muhammad Azhar Ismail\n  (101032300061)",
        "Menghubungi 2–3 mahasiswa sasaran di kampus, mendokumentasikan foto persiapan & sesi testimoni, mengunggah video ke medsos (tag wajib akun Tel-U & SDGs 16), & merekap respons audiens."
    ]
]

set_row_props(t2.rows[0], is_header=True)
for j, txt in enumerate(headers):
    t2.columns[j].width = widths[j]
    t2.rows[0].cells[j].width = widths[j]
    style_bw_cell(t2.rows[0].cells[j], txt, bold=True, size=9.2, keep_next=True)

for i, rdata in enumerate(rows):
    row = t2.rows[i+1]
    set_row_props(row)
    for j, txt in enumerate(rdata):
        row.cells[j].width = widths[j]
        style_bw_cell(row.cells[j], txt, bold=(j==0), size=9.0)

p_note = doc.add_paragraph()
set_p(p_note, before=5, after=0, line=1.12, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
rn1 = p_note.add_run("Catatan Kolektif: ")
rn1.bold = True
rn1.font.name = 'Times New Roman'
rn1.font.size = Pt(10)
rn1.font.color.rgb = BLACK
rn2 = p_note.add_run(
    "Sesuai ketentuan video akhir proyek sosial, seluruh 6 anggota Kelompok 1 tetap wajib tampil bergantian "
    "dalam rekaman video (khususnya pada bagian penyampaian materi inti atau testimoni refleksi masing-masing mahasiswa)."
)
rn2.font.name = 'Times New Roman'
rn2.font.size = Pt(10)
rn2.font.color.rgb = BLACK

out_path = "dokumen fix/Tahap 1_Konsep Konten dan Pembagian Peran_Kelompok 1.docx"
doc.save(out_path)
print("Saved Tahap 1 DOCX with Table 2 successfully:", out_path)
