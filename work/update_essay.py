import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=30, bottom=30, left=50, right=50):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}/>')
    borders = {'top': top, 'bottom': bottom, 'left': left, 'right': right}
    for border_name, border_style in borders.items():
        if border_style:
            val = border_style.get('val', 'single')
            sz = border_style.get('sz', '4')
            space = border_style.get('space', '0')
            color = border_style.get('color', 'auto')
            el = parse_xml(f'<w:{border_name} {nsdecls("w")} w:val="{val}" w:sz="{sz}" w:space="{space}" w:color="{color}"/>')
            tcBorders.append(el)
        else:
            el = parse_xml(f'<w:{border_name} {nsdecls("w")} w:val="none"/>')
            tcBorders.append(el)
    tcPr.append(tcBorders)

def add_footer_page_number(doc):
    for s in doc.sections:
        s.different_first_page_header_footer = True
        footer = s.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fp.paragraph_format.space_before = Pt(0)
        fp.paragraph_format.space_after = Pt(0)
        
        fldChar1 = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
        fp._p.append(fldChar1)
        for r in fp.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)

def build_paper():
    doc = docx.Document()
    
    # Page setup - A4, exactly 1-inch margins
    for section in doc.sections:
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.header_distance = Inches(0.5)
        section.footer_distance = Inches(0.5)
        
    add_footer_page_number(doc)
    
    # Configure Normal Style
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)
    normal_style.paragraph_format.line_spacing = 1.0
    normal_style.paragraph_format.space_before = Pt(0)
    normal_style.paragraph_format.space_after = Pt(3)
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # ===========================================================================
    # PAGE 1: COVER LENGKAP DENGAN DATA MAHASISWA & PRODI
    # ===========================================================================
    p1 = doc.add_paragraph()
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(6)
    p1.paragraph_format.space_after = Pt(14)
    p1.paragraph_format.first_line_indent = Inches(0)
    r1 = p1.add_run("ESAI PROYEK RISET")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(12)
    r1.font.bold = True

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(28)
    p_title.paragraph_format.line_spacing = 1.15
    p_title.paragraph_format.first_line_indent = Inches(0)
    r_title = p_title.add_run(
        "Normalisasi Joki Tugas di Kalangan Mahasiswa: Pelanggaran Sila Kedua dan Sila Kelima Pancasila serta Ancaman Budaya Antikorupsi"
    )
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(12)
    r_title.font.bold = True

    # Logo Telkom University
    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(0)
    p_logo.paragraph_format.space_after = Pt(32)
    p_logo.paragraph_format.first_line_indent = Inches(0)
    if os.path.exists("telkom_logo.png"):
        p_logo.add_run().add_picture("telkom_logo.png", width=Inches(2.3))
    else:
        p_logo.add_run("[LOGO TELKOM UNIVERSITY]")

    p_req = doc.add_paragraph()
    p_req.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_req.paragraph_format.space_before = Pt(0)
    p_req.paragraph_format.space_after = Pt(16)
    p_req.paragraph_format.first_line_indent = Inches(0)
    r_req1 = p_req.add_run("Disusun untuk memenuhi tugas Proyek Riset\n")
    r_req1.font.name = "Times New Roman"
    r_req1.font.size = Pt(12)
    r_req2 = p_req.add_run("Mata Kuliah: Pendidikan Kewarganegaraan")
    r_req2.font.name = "Times New Roman"
    r_req2.font.size = Pt(12)

    # Identitas Kelompok 1 Lengkap
    p_grp = doc.add_paragraph()
    p_grp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_grp.paragraph_format.space_before = Pt(0)
    p_grp.paragraph_format.space_after = Pt(30)
    p_grp.paragraph_format.line_spacing = 1.15
    p_grp.paragraph_format.first_line_indent = Inches(0)
    r_grp_title = p_grp.add_run("Disusun oleh Kelompok 1:\n")
    r_grp_title.font.name = "Times New Roman"
    r_grp_title.font.size = Pt(12)
    r_grp_title.font.bold = True
    
    members_text = (
        "Rahmad Hamdi Siregar (101032330026)\n"
        "Muhammad Al Qarnie (101032330043)\n"
        "Daffa Hermansyah (101032330090)\n"
        "Muhammad Azhar Ismail (101032300061)\n"
        "Ahmad Ghazali El-Faruqi Hsb (101032330080)\n"
        "Farrel Erza Farandi (101032330169)"
    )
    r_members = p_grp.add_run(members_text)
    r_members.font.name = "Times New Roman"
    r_members.font.size = Pt(12)

    # Identitas Prodi, Fakultas, Kampus Lengkap
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(0)
    p_inst.paragraph_format.space_after = Pt(0)
    p_inst.paragraph_format.line_spacing = 1.15
    p_inst.paragraph_format.first_line_indent = Inches(0)
    inst_text = (
        "Program Studi S1 Teknik Komputer\n"
        "Fakultas Teknik Elektro\n"
        "Telkom University\n"
        "Bandung\n"
        "2026"
    )
    r_inst = p_inst.add_run(inst_text)
    r_inst.font.name = "Times New Roman"
    r_inst.font.size = Pt(12)

    # PAGE BREAK TO PAGE 2
    doc.add_page_break()

    # ===========================================================================
    # PAGE 2: RINGKASAN, LATAR BELAKANG MASALAH, CARA PENGAMBILAN DATA
    # ===========================================================================
    p_h_ring = doc.add_paragraph()
    p_h_ring.paragraph_format.space_before = Pt(0)
    p_h_ring.paragraph_format.space_after = Pt(2)
    p_h_ring.paragraph_format.first_line_indent = Inches(0)
    p_h_ring.paragraph_format.keep_with_next = True
    r = p_h_ring.add_run("Ringkasan")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    p_ring_body = doc.add_paragraph()
    p_ring_body.paragraph_format.first_line_indent = Inches(0.4)
    p_ring_body.paragraph_format.space_after = Pt(4)
    r = p_ring_body.add_run(
        "Praktik joki tugas di kalangan mahasiswa melanggar etika Pancasila dan memicu korupsi akademik. Pencegahan terstruktur melalui pakta integritas, bimbingan sebaya, dan kanal pelaporan aman harus segera diterapkan."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    p_h_latar = doc.add_paragraph()
    p_h_latar.paragraph_format.space_before = Pt(3)
    p_h_latar.paragraph_format.space_after = Pt(2)
    p_h_latar.paragraph_format.first_line_indent = Inches(0)
    p_h_latar.paragraph_format.keep_with_next = True
    r = p_h_latar.add_run("Latar Belakang Masalah")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    p_latar1 = doc.add_paragraph()
    p_latar1.paragraph_format.first_line_indent = Inches(0.4)
    p_latar1.paragraph_format.space_after = Pt(2)
    r = p_latar1.add_run(
        "Dalam beberapa waktu terakhir, media sosial di Indonesia diramaikan oleh maraknya penawaran jasa joki tugas kuliah, pengerjaan makalah, hingga skripsi yang diiklankan secara terbuka di platform X (Twitter) dan Telegram (Yoanda et al., 2025; Yustika & Karsidi, 2025). Akun penyedia jasa joki beroperasi menyerupai bisnis profesional dengan ribuan pengikut, memajang testimoni pelanggan, dan menawarkan garansi nilai tinggi. Fenomena ini viral dan menuai keprihatinan luas karena dilakukan secara terbuka tanpa ada rasa bersalah."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    p_latar2 = doc.add_paragraph()
    p_latar2.paragraph_format.first_line_indent = Inches(0.4)
    p_latar2.paragraph_format.space_after = Pt(2)
    r = p_latar2.add_run(
        "Kami memilih judul ini karena fenomena perjokian terjadi di sekitar kita dan mengalami normalisasi sosial. Joki tugas tidak lagi dipandang sebagai pelanggaran akademik, melainkan 'bantuan berbayar' yang lumrah. Masalah ini bukan kasus kecil. Berdasarkan temuan Survei Penilaian Integritas (SPI) Pendidikan KPK, praktik joki tugas akhir dan skripsi dilaporkan oleh 43% responden dan ditemukan di 91% perguruan tinggi di Indonesia (KPK, 2023). Selain itu, 50% responden melaporkan menyontek saat ujian di 94% kampus. Angka ini membuktikan bahwa integritas akademik mahasiswa sedang mengalami krisis."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    p_latar3 = doc.add_paragraph()
    p_latar3.paragraph_format.first_line_indent = Inches(0.4)
    p_latar3.paragraph_format.space_after = Pt(2.5)
    r = p_latar3.add_run(
        "Tujuan tulisan ini ada tiga: (1) menyajikan fakta keterbukaan industri joki tugas, (2) menganalisisnya dengan nilai Pancasila dan konsep korupsi akademik, dan (3) mengusulkan langkah pencegahan. Urgensinya jelas: joki tugas bukan sekadar malas. Ia merendahkan martabat budi pekerti dan membiasakan jalan pintas curang. Jika dibiarkan, kebiasaan ini menjadi bibit korupsi saat mahasiswa kelak bekerja. Isu ini juga sejalan dengan tema Civic Integrity dan SDGs 16 (perdamaian, keadilan, dan kelembagaan yang tangguh)."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    # CARA PENGAMBILAN DATA (BERSIH DENGAN PENOMORAN)
    p_h_met = doc.add_paragraph()
    p_h_met.paragraph_format.space_before = Pt(3)
    p_h_met.paragraph_format.space_after = Pt(1.5)
    p_h_met.paragraph_format.first_line_indent = Inches(0)
    p_h_met.paragraph_format.keep_with_next = True
    r = p_h_met.add_run("Cara Pengambilan Data")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    p_met_intro = doc.add_paragraph()
    p_met_intro.paragraph_format.first_line_indent = Inches(0.4)
    p_met_intro.paragraph_format.space_after = Pt(1.5)
    r = p_met_intro.add_run("Kami memakai empat cara dalam pengambilan data yaitu :")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    # 1. Dokumentasi
    p_d1 = doc.add_paragraph()
    p_d1.paragraph_format.first_line_indent = Inches(0.4)
    p_d1.paragraph_format.space_before = Pt(1.5)
    p_d1.paragraph_format.space_after = Pt(1.5)
    p_d1.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r1 = p_d1.add_run("1. Dokumentasi: ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11.5)
    r1.font.bold = True
    r2 = p_d1.add_run(
        "Mengumpulkan bukti publik tangkapan layar promosi akun joki di media sosial X, katalog harga di Telegram, serta contoh format pemesanan dan testimoni yang dipajang secara terbuka oleh penyedia jasa. Setiap data dicek silang dengan tetap menjaga etika dan menyamarkan identitas akun."
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    # 2. Kajian Pustaka
    p_d2 = doc.add_paragraph()
    p_d2.paragraph_format.first_line_indent = Inches(0.4)
    p_d2.paragraph_format.space_before = Pt(1.5)
    p_d2.paragraph_format.space_after = Pt(1.5)
    p_d2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r1 = p_d2.add_run("2. Kajian Pustaka: ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11.5)
    r1.font.bold = True
    r2 = p_d2.add_run(
        "Laporan resmi SPI Pendidikan KPK (2023), buku ajar Pendidikan Kewarganegaraan (Kemenristekdikti, 2016), UU No. 20 Tahun 2003 tentang Sisdiknas, dan Permendikbudristek No. 53 Tahun 2023."
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    # 3. Kuesioner Daring (Google Form)
    p_d3_gf = doc.add_paragraph()
    p_d3_gf.paragraph_format.first_line_indent = Inches(0.4)
    p_d3_gf.paragraph_format.space_before = Pt(1.5)
    p_d3_gf.paragraph_format.space_after = Pt(1.5)
    p_d3_gf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r1 = p_d3_gf.add_run("3. Kuesioner Daring (Google Form): ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11.5)
    r1.font.bold = True
    r2 = p_d3_gf.add_run(
        "Menjaring data kuantitatif persepsi mahasiswa mengenai frekuensi melihat penawaran joki di media sosial, jenis tugas yang paling sering dijokikan, serta faktor pendorong utama secara acak dan anonim."
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    # 4. Wawancara
    p_d3 = doc.add_paragraph()
    p_d3.paragraph_format.first_line_indent = Inches(0.4)
    p_d3.paragraph_format.space_before = Pt(1.5)
    p_d3.paragraph_format.space_after = Pt(1)
    p_d3.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r1 = p_d3.add_run("4. Wawancara: ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11.5)
    r1.font.bold = True
    r2 = p_d3.add_run(
        "Narasumber: mahasiswa pengguna/pengamat joki dan dosen pengampu. Etika: meminta izin, merahasiakan identitas, dan tidak merekam tanpa izin. Panduan pertanyaan:"
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    questions = [
        "a. Apa alasan utama mahasiswa menggunakan atau memaklumi jasa joki tugas?",
        "b. Di mana batas etis antara belajar bersama teman dengan membayar joki?",
        "c. Apakah ada rasa bersalah atau takut sanksi saat memakai jasa joki?",
        "d. Bagaimana cara dosen mendeteksi tugas yang dikerjakan pihak ketiga?",
        "e. Apa langkah nyata yang perlu dibuat kampus agar joki tidak berulang?"
    ]
    for q in questions:
        p_q = doc.add_paragraph()
        p_q.paragraph_format.left_indent = Inches(0.4)
        p_q.paragraph_format.first_line_indent = Inches(0)
        p_q.paragraph_format.space_after = Pt(0.5)
        r = p_q.add_run(q)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)
        r = p_q.add_run(q)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11.5)

    # PAGE BREAK TO PAGE 3
    doc.add_page_break()

    # ===========================================================================
    # PAGE 3: ANALISA (HASIL DATA & NILAI PANCASILA)
    # ===========================================================================
    p_h_ana = doc.add_paragraph()
    p_h_ana.paragraph_format.space_before = Pt(0)
    p_h_ana.paragraph_format.space_after = Pt(2)
    p_h_ana.paragraph_format.first_line_indent = Inches(0)
    p_h_ana.paragraph_format.keep_with_next = True
    r = p_h_ana.add_run("Analisa :")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    p_h_hdata = doc.add_paragraph()
    p_h_hdata.paragraph_format.space_before = Pt(2)
    p_h_hdata.paragraph_format.space_after = Pt(2)
    p_h_hdata.paragraph_format.first_line_indent = Inches(0)
    p_h_hdata.paragraph_format.keep_with_next = True
    r = p_h_hdata.add_run("A. Hasil Data")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    num_data = [
        ("1. Waktu dan media: ", "promosi joki aktif setiap hari di platform X, Instagram, dan Telegram, dengan lonjakan permintaan menjelang masa UTS, UAS, dan batas akhir skripsi (Yoanda et al., 2025)."),
        ("2. Pihak terlibat: ", "mahasiswa aktif sebagai pemesan, serta penyedia joki dari kalangan mahasiswa senior, alumni, hingga agensi komersial terorganisir."),
        ("3. Motif dan celah: ", "tekanan mempertahankan IPK tinggi untuk beasiswa, manajemen waktu buruk, serta minimnya wadah bertanya tugas di hari biasa karena bimbingan lab/himpunan hanya ada musiman saat UTS/UAS (Sagoro, 2013)."),
        ("4. Modus dan tarif: ", "tarif tugas esai berkisar Rp 25.000–Rp 75.000; tugas analisis/koding berkisar Rp 100.000–Rp 300.000; dan skripsi berkisar Rp 1.500.000–Rp 4.500.000 dengan jaminan lolos Turnitin memakai teknik parafrase manipulatif."),
        ("5. Temuan KPK: ", "data SPI Pendidikan KPK membuktikan perjokian dan kecurangan akademik telah meluas di mayoritas kampus.")
    ]
    for b_title, b_desc in num_data:
        p_b = doc.add_paragraph()
        p_b.paragraph_format.left_indent = Inches(0.2)
        p_b.paragraph_format.first_line_indent = Inches(-0.2)
        p_b.paragraph_format.space_after = Pt(1.5)
        r1 = p_b.add_run(b_title)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(11.5)
        r1.font.bold = True
        r2 = p_b.add_run(b_desc)
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(11.5)

    # Tabel 1
    p_tbl_title = doc.add_paragraph()
    p_tbl_title.paragraph_format.space_before = Pt(2)
    p_tbl_title.paragraph_format.space_after = Pt(1.5)
    p_tbl_title.paragraph_format.first_line_indent = Inches(0)
    p_tbl_title.paragraph_format.keep_with_next = True
    r = p_tbl_title.add_run("Tabel 1. Data Praktik Kecurangan Akademik di Perguruan Tinggi (KPK, 2023)")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.bold = True

    table_kpk = doc.add_table(rows=5, cols=3)
    table_kpk.alignment = WD_TABLE_ALIGNMENT.CENTER
    kpk_headers = ["Jenis Kecurangan", "Laporan Responden", "Sebaran Satuan Pendidikan"]
    kpk_data = [
        ("Joki Tugas Akhir & Skripsi", "43% responden Dikti", "Ditemukan di 91% kampus"),
        ("Menyontek Saat Ujian", "50% responden Dikti", "Tersebar di 94% kampus"),
        ("Plagiarisme Karya Ilmiah", "48% responden Dikti", "Ditemukan di 93% kampus"),
        ("Kompromi Teman (Takut Tolak Curang)", "18% responden Dikti", "Terjadi di 71% kampus")
    ]
    
    hdr_cells = table_kpk.rows[0].cells
    for i, h_text in enumerate(kpk_headers):
        hdr_cells[i].text = h_text
        set_cell_background(hdr_cells[i], "E2E8F0")
        set_cell_margins(hdr_cells[i], top=30, bottom=30, left=40, right=40)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.name = "Times New Roman"
            run.font.size = Pt(9.5)
            run.font.bold = True
            
    col_w_k = [Inches(2.5), Inches(2.1), Inches(1.67)]
    for r_idx, row_items in enumerate(kpk_data):
        row = table_kpk.rows[r_idx + 1]
        for c_idx, text_val in enumerate(row_items):
            cell = row.cells[c_idx]
            cell.width = col_w_k[c_idx]
            cell.text = text_val
            set_cell_margins(cell, top=20, bottom=20, left=40, right=40)
            set_cell_borders(cell, 
                             top={'val': 'single', 'sz': '4', 'color': '000000'},
                             bottom={'val': 'single', 'sz': '4', 'color': '000000'},
                             left={'val': 'single', 'sz': '4', 'color': '000000'},
                             right={'val': 'single', 'sz': '4', 'color': '000000'})
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx > 0 else WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(9)

    p_h_panc = doc.add_paragraph()
    p_h_panc.paragraph_format.space_before = Pt(3)
    p_h_panc.paragraph_format.space_after = Pt(1.5)
    p_h_panc.paragraph_format.first_line_indent = Inches(0)
    p_h_panc.paragraph_format.keep_with_next = True
    r = p_h_panc.add_run("B. Analisis dengan Nilai Pancasila")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    p_panc_intro = doc.add_paragraph()
    p_panc_intro.paragraph_format.first_line_indent = Inches(0.4)
    p_panc_intro.paragraph_format.space_after = Pt(2)
    r = p_panc_intro.add_run(
        "Pancasila adalah dasar negara, pandangan hidup (Weltanschauung), dan ideologi bangsa Indonesia. Setiap sila memuat nilai yang menjadi aturan dan norma hidup bersama (Kaelan, 2018). Sebagai ideologi, Pancasila tidak cukup dihafal. Ia harus tampak dalam perilaku sehari-hari, termasuk dalam kejujuran akademik di kampus."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11.5)

    p_sila2 = doc.add_paragraph()
    p_sila2.paragraph_format.first_line_indent = Inches(0.4)
    p_sila2.paragraph_format.space_after = Pt(1.5)
    r1 = p_sila2.add_run("Sila kedua. ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11.5)
    r1.font.bold = True
    r2 = p_sila2.add_run(
        "Sila “Kemanusiaan yang Adil dan Beradab” menuntut kita menjunjung tinggi budi pekerti, kejujuran budi, dan adab intelektual (KPK, 2020; Yustika & Karsidi, 2025). Kasus joki melanggar sila ini dalam empat hal:"
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    sila2_pts = [
        "1. Martabat diabaikan. Mahasiswa merendahkan akal budinya dengan membeli karya orang lain.",
        "2. Tidak beradab. Menyerahkan karya pihak ketiga atas nama diri sendiri adalah kebohongan intelektual.",
        "3. Mematikan kemandirian. Mahasiswa kehilangan proses olah pikir yang mengasah karakter.",
        "4. Empati rendah. Mahasiswa bersikap egois dan pragmatis demi mengejar nilai semu."
    ]
    for pt in sila2_pts:
        p_pt = doc.add_paragraph()
        p_pt.paragraph_format.left_indent = Inches(0.35)
        p_pt.paragraph_format.first_line_indent = Inches(0)
        p_pt.paragraph_format.space_after = Pt(1)
        r = p_pt.add_run(pt)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)

    p_sila5 = doc.add_paragraph()
    p_sila5.paragraph_format.first_line_indent = Inches(0.4)
    p_sila5.paragraph_format.space_before = Pt(1.5)
    p_sila5.paragraph_format.space_after = Pt(1.5)
    r1 = p_sila5.add_run("Sila kelima. ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11.5)
    r1.font.bold = True
    r2 = p_sila5.add_run(
        "Sila “Keadilan Sosial bagi Seluruh Rakyat Indonesia” menuntut keadilan dan meritokrasi. Joki mencederai keadilan dalam tiga hal:"
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    sila5_pts = [
        "1. Tidak adil bagi mahasiswa jujur. Mahasiswa mandiri berisiko kalah nilai dari pengguna joki.",
        "2. Ketimpangan uang. Mahasiswa berduit membeli nilai A tanpa bersusah payah belajar.",
        "3. Merusak persaingan sehat. Prestasi palsu merebut hak beasiswa dan peluang kerja dari mahasiswa jujur."
    ]
    for pt in sila5_pts:
        p_pt = doc.add_paragraph()
        p_pt.paragraph_format.left_indent = Inches(0.35)
        p_pt.paragraph_format.first_line_indent = Inches(0)
        p_pt.paragraph_format.space_after = Pt(1)
        r = p_pt.add_run(pt)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)

    # PAGE BREAK TO PAGE 4
    doc.add_page_break()

    # ===========================================================================
    # PAGE 4: DASAR HUKUM, PENILAIAN KAMI, REKOMENDASI, KESIMPULAN, DAFTAR PUSTAKA
    # ===========================================================================
    p_hukum_title = doc.add_paragraph()
    p_hukum_title.paragraph_format.space_before = Pt(0)
    p_hukum_title.paragraph_format.space_after = Pt(2.5)
    p_hukum_title.paragraph_format.first_line_indent = Inches(0.4)
    r1 = p_hukum_title.add_run("Dasar hukum : ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(12)
    r1.font.bold = True
    r2 = p_hukum_title.add_run(
        "UUD 1945 Pasal 31 ayat (3) memandatkan pendidikan yang mencerdaskan dan berakhlak mulia. UU No. 20 Tahun 2003 (Sisdiknas) Pasal 25 ayat (2) dan Pasal 70 melarang karya jiplakan atau hasil karya pihak lain untuk meraih gelar dengan ancaman pidana penjara 2 tahun atau denda Rp 200 juta serta pencabutan gelar kesarjanaan. Permendikbudristek No. 53 Tahun 2023 juga mewajibkan perguruan tinggi menjamin penjaminan mutu dan integritas akademik."
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    p_pen = doc.add_paragraph()
    p_pen.paragraph_format.space_before = Pt(3)
    p_pen.paragraph_format.space_after = Pt(2.5)
    p_pen.paragraph_format.first_line_indent = Inches(0.4)
    p_pen.paragraph_format.keep_with_next = True
    r1 = p_pen.add_run("Penilaian kami\n")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(12)
    r1.font.bold = True
    r2 = p_pen.add_run(
        "Penanganan joki di kampus saat ini masih sebatas sanksi pasif dalam buku kode etik yang jarang ditegakkan karena dosen sulit membuktikan tugas joki. Padahal Pancasila menuntut pencegahan nyata, bukan hanya aturan tertulis. Mahasiswa terdorong memakai joki karena asesmen dosen sering hanya menilai berkas tertulis (submission-based) tanpa menguji pemahaman secara langsung. Tekanan IPK untuk beasiswa juga memperparah keadaan. Namun, kompromi integritas demi nilai instan adalah bibit suap dan korupsi kerah putih di masa depan. Kampus harus membangun pencegahan sistemik yang memutus permintaan dan penawaran joki."
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    p_rek = doc.add_paragraph()
    p_rek.paragraph_format.space_before = Pt(3)
    p_rek.paragraph_format.space_after = Pt(2.5)
    p_rek.paragraph_format.first_line_indent = Inches(0.4)
    p_rek.paragraph_format.keep_with_next = True
    r1 = p_rek.add_run("Rekomendasi\n")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(12)
    r1.font.bold = True
    r2 = p_rek.add_run(
        "(1) Pengesahan Pakta Integritas Akademik digital pada kontrak kuliah awal semester, dengan sanksi pembatalan nilai hingga skorsing bagi pemesan dan penyedia joki. (2) Redesain evaluasi dosen menjadi asesmen berbasis proses (seperti tanya jawab lisan acak atau presentasi tugas) yang tidak bisa diwakilkan joki. (3) Pembentukan program bimbingan sebaya ('Klinik Belajar Mandiri' / peer-tutoring) di bawah Himpunan Mahasiswa Jurusan (HMJ) untuk mendampingi mahasiswa kesulitan secara gratis dan legal. (4) Pembentukan kanal pelaporan (whistleblowing system) anonim yang aman di tingkat program studi untuk memutus sindikat joki. (5) Sosialisasi budaya antikorupsi dan nilai Pancasila secara berkala dalam kegiatan kemahasiswaan dan PKKMB."
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    p_kes = doc.add_paragraph()
    p_kes.paragraph_format.space_before = Pt(3)
    p_kes.paragraph_format.space_after = Pt(2.5)
    p_kes.paragraph_format.first_line_indent = Inches(0.4)
    p_kes.paragraph_format.keep_with_next = True
    r1 = p_kes.add_run("Kesimpulan\n")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(12)
    r1.font.bold = True
    r2 = p_kes.add_run(
        "Praktik joki tugas bertentangan dengan Sila Kedua dan Sila Kelima Pancasila karena merusak adab kejujuran intelektual, mencederai rasa keadilan mahasiswa jujur, dan menanam bibit korupsi skala mikro. Fenomena ini telah menjadi krisis integritas sistemik di 91% perguruan tinggi Indonesia. Kampus tidak boleh diam. Pencegahan harus diperkuat melalui pakta integritas di kelas, asesmen proses oleh dosen, bimbingan belajar sebaya oleh HMJ, dan kanal pelaporan yang aman. Dengan begitu, nilai Pancasila dan budaya antikorupsi hadir dalam perilaku nyata mahasiswa, bukan hanya menjadi teori di ruang kelas."
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    p_h_dp = doc.add_paragraph()
    p_h_dp.paragraph_format.space_before = Pt(4)
    p_h_dp.paragraph_format.space_after = Pt(2)
    p_h_dp.paragraph_format.first_line_indent = Inches(0)
    p_h_dp.paragraph_format.keep_with_next = True
    r = p_h_dp.add_run("Daftar Pustaka")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    refs_page4 = [
        "Bretag, T., Harper, R., Burton, M., Ellis, C., Newton, P., & Rozenberg, P. (2019). Contract cheating: A survey of Australian higher education students. Studies in Higher Education, 44(11), 1837–1856. https://doi.org/10.1080/03075079.2018.1462788",
        "Kaelan. (2018). Pendidikan Kewarganegaraan untuk Perguruan Tinggi (Edisi Revisi). Yogyakarta: Penerbit Paradigma.",
        "Kementerian Pendidikan, Kebudayaan, Riset, dan Teknologi. (2023). Peraturan Menteri Pendidikan, Kebudayaan, Riset, dan Teknologi Nomor 53 Tahun 2023 tentang Penjaminan Mutu Pendidikan Tinggi. Jakarta: Kemendikbudristek.",
        "Kementerian Riset, Teknologi, dan Pendidikan Tinggi. (2016). Pendidikan Kewarganegaraan untuk Perguruan Tinggi. Jakarta: Ditjen Belmawa Kemenristekdikti RI.",
        "Komisi Pemberantasan Korupsi. (2020). Panduan Pembelajaran Pendidikan Antikorupsi untuk Perguruan Tinggi. Jakarta: Direktorat Pendidikan dan Pelayanan Masyarakat KPK RI.",
        "Komisi Pemberantasan Korupsi. (2023). Laporan Hasil Survei Penilaian Integritas (SPI) Pendidikan 2023: Memotret Karakter Integritas di Satuan Pendidikan. Jakarta: KPK RI."
    ]
    for ref in refs_page4:
        p_r = doc.add_paragraph()
        p_r.paragraph_format.left_indent = Inches(0.3)
        p_r.paragraph_format.first_line_indent = Inches(-0.3)
        p_r.paragraph_format.space_after = Pt(1.5)
        r = p_r.add_run(ref)
        r.font.name = "Times New Roman"
        r.font.size = Pt(9)

    # PAGE BREAK TO PAGE 5
    doc.add_page_break()

    # ===========================================================================
    # PAGE 5: LANJUTAN DAFTAR PUSTAKA & LAMPIRAN ESSAY (POSTER)
    # ===========================================================================
    refs_page5 = [
        "McCabe, D. L., Butterfield, K. D., & Treviño, L. K. (2012). Cheating in college: Why students do it and what educators can do about it. Baltimore: Johns Hopkins University Press.",
        "Republik Indonesia. (2003). Undang-Undang Republik Indonesia Nomor 20 Tahun 2003 tentang Sistem Pendidikan Nasional. Lembaran Negara RI Tahun 2003 Nomor 78.",
        "Sagoro, E. M. (2013). Pensinergian mahasiswa, dosen, dan lembaga dalam pencegahan kecurangan akademik mahasiswa akuntansi. Jurnal Pendidikan Akuntansi Indonesia, 11(2), 54–67. https://doi.org/10.21831/jpai.v11i2.1691",
        "Undang-Undang Dasar Negara Republik Indonesia Tahun 1945.",
        "United Nations. (2015). Transforming our world: The 2030 Agenda for Sustainable Development (Goal 16: Peace, Justice, and Strong Institutions). New York: UN Publishing.",
        "Yoanda, I. S., Rafni, A., Hasrul, & Bakhtiar, Y. (2025). Fenomena praktik joki tugas mata kuliah PPkn pada kalangan mahasiswa di aplikasi Twitter. Jurnal Pendidikan Tambusai, 9(1), 3409–3417. https://doi.org/10.31004/jptam.v9i1.25665",
        "Yustika, N., & Karsidi, R. (2025). Fenomena joki tugas mahasiswa di ruang digital: Studi netnografi grup Telegram. Jurnal Diskursus Pendidikan Sosiologi, 3(2), 112–126. http://journal.unj.ac.id/unj/index.php/jdps"
    ]
    for ref in refs_page5:
        p_r = doc.add_paragraph()
        p_r.paragraph_format.left_indent = Inches(0.3)
        p_r.paragraph_format.first_line_indent = Inches(-0.3)
        p_r.paragraph_format.space_after = Pt(1.5)
        r = p_r.add_run(ref)
        r.font.name = "Times New Roman"
        r.font.size = Pt(9)

    p_lamp_title = doc.add_paragraph()
    p_lamp_title.paragraph_format.space_before = Pt(6)
    p_lamp_title.paragraph_format.space_after = Pt(3)
    p_lamp_title.paragraph_format.first_line_indent = Inches(0)
    p_lamp_title.paragraph_format.keep_with_next = True
    r = p_lamp_title.add_run("Lampiran Essay")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    # Gambar Poster Joki
    p_poster = doc.add_paragraph()
    p_poster.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_poster.paragraph_format.space_before = Pt(0)
    p_poster.paragraph_format.space_after = Pt(0)
    p_poster.paragraph_format.first_line_indent = Inches(0)
    if os.path.exists("poster_joki.png"):
        p_poster.add_run().add_picture("poster_joki.png", width=Inches(3.7))

    output_path = os.path.join("dokumen blum fix", "Artikel_Riset_PKn_Normalisasi_Joki_Tugas_Civic_Integrity.docx")
    doc.save(output_path)
    print(f"Updated document successfully saved at: {output_path}")

if __name__ == "__main__":
    build_paper()
