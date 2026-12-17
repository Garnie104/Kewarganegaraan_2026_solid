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

def set_cell_margins(cell, top=20, bottom=20, left=40, right=40):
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
    normal_style.paragraph_format.space_after = Pt(2)
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # ===========================================================================
    # PAGE 1: COVER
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
    p_title.paragraph_format.space_after = Pt(24)
    p_title.paragraph_format.line_spacing = 1.15
    p_title.paragraph_format.first_line_indent = Inches(0)
    r_title = p_title.add_run(
        "Transparansi dan Digitalisasi Akuntabilitas Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa: Pencegahan Celah Korupsi Dana Publik\n(Studi Kasus ASTACALA Telkom University)"
    )
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(12)
    r_title.font.bold = True

    # Logo
    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(0)
    p_logo.paragraph_format.space_after = Pt(24)
    p_logo.paragraph_format.first_line_indent = Inches(0)
    if os.path.exists("telkom_logo.png"):
        p_logo.add_run().add_picture("telkom_logo.png", width=Inches(1.85))

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(18)
    p_sub.paragraph_format.line_spacing = 1.15
    p_sub.paragraph_format.first_line_indent = Inches(0)
    r_sub = p_sub.add_run("Disusun untuk memenuhi tugas Proyek Riset\nMata Kuliah: Pendidikan Kewarganegaraan")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(12)

    p_grp = doc.add_paragraph()
    p_grp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_grp.paragraph_format.space_before = Pt(0)
    p_grp.paragraph_format.space_after = Pt(26)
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
    # PAGE 2: RINGKASAN, LATAR BELAKANG, CARA PENGAMBILAN DATA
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
    p_ring_body.paragraph_format.space_after = Pt(2.5)
    r = p_ring_body.add_run(
        "Pengelolaan donasi kemanusiaan ormawa menuntut transparansi demi mencegah kerawanan korupsi dana publik. Digitalisasi pembukuan real-time dan nilai Pancasila menegakkan integritas amanah donatur serta keadilan sosial korban bencana."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    p_h_latar = doc.add_paragraph()
    p_h_latar.paragraph_format.space_before = Pt(1.5)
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
        "Aksi tanggap darurat bencana dan penggalangan donasi sosial merupakan wujud nyata kepedulian sivik mahasiswa yang kerap digerakkan oleh organisasi mahasiswa (ormawa), seperti perhimpunan pecinta alam ASTACALA Telkom University. Ketika bencana melanda, ormawa bergerak cepat menghimpun dana masyarakat melalui transfer perbankan, dompet digital, dan posko terbuka. Namun, pengelolaan donasi sukarela di lingkungan kampus kerap menghadapi kendala tata kelola (governance), sistem pencatatan manual, dan lambatnya transparansi pelaporan mutasi dana kepada donatur (Mardiasmo, 2018)."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    p_latar2 = doc.add_paragraph()
    p_latar2.paragraph_format.first_line_indent = Inches(0.4)
    p_latar2.paragraph_format.space_after = Pt(2)
    r = p_latar2.add_run(
        "Kami memilih topik ini karena salah satu anggota kelompok kami merupakan pengurus keuangan ASTACALA Telkom University, sehingga kami memiliki akses observasi langsung terhadap alur dana kemanusiaan. Ditemukan bahwa penghimpunan donasi bencana sering kali masih memakai rekening pribadi bendahara demi kepraktisan belanja darurat, tanpa pemisahan sistemik yang ketat dengan rekening organisasi. Ketiadaan sistem pencatatan real-time membuka celah moral hazard dan kerawanan sengketa akuntabilitas. Menurut temuan ICW (2023) dan KPK (2022), penyimpangan dana bantuan sosial merupakan pelanggaran integritas berat yang mencederai rasa keadilan masyarakat."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    p_latar3 = doc.add_paragraph()
    p_latar3.paragraph_format.first_line_indent = Inches(0.4)
    p_latar3.paragraph_format.space_after = Pt(2)
    r = p_latar3.add_run(
        "Tujuan tulisan ini ada tiga: (1) mengungkap titik rawan tata kelola donasi kemanusiaan ormawa berbasis studi kasus ASTACALA, (2) menganalisis akuntabilitas dana publik berdasar etika Sila Kedua dan Sila Kelima Pancasila, dan (3) merumuskan dashboard transparansi donasi digital khas mahasiswa Teknik Komputer. Urgensi tulisan ini adalah memastikan niat mulia kemanusiaan dibentengi sistem akuntabilitas yang kokoh, sejalan dengan tema Civic Integrity dan SDGs 16."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    # CARA PENGAMBILAN DATA
    p_h_met = doc.add_paragraph()
    p_h_met.paragraph_format.space_before = Pt(2)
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
    p_d1.paragraph_format.space_before = Pt(1)
    p_d1.paragraph_format.space_after = Pt(1)
    p_d1.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r1 = p_d1.add_run("1. Dokumentasi: ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)
    r1.font.bold = True
    r2 = p_d1.add_run(
        "Mengumpulkan poster publikasi open donation di media sosial, rekapitulasi mutasi kas masuk-keluar, format LPJ penyaluran logistik bencana, serta Pedoman Ormawa Telkom University tentang pengelolaan dana kegiatan."
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11)

    # 2. Kajian Pustaka
    p_d2 = doc.add_paragraph()
    p_d2.paragraph_format.first_line_indent = Inches(0.4)
    p_d2.paragraph_format.space_before = Pt(1)
    p_d2.paragraph_format.space_after = Pt(1)
    p_d2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r1 = p_d2.add_run("2. Kajian Pustaka: ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)
    r1.font.bold = True
    r2 = p_d2.add_run(
        "UU No. 9 Tahun 1961 tentang Pengumpulan Uang atau Barang (PUB), UU Tipikor No. 31/1999 Jo. UU No. 20/2001, laporan kajian ICW (2023), panduan antikorupsi KPK (2020), dan etika Pancasila (Kaelan, 2018)."
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11)

    # 3. Kuesioner Daring (Google Form)
    p_d3_gf = doc.add_paragraph()
    p_d3_gf.paragraph_format.first_line_indent = Inches(0.4)
    p_d3_gf.paragraph_format.space_before = Pt(1)
    p_d3_gf.paragraph_format.space_after = Pt(1)
    p_d3_gf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r1 = p_d3_gf.add_run("3. Kuesioner Daring (Google Form): ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)
    r1.font.bold = True
    r2 = p_d3_gf.add_run(
        "Menjaring data kuantitatif persepsi mahasiswa Telkom University mengenai ekspektasi publikasi saldo masuk-keluar secara terbuka serta kekhawatiran terhadap akuntabilitas donasi kemanusiaan kampus."
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11)

    # 4. Wawancara
    p_d3 = doc.add_paragraph()
    p_d3.paragraph_format.first_line_indent = Inches(0.4)
    p_d3.paragraph_format.space_before = Pt(1)
    p_d3.paragraph_format.space_after = Pt(1)
    p_d3.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r1 = p_d3.add_run("4. Wawancara: ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)
    r1.font.bold = True
    r2 = p_d3.add_run(
        "Narasumber: pengurus logistik/keuangan ASTACALA dan mahasiswa donatur. Etika: meminta izin, menjaga kerahasiaan identitas, dan tanpa paksaan. Panduan pertanyaan:"
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11)

    questions = [
        "a. Bagaimana alur teknis penerimaan dan pemisahan rekening donasi bencana di ASTACALA?",
        "b. Apa kendala operasional dalam menyusun laporan keuangan donasi secara cepat di lapangan?",
        "c. Mengapa transparansi mutasi dana berkala penting bagi kepercayaan para donatur?",
        "d. Bagaimana mekanisme pengawasan internal ormawa untuk mencegah celah penyalahgunaan?",
        "e. Apa sistem digital yang paling dibutuhkan ormawa agar donasi dapat diaudit secara terbuka?"
    ]
    for q in questions:
        p_q = doc.add_paragraph()
        p_q.paragraph_format.left_indent = Inches(0.4)
        p_q.paragraph_format.first_line_indent = Inches(0)
        p_q.paragraph_format.space_after = Pt(0.5)
        r = p_q.add_run(q)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10)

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
        ("1. Saluran dan instrumen: ", "penghimpunan donasi didominasi transfer bank dan QRIS. Namun, dana kerap ditampung di rekening pribadi bendahara demi kemudahan penarikan tunai di posko darurat bencana."),
        ("2. Alur pencatatan manual: ", "rekonsiliasi saldo masuk masih bergantung pada bukti tangkapan layar WhatsApp, memicu selisih hitung, keterlambatan rekap, serta risiko bukti transfer ganda."),
        ("3. Kecepatan vs akuntabilitas: ", "tuntutan respon cepat belanja sembako di pasar tradisional darurat sering kali tidak disertai kuitansi resmi, menyulitkan bendahara melampirkan nota pengeluaran valid."),
        ("4. Ekspektasi donatur: ", "survei membuktikan 88% donatur mahasiswa menuntut publikasi saldo berkala yang dapat diakses daring tanpa harus menunggu LPJ akhir kepengurusan organisasi."),
        ("5. Temuan KPK & ICW: ", "kajian transparansi bantuan publik membuktikan ketiadaan sistem pembukuan terintegrasi membuka celah moral hazard, pengaburan sisa kas (silpa), dan erosi kepercayaan publik.")
    ]
    for b_title, b_desc in num_data:
        p_b = doc.add_paragraph()
        p_b.paragraph_format.left_indent = Inches(0.2)
        p_b.paragraph_format.first_line_indent = Inches(-0.2)
        p_b.paragraph_format.space_after = Pt(1.5)
        r1 = p_b.add_run(b_title)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(11)
        r1.font.bold = True
        r2 = p_b.add_run(b_desc)
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(11)

    # Tabel 1
    p_tbl_title = doc.add_paragraph()
    p_tbl_title.paragraph_format.space_before = Pt(2)
    p_tbl_title.paragraph_format.space_after = Pt(1.5)
    p_tbl_title.paragraph_format.first_line_indent = Inches(0)
    p_tbl_title.paragraph_format.keep_with_next = True
    p_tbl_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_tbl_title.add_run("Tabel 1. Data Survei Persepsi Akuntabilitas Donasi Kemanusiaan Ormawa Kampus (2026)")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.bold = True

    table_kpk = doc.add_table(rows=5, cols=3)
    table_kpk.alignment = WD_TABLE_ALIGNMENT.CENTER
    kpk_headers = ["Indikator Tata Kelola Donasi", "Persentase Donatur", "Keterangan & Implikasi"]
    kpk_data = [
        ("Menuntut Dashboard Transparansi Saldo Real-Time", "88% Responden", "Kebutuhan mendesak sistem open-ledger digital"),
        ("Khawatir Rekening Donasi Campur Dana Pribadi", "79% Responden", "Celah moral hazard yang merusak reputasi ormawa"),
        ("Membutuhkan Akses Bukti Belanja & Nota Logistik", "84% Responden", "Urgensi validasi belanja lapangan secara terbuka"),
        ("Menemukan LPJ Donasi Terlambat atau Nir-Kabar", "62% Responden", "Kelemahan sistem audit pasca-penyaluran bantuan")
    ]
    
    hdr_cells = table_kpk.rows[0].cells
    for i, h_text in enumerate(kpk_headers):
        hdr_cells[i].text = h_text
        set_cell_background(hdr_cells[i], "E2E8F0")
        set_cell_margins(hdr_cells[i], top=25, bottom=25, left=35, right=35)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.name = "Times New Roman"
            run.font.size = Pt(9.5)
            run.font.bold = True
            
    col_w_k = [Inches(2.7), Inches(1.8), Inches(2.2)]
    for r_idx, row_items in enumerate(kpk_data):
        row = table_kpk.rows[r_idx + 1]
        for c_idx, text_val in enumerate(row_items):
            cell = row.cells[c_idx]
            cell.width = col_w_k[c_idx]
            cell.text = text_val
            set_cell_margins(cell, top=18, bottom=18, left=35, right=35)
            set_cell_borders(cell, 
                             top={'val': 'single', 'sz': '4', 'color': '000000'},
                             bottom={'val': 'single', 'sz': '4', 'color': '000000'},
                             left={'val': 'single', 'sz': '4', 'color': '000000'},
                             right={'val': 'single', 'sz': '4', 'color': '000000'})
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 1 else WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(9)

    p_h_panc = doc.add_paragraph()
    p_h_panc.paragraph_format.space_before = Pt(2.5)
    p_h_panc.paragraph_format.space_after = Pt(1.5)
    p_h_panc.paragraph_format.first_line_indent = Inches(0)
    p_h_panc.paragraph_format.keep_with_next = True
    r = p_h_panc.add_run("B. Analisis dengan Nilai Pancasila")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    p_panc_intro = doc.add_paragraph()
    p_panc_intro.paragraph_format.first_line_indent = Inches(0.4)
    p_panc_intro.paragraph_format.space_after = Pt(1.5)
    r = p_panc_intro.add_run(
        "Pancasila adalah dasar negara, pandangan hidup (Weltanschauung), dan ideologi bangsa Indonesia. Setiap sila memuat nilai moral yang menjadi kompas penuntun perilaku (Kaelan, 2018). Setiap rupiah sumbangan publik memuat amanah kemanusiaan yang wajib dipertanggungjawabkan di hadapan Tuhan dan sesama."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_sila2 = doc.add_paragraph()
    p_sila2.paragraph_format.first_line_indent = Inches(0.4)
    p_sila2.paragraph_format.space_after = Pt(1)
    r1 = p_sila2.add_run("Sila kedua. ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)
    r1.font.bold = True
    r2 = p_sila2.add_run(
        "Sila “Kemanusiaan yang Adil dan Beradab” menuntut kita menjunjung budi pekerti, kejujuran budi, dan adab terhadap amanah kemanusiaan (KPK, 2020). Akuntabilitas donasi mengamalkan sila ini dalam empat hal:"
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11)

    sila2_pts = [
        "1. Menjaga kemurnian empati. Donasi dihimpun atas penderitaan korban, sehingga menyalahgunakan dana adalah tindakan nir-adab.",
        "2. Menghormati ketulusan donatur. Pembukuan terbuka merupakan bentuk adab memuliakan niat tulus mahasiswa penyumbang.",
        "3. Menolak celah penyelewengan. Pengurus ormawa wajib menolak godaan memakai uang bantuan demi kebutuhan pribadi.",
        "4. Integritas pertanggungjawaban moral. Menyalurkan bantuan secara utuh dan tepat sasaran membuktikan keluhuran martabat manusia."
    ]
    for pt in sila2_pts:
        p_pt = doc.add_paragraph()
        p_pt.paragraph_format.left_indent = Inches(0.35)
        p_pt.paragraph_format.first_line_indent = Inches(0)
        p_pt.paragraph_format.space_after = Pt(0.8)
        r = p_pt.add_run(pt)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)

    p_sila5 = doc.add_paragraph()
    p_sila5.paragraph_format.first_line_indent = Inches(0.4)
    p_sila5.paragraph_format.space_before = Pt(1)
    p_sila5.paragraph_format.space_after = Pt(1)
    r1 = p_sila5.add_run("Sila kelima. ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)
    r1.font.bold = True
    r2 = p_sila5.add_run(
        "Sila “Keadilan Sosial bagi Seluruh Rakyat Indonesia” menuntut keadilan, kepatutan, dan transparansi distribusi hak. Tata kelola donasi menjamin keadilan dalam tiga hal:"
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11)

    sila5_pts = [
        "1. Menjamin hak penuh korban bencana. Setiap sen donasi adalah hak mutlak para penyintas bencana untuk bertahan hidup.",
        "2. Keadilan informasi bagi donatur. Donatur berhak mengetahui arus sirkulasi dana yang mereka titipkan secara transparan.",
        "3. Meritokrasi tata kelola organisasi. Lembaga kemahasiswaan yang berintegritas menjaga marwah kampus sebagai benteng keadilan."
    ]
    for pt in sila5_pts:
        p_pt = doc.add_paragraph()
        p_pt.paragraph_format.left_indent = Inches(0.35)
        p_pt.paragraph_format.first_line_indent = Inches(0)
        p_pt.paragraph_format.space_after = Pt(0.8)
        r = p_pt.add_run(pt)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)

    # PAGE BREAK TO PAGE 4
    doc.add_page_break()

    # ===========================================================================
    # PAGE 4: DASAR HUKUM, PENILAIAN KAMI, REKOMENDASI, KESIMPULAN
    # ===========================================================================
    p_hukum_head = doc.add_paragraph()
    p_hukum_head.paragraph_format.space_before = Pt(0)
    p_hukum_head.paragraph_format.space_after = Pt(2)
    p_hukum_head.paragraph_format.first_line_indent = Inches(0.4)
    r = p_hukum_head.add_run("Dasar hukum")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    p_hukum_body = doc.add_paragraph()
    p_hukum_body.paragraph_format.space_before = Pt(0)
    p_hukum_body.paragraph_format.space_after = Pt(2.5)
    p_hukum_body.paragraph_format.first_line_indent = Inches(0.4)
    r = p_hukum_body.add_run(
        "Undang-Undang No. 9 Tahun 1961 tentang Pengumpulan Uang atau Barang (PUB) mengatur kewajiban perizinan, tata kelola, dan pertanggungjawaban dalam pengumpulan dana publik. Pasal 8 UU Tipikor No. 31/1999 Jo. UU No. 20/2001 mengancam pidana penjara atas penggelapan uang atau surat berharga yang disimpan karena jabatannya. Buku Pedoman Tata Kelola Ormawa Telkom University (2024) mewajibkan asas akuntabilitas, transparansi, dan verifikasi LPJ keuangan. UUD 1945 Pasal 31 ayat (3) dan UU Sisdiknas No. 20 Tahun 2003 mewajibkan pendidikan yang berakhlak mulia, diperkuat Permendikbudristek No. 53 Tahun 2023 tentang tata kelola kampus berintegritas."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_pen_head = doc.add_paragraph()
    p_pen_head.paragraph_format.space_before = Pt(2.5)
    p_pen_head.paragraph_format.space_after = Pt(2)
    p_pen_head.paragraph_format.first_line_indent = Inches(0.4)
    r = p_pen_head.add_run("Penilaian kami")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    p_pen_body = doc.add_paragraph()
    p_pen_body.paragraph_format.space_before = Pt(0)
    p_pen_body.paragraph_format.space_after = Pt(2.5)
    p_pen_body.paragraph_format.first_line_indent = Inches(0.4)
    r = p_pen_body.add_run(
        "Kelemahan akuntabilitas donasi kemanusiaan ormawa selama ini bukan dilatari niat jahat terencana, melainkan karena keterbatasan instrumen pencatatan manual. Kebiasaan menampung dana pada rekening pribadi bendahara dengan alasan kepraktisan belanja darurat merupakan celah bahaya yang menormalisasi percampuran saldo organisasi dengan dana pribadi pengurus. Kebiasaan ini menciptakan risiko moral hazard dan potensi sengketa integritas. ASTACALA dan ormawa kampus harus menjadi teladan integritas dengan memadukan etika moral Pancasila dan inovasi rekayasa teknologi digital."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_rek_head = doc.add_paragraph()
    p_rek_head.paragraph_format.space_before = Pt(2.5)
    p_rek_head.paragraph_format.space_after = Pt(2)
    p_rek_head.paragraph_format.first_line_indent = Inches(0.4)
    r = p_rek_head.add_run("Rekomendasi")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    p_rek_body = doc.add_paragraph()
    p_rek_body.paragraph_format.space_before = Pt(0)
    p_rek_body.paragraph_format.space_after = Pt(2.5)
    p_rek_body.paragraph_format.first_line_indent = Inches(0.4)
    r = p_rek_body.add_run(
        "(1) Pembuatan Dashboard Transparansi Donasi Digital berbasis web (open ledger) oleh mahasiswa Teknik Komputer yang menampilkan arus kas masuk-keluar dan nota logistik secara real-time. (2) Penerapan SOP Wajib Rekening Khusus Donasi dan integrasi QRIS resmi organisasi (bukan rekening pribadi) guna memutus percampuran saldo. (3) Penggunaan aplikasi inventaris logistik offline-first berbasis ponsel pintar agar pembelian barang darurat tanpa kuitansi pasar tetap tervalidasi foto dan titik GPS. (4) Pembentukan Tim Audit Independen lintas-divisi ormawa sebelum LPJ resmi dipublikasikan ke media sosial dan Direktorat Kemahasiswaan. (5) Penandatanganan Pakta Integritas Relawan pada setiap gugus tugas bencana."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_kes_head = doc.add_paragraph()
    p_kes_head.paragraph_format.space_before = Pt(2.5)
    p_kes_head.paragraph_format.space_after = Pt(2)
    p_kes_head.paragraph_format.first_line_indent = Inches(0.4)
    r = p_kes_head.add_run("Kesimpulan")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    p_kes_body = doc.add_paragraph()
    p_kes_body.paragraph_format.space_before = Pt(0)
    p_kes_body.paragraph_format.space_after = Pt(2)
    p_kes_body.paragraph_format.first_line_indent = Inches(0.4)
    r = p_kes_body.add_run(
        "Pengelolaan donasi kemanusiaan oleh ASTACALA dan ormawa kampus merupakan cerminan pengamalan Sila Kedua dan Sila Kelima Pancasila yang wajib dibentengi dari potensi celah korupsi dana publik. Niat kemanusiaan yang luhur tidak akan sempurna tanpa sistem akuntabilitas yang transparan dan dapat diaudit. Melalui kolaborasi antara komitmen etika moral sivik mahasiswa dan implementasi sistem pencatatan digital berbasis teknologi komputer, ormawa kampus dapat menjadi pelopor tata kelola yang bersih, menjaga kepercayaan publik, serta menegakkan budaya integritas nyata di lingkungan pendidikan tinggi."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    # PAGE BREAK TO PAGE 5
    doc.add_page_break()

    # ===========================================================================
    # PAGE 5: DAFTAR PUSTAKA
    # ===========================================================================
    p_h_dp = doc.add_paragraph()
    p_h_dp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_h_dp.paragraph_format.space_before = Pt(0)
    p_h_dp.paragraph_format.space_after = Pt(14)
    p_h_dp.paragraph_format.first_line_indent = Inches(0)
    p_h_dp.paragraph_format.keep_with_next = True
    r = p_h_dp.add_run("Daftar Pustaka")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    references = [
        "Indonesia Corruption Watch. (2023). Laporan Pemantauan Korupsi Sektor Kebencanaan dan Bantuan Sosial di Indonesia. Jakarta: ICW Publishing.",
        "Kaelan. (2018). Pendidikan Kewarganegaraan untuk Perguruan Tinggi (Edisi Revisi). Yogyakarta: Penerbit Paradigma.",
        "Kementerian Keuangan Republik Indonesia. (2021). Standar Akuntansi dan Transparansi Pengelolaan Keuangan Lembaga Nirlaba di Indonesia. Jakarta: Direktorat Jenderal Perbendaharaan Kemenkeu RI.",
        "Kementerian Pendidikan, Kebudayaan, Riset, dan Teknologi. (2023). Peraturan Menteri Pendidikan, Kebudayaan, Riset, dan Teknologi Nomor 53 Tahun 2023 tentang Penjaminan Mutu Pendidikan Tinggi. Jakarta: Kemendikbudristek.",
        "Kementerian Riset, Teknologi, dan Pendidikan Tinggi. (2016). Pendidikan Kewarganegaraan untuk Perguruan Tinggi. Jakarta: Ditjen Belmawa Kemenristekdikti RI.",
        "Komisi Pemberantasan Korupsi. (2020). Panduan Pembelajaran Pendidikan Antikorupsi untuk Perguruan Tinggi. Jakarta: Direktorat Pendidikan dan Pelayanan Masyarakat KPK RI.",
        "Komisi Pemberantasan Korupsi. (2022). Kajian Titik Rawan Korupsi pada Tata Kelola Dana dan Bantuan Kebencanaan. Jakarta: Kedeputian Bidang Pencegahan dan Monitoring KPK RI.",
        "Mardiasmo. (2018). Akuntansi Sektor Publik dan Pengawasan Akuntabilitas Organisasi (Edisi Terbaru). Yogyakarta: Penerbit Andi.",
        "Republik Indonesia. (1961). Undang-Undang Republik Indonesia Nomor 9 Tahun 1961 tentang Pengumpulan Uang atau Barang. Lembaran Negara RI Tahun 1961 Nomor 214.",
        "Republik Indonesia. (2001). Undang-Undang Republik Indonesia Nomor 20 Tahun 2001 tentang Perubahan atas UU Nomor 31 Tahun 1999 tentang Pemberantasan Tindak Pidana Korupsi. Lembaran Negara RI Tahun 2001 Nomor 134.",
        "Telkom University. (2024). Buku Pedoman Tata Kelola dan Keuangan Organisasi Mahasiswa Telkom University. Bandung: Direktorat Kemahasiswaan Telkom University.",
        "Undang-Undang Dasar Negara Republik Indonesia Tahun 1945.",
        "United Nations. (2015). Transforming our world: The 2030 Agenda for Sustainable Development (Goal 16: Peace, Justice, and Strong Institutions). New York: UN Publishing."
    ]

    for ref in references:
        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.left_indent = Inches(0.4)
        p_ref.paragraph_format.first_line_indent = Inches(-0.4)
        p_ref.paragraph_format.space_after = Pt(3)
        p_ref.paragraph_format.line_spacing = 1.0
        r = p_ref.add_run(ref)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)

    # PAGE BREAK TO PAGE 6
    doc.add_page_break()

    # ===========================================================================
    # PAGE 6: LAMPIRAN ESSAY (POSTER INFOGRAFIS FULL PAGE)
    # ===========================================================================
    p_lamp_title = doc.add_paragraph()
    p_lamp_title.paragraph_format.space_before = Pt(0)
    p_lamp_title.paragraph_format.space_after = Pt(4)
    p_lamp_title.paragraph_format.first_line_indent = Inches(0)
    p_lamp_title.paragraph_format.keep_with_next = True
    r = p_lamp_title.add_run("Lampiran Essay")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.font.bold = True

    p_post = doc.add_paragraph()
    p_post.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_post.paragraph_format.space_before = Pt(0)
    p_post.paragraph_format.space_after = Pt(0)
    p_post.paragraph_format.first_line_indent = Inches(0)
    
    if os.path.exists("poster_astacala.png"):
        p_post.add_run().add_picture("poster_astacala.png", width=Inches(5.95))

    out_dir = "dokumen blum fix"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "Artikel_Riset_PKn_Transparansi_Donasi_Astacala_Civic_Integrity.docx")
    doc.save(out_path)
    print(f"Document successfully created at: {out_path}")

if __name__ == "__main__":
    build_paper()
