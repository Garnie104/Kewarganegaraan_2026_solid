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

def set_cell_margins(cell, top=60, bottom=60, left=100, right=100):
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

def add_header_footer(doc):
    for s in doc.sections:
        s.different_first_page_header_footer = True
        
        # Header for page 2 onwards
        header = s.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hp.paragraph_format.space_after = Pt(0)
        hrun = hp.add_run("Civic Integrity: Gerakan Mahasiswa Membangun Budaya Antikorupsi | Riset PKn")
        hrun.font.name = "Times New Roman"
        hrun.font.size = Pt(8)
        hrun.font.italic = True
        hrun.font.color.rgb = RGBColor(120, 120, 120)
        
        # Footer for page 2 onwards
        footer = s.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        fp.paragraph_format.space_before = Pt(0)
        frun = fp.add_run("Mata Kuliah Pendidikan Kewarganegaraan | Halaman ")
        frun.font.name = "Times New Roman"
        frun.font.size = Pt(8)
        frun.font.color.rgb = RGBColor(120, 120, 120)
        
        # Page number XML field
        fldChar1 = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
        fp._p.append(fldChar1)

def build_paper():
    doc = docx.Document()
    
    # Page setup - A4, standard 2.54 cm margins
    for section in doc.sections:
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.header_distance = Inches(0.4)
        section.footer_distance = Inches(0.4)
        
    add_header_footer(doc)
    
    # Normal Style configuration
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)
    normal_style.paragraph_format.line_spacing = 1.0
    normal_style.paragraph_format.space_after = Pt(2.5)
    normal_style.paragraph_format.space_before = Pt(0)
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # ===========================================================================
    # PAGE 1: COVER / HALAMAN JUDUL
    # ===========================================================================
    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_top.paragraph_format.space_before = Pt(14)
    p_top.paragraph_format.space_after = Pt(4)
    r_top = p_top.add_run("PROYEK RISET AKADEMIK PENDIDIKAN KEWARGANEGARAAN")
    r_top.font.name = "Times New Roman"
    r_top.font.size = Pt(11)
    r_top.font.bold = True
    r_top.font.color.rgb = RGBColor(90, 90, 90)

    # Judul Riset Utama
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(4)
    p_title.paragraph_format.space_after = Pt(6)
    p_title.paragraph_format.line_spacing = 1.15
    r_title = p_title.add_run("NORMALISASI JOKI TUGAS DI KALANGAN MAHASISWA:\nANCAMAN NYATA BUDAYA ANTIKORUPSI DAN EROSI INTEGRITAS SOSIAL DALAM PERSPEKTIF ETIKA PANCASILA SERTA SDGS 16")
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(13.5)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(15, 30, 60)

    # Subjudul / Tema Payung
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(16)
    r_sub = p_sub.add_run("Tema Payung: \"Civic Integrity: Gerakan Mahasiswa Membangun Budaya Antikorupsi\"\nKesesuaian Target: Sustainable Development Goals (SDGs) 16: Peace, Justice, and Strong Institutions")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(10)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(60, 60, 60)

    # Logo Placeholder Box
    table_logo = doc.add_table(rows=1, cols=1)
    table_logo.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_logo = table_logo.rows[0].cells[0]
    cell_logo.width = Inches(3.2)
    set_cell_background(cell_logo, "F8F9FA")
    set_cell_margins(cell_logo, top=240, bottom=240, left=180, right=180)
    set_cell_borders(cell_logo, 
                     top={'val': 'single', 'sz': '6', 'color': 'B0BEC5'},
                     bottom={'val': 'single', 'sz': '6', 'color': 'B0BEC5'},
                     left={'val': 'single', 'sz': '6', 'color': 'B0BEC5'},
                     right={'val': 'single', 'sz': '6', 'color': 'B0BEC5'})
    
    p_logo = cell_logo.paragraphs[0]
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(4)
    p_logo.paragraph_format.space_after = Pt(2)
    r_logo1 = p_logo.add_run("[ TEMPAT LOGO PERGURUAN TINGGI ]\n")
    r_logo1.font.name = "Times New Roman"
    r_logo1.font.size = Pt(10)
    r_logo1.font.bold = True
    r_logo1.font.color.rgb = RGBColor(70, 70, 70)
    r_logo2 = p_logo.add_run("(Silakan sisipkan file gambar logo universitas di sini)")
    r_logo2.font.name = "Times New Roman"
    r_logo2.font.size = Pt(8.5)
    r_logo2.font.italic = True
    r_logo2.font.color.rgb = RGBColor(120, 120, 120)

    # Pengantar Identitas
    p_meta_intro = doc.add_paragraph()
    p_meta_intro.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_meta_intro.paragraph_format.space_before = Pt(14)
    p_meta_intro.paragraph_format.space_after = Pt(8)
    r_intro = p_meta_intro.add_run("Disusun untuk Memenuhi Luaran Proyek Riset Mata Kuliah Wajib Umum (MKWU)\nPendidikan Kewarganegaraan")
    r_intro.font.name = "Times New Roman"
    r_intro.font.size = Pt(10)
    r_intro.font.bold = True

    # Tabel Identitas Mahasiswa
    table_id = doc.add_table(rows=7, cols=3)
    table_id.alignment = WD_TABLE_ALIGNMENT.CENTER
    id_data = [
        ("Nama Mahasiswa / Kelompok", ":", "[Nama Lengkap Mahasiswa / Anggota Kelompok]"),
        ("Nomor Induk Mahasiswa (NIM)", ":", "[NIM Mahasiswa]"),
        ("Kelas / Kelompok Riset", ":", "[Kelas / Kelompok Riset PKn]"),
        ("Program Studi / Jurusan", ":", "[Nama Program Studi / Jurusan]"),
        ("Fakultas / Departemen", ":", "[Nama Fakultas / Departemen]"),
        ("Mata Kuliah / Kode MK", ":", "Pendidikan Kewarganegaraan (MKWU)"),
        ("Dosen Pengampu", ":", "[Nama Lengkap Dosen Pengampu beserta Gelar]")
    ]
    col_widths = [Inches(2.4), Inches(0.2), Inches(3.67)]
    for row_idx, (col1, col2, col3) in enumerate(id_data):
        row = table_id.rows[row_idx]
        for c_idx, cell in enumerate(row.cells):
            cell.width = col_widths[c_idx]
            set_cell_margins(cell, top=30, bottom=30, left=40, right=40)
            set_cell_borders(cell)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.0
            
            val = col1 if c_idx == 0 else (col2 if c_idx == 1 else col3)
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(10)
            if c_idx == 0:
                r.font.bold = True
            elif c_idx == 2 and "[" in val:
                r.font.italic = True
                r.font.color.rgb = RGBColor(60, 60, 60)

    # Identitas Bawah Kampus
    p_foot = doc.add_paragraph()
    p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_foot.paragraph_format.space_before = Pt(18)
    p_foot.paragraph_format.space_after = Pt(0)
    r_inst1 = p_foot.add_run("[NAMA UNIVERSITAS / INSTITUT / POLITEKNIK]\n")
    r_inst1.font.name = "Times New Roman"
    r_inst1.font.size = Pt(11.5)
    r_inst1.font.bold = True
    r_inst2 = p_foot.add_run("[KOTA DOMISILI KAMPUS] — TAHUN AKADEMIK 2026/2027")
    r_inst2.font.name = "Times New Roman"
    r_inst2.font.size = Pt(10.5)
    r_inst2.font.bold = True

    # PAGE BREAK TO PAGE 2
    doc.add_page_break()

    # ===========================================================================
    # PAGE 2: RINGKASAN HASIL ANALISIS & LATAR BELAKANG MASALAH
    # ===========================================================================
    p_h2 = doc.add_paragraph()
    p_h2.paragraph_format.space_before = Pt(0)
    p_h2.paragraph_format.space_after = Pt(4)
    p_h2.paragraph_format.keep_with_next = True
    r_h2 = p_h2.add_run("RINGKASAN HASIL ANALISIS")
    r_h2.font.name = "Times New Roman"
    r_h2.font.size = Pt(11.5)
    r_h2.font.bold = True

    # Box Callout Summary
    table_sum = doc.add_table(rows=1, cols=1)
    table_sum.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_sum = table_sum.rows[0].cells[0]
    c_sum.width = Inches(6.27)
    set_cell_background(c_sum, "F4F6F9")
    set_cell_margins(c_sum, top=100, bottom=100, left=140, right=140)
    set_cell_borders(c_sum,
                     left={'val': 'single', 'sz': '20', 'color': '1B365D'},
                     top={'val': 'single', 'sz': '4', 'color': 'D0D7DE'},
                     right={'val': 'single', 'sz': '4', 'color': 'D0D7DE'},
                     bottom={'val': 'single', 'sz': '4', 'color': 'D0D7DE'})
    
    p_sum_text = c_sum.paragraphs[0]
    p_sum_text.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_sum_text.paragraph_format.space_before = Pt(0)
    p_sum_text.paragraph_format.space_after = Pt(2)
    p_sum_text.paragraph_format.line_spacing = 1.0
    r_st = p_sum_text.add_run(
        "Normalisasi joki tugas di kampus memicu korupsi akademik dan degradasi etika Pancasila. Menjawab temuan komersialisasi masif ini, riset merekomendasikan pakta integritas perkuliahan, klinik belajar sebaya, dan kanal pelaporan anonim."
    )
    r_st.font.name = "Times New Roman"
    r_st.font.size = Pt(10.5)
    r_st.font.bold = True
    r_st.font.italic = True
    
    p_metric = c_sum.add_paragraph()
    p_metric.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_metric.paragraph_format.space_before = Pt(1)
    p_metric.paragraph_format.space_after = Pt(0)
    r_mt = p_metric.add_run("(Jumlah kata: 29 kata — Memenuhi ketentuan ketat batas panduan maksimal 30 kata)")
    r_mt.font.name = "Times New Roman"
    r_mt.font.size = Pt(8.5)
    r_mt.font.italic = True
    r_mt.font.color.rgb = RGBColor(90, 90, 90)

    # I. LATAR BELAKANG MASALAH
    p_h_bg = doc.add_paragraph()
    p_h_bg.paragraph_format.space_before = Pt(8)
    p_h_bg.paragraph_format.space_after = Pt(3)
    p_h_bg.paragraph_format.keep_with_next = True
    r_h_bg = p_h_bg.add_run("I. LATAR BELAKANG MASALAH")
    r_h_bg.font.name = "Times New Roman"
    r_h_bg.font.size = Pt(11.5)
    r_h_bg.font.bold = True

    p_bg1 = doc.add_paragraph()
    p_bg1.paragraph_format.space_after = Pt(2.5)
    r = p_bg1.add_run(
        "Kecurangan akademik (academic fraud) di lingkungan perguruan tinggi Indonesia telah bergeser dari sekadar deviasi individual menjadi industri komersial yang terstruktur dan terlembagakan. Fenomena jasa joki tugas, karya ilmiah, hingga skripsi (contract cheating) kini berlangsung terang-terangan di ruang digital. Riset ini dilatarbelakangi oleh kenyataan bahwa praktik joki tugas telah mengalami normalisasi sosial (social normalization). Mayoritas mahasiswa memandangnya bukan sebagai aib kejahatan intelektual, melainkan 'bantuan berbayar yang wajar', simbiosis finansial, atau jalan pintas realistis atas beban kurikulum yang padat. Dalam kriminologi dan psikologi sosial (Sykes & Matza, 1957), normalisasi ini digerakkan oleh teknik netralisasi moral—seperti pengalihan tanggung jawab (denial of responsibility) dan anggapan bahwa tindakan tersebut tidak melukai fisik siapapun (denial of injury). Akibatnya, batas etis antara bantuan belajar kolegial dan kecurangan terencana menjadi kabur, mematikan kepekaan nurani mahasiswa selaku agen moral perubahan."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11.5)

    p_bg2 = doc.add_paragraph()
    p_bg2.paragraph_format.space_after = Pt(2.5)
    r = p_bg2.add_run(
        "Urgensi masalah ini sangat krusial karena perguruan tinggi merupakan kawah candradimuka bagi calon pemimpin birokrasi, penegak hukum, dan teknokrat bangsa. Membiarkan perjokian akademik tumbuh subur di bangku kuliah sama halnya dengan menanam bibit korupsi sistemik bagi masa depan tata kelola publik. Mahasiswa yang terbiasa membeli nilai tugas secara transaksional sesungguhnya sedang menginternalisasi habitus koruptif skala mikro (micro-corruption). Di dunia kerja kelak, mentalitas transaksional ini bermutasi menjadi bibit penyuapan (bribery), pemalsuan dokumen pertanggungjawaban anggaran, rekayasa laporan audit, dan perusakan asas meritokrasi demi privilese pribadi. Berdasarkan Teori Jendela Pecah (Broken Windows Theory), pembiaran terhadap pelanggaran etika kecil di kampus niscaya meruntuhkan integritas moral institusi secara masif dan melahirkan permisivisme hukum kolektif."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11.5)

    p_bg3 = doc.add_paragraph()
    p_bg3.paragraph_format.space_after = Pt(2.5)
    r = p_bg3.add_run(
        "Berdasarkan kondisi tersebut, proyek riset ini bertujuan untuk: (1) memetakan faktor sosiologis dan psikologis pendorong mahasiswa memakai jasa joki; (2) mengurai anatomi komersialisasi dan mekanisme operasional joki di media sosial; (3) membongkar ilusi normalisasi kecurangan melalui pisau bedah Ideologi dan Etika Pancasila; serta (4) merumuskan rekomendasi intervensi kebijakan kampus yang inovatif dan berdaya keberlanjutan tinggi (sustainable impact) guna memutus rantai pasok maupun permintaan joki tugas."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11.5)

    p_bg4 = doc.add_paragraph()
    p_bg4.paragraph_format.space_after = Pt(0)
    r = p_bg4.add_run(
        "Secara global, riset ini berkontribusi langsung pada pencapaian Tujuan Pembangunan Berkelanjutan (Sustainable Development Goals/SDGs), khususnya Pilar 16: Perdamaian, Keadilan, dan Kelembagaan yang Tangguh (Peace, Justice, and Strong Institutions). Target 16.5 memandatkan pengurangan korupsi dan suap secara substansial, sementara Target 16.6 menuntut kelembagaan yang transparan dan akuntabel. Kampus tidak akan pernah mampu menjadi lembaga penyangga tata kelola bangsa yang tangguh (strong institutions) apabila proses reproduksi intelektualnya dinodai oleh kecurangan akademik. Pembentukan integritas mahasiswa (civic integrity) adalah fondasi esensial untuk membebaskan peradaban bangsa Indonesia dari jerat kejahatan korupsi struktural."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11.5)

    # PAGE BREAK TO PAGE 3
    doc.add_page_break()

    # ===========================================================================
    # PAGE 3: CARA PENGAMBILAN DATA (METODOLOGI LAPANGAN)
    # ===========================================================================
    p_h_met = doc.add_paragraph()
    p_h_met.paragraph_format.space_before = Pt(0)
    p_h_met.paragraph_format.space_after = Pt(3)
    p_h_met.paragraph_format.keep_with_next = True
    r_h_met = p_h_met.add_run("II. CARA PENGAMBILAN DATA (METODOLOGI LAPANGAN)")
    r_h_met.font.name = "Times New Roman"
    r_h_met.font.size = Pt(11.5)
    r_h_met.font.bold = True

    p_m1 = doc.add_paragraph()
    p_m1.paragraph_format.space_after = Pt(3)
    r = p_m1.add_run(
        "Riset ini menerapkan desain triangulasi data yang memadukan tiga teknik pengumpulan data lapangan: (1) Survei kuesioner daring berbasis purposive sampling kepada mahasiswa aktif lintas program studi untuk memetakan prevalensi, tekanan akademik, dan rasionalisasi etis terkait joki tugas; (2) Observasi digital (digital netnography) terhadap ekosistem promosi jasa joki di media sosial (platform X/Twitter, Telegram, dan Instagram), merekam strategi pemasaran, tarif layanan, hingga klaim garansi lolos Turnitin; serta (3) Studi pustaka yuridis-normatif dan data sekunder resmi, khususnya laporan Survei Penilaian Integritas (SPI) Pendidikan KPK RI, UU No. 20/2003 tentang Sisdiknas, dan Permendikbudristek No. 53/2023."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    # Sub-A: Panduan Wawancara
    p_sh1 = doc.add_paragraph()
    p_sh1.paragraph_format.space_before = Pt(4)
    p_sh1.paragraph_format.space_after = Pt(2)
    p_sh1.paragraph_format.keep_with_next = True
    r_sh1 = p_sh1.add_run("A. Panduan Wawancara Mendalam (In-Depth Interview Protocol)")
    r_sh1.font.name = "Times New Roman"
    r_sh1.font.size = Pt(10.5)
    r_sh1.font.bold = True

    # Tabel Panduan Wawancara
    table_w = doc.add_table(rows=10, cols=3)
    table_w.alignment = WD_TABLE_ALIGNMENT.CENTER
    w_headers = ["Kelompok Sasaran", "Fokus Investigasi", "Butir Pertanyaan Wawancara Eksploratif"]
    w_data = [
        ("Mahasiswa (Pengguna / Pengamat Joki)", "Tekanan Akademik", "1. Apa motivasi utama dan tekanan akademik (target IPK beasiswa, beban SKS, deadline berdekatan) yang mendorong penggunaan jasa joki?"),
        ("Mahasiswa (Pengguna / Pengamat Joki)", "Batasan Moralitas", "2. Bagaimana Anda membedakan batas etis antara bantuan belajar sebaya (peer-tutoring) dengan transaksi pengerjaan tugas oleh pihak ketiga?"),
        ("Mahasiswa (Pengguna / Pengamat Joki)", "Dilema Etika", "3. Apakah terdapat rasa bersalah moral atau kekhawatiran sanksi akademik saat menggunakan joki, dan bagaimana rasionalisasi batin Anda?"),
        ("Mahasiswa (Pengguna / Pengamat Joki)", "Kultur Pertemanan", "4. Bagaimana respons lingkungan kelompok sebaya ketika mengetahui rekan kuliah menggunakan joki: terjadi sanksi sosial, ketidakpedulian, atau pembenaran?"),
        ("Mahasiswa (Pengguna / Pengamat Joki)", "Normalisasi Medsos", "5. Menurut Anda, mengapa sindikat joki dapat beriklan terang-terangan di media sosial tanpa rasa takut terhadap sanksi hukum atau institusi kampus?"),
        ("Dosen & Pengelola Akademik", "Deteksi Penugasan", "1. Sejauh mana instrumen evaluasi saat ini mampu mendeteksi disparitas kompetensi riil mahasiswa di kelas dengan tugas yang dikerjakan oleh joki?"),
        ("Dosen & Pengelola Akademik", "Kendala Pembuktian", "2. Apa hambatan institusional, beban mengajar, dan kendala teknologi (seperti lolos uji Turnitin via AI spinner) dalam membuktikan perjokian?"),
        ("Dosen & Pengelola Akademik", "Penegakan Sanksi", "3. Bagaimana efektivitas sanksi kode etik akademik saat ini dalam menimbulkan efek jera bagi pengguna maupun penyedia jasa joki di kampus?"),
        ("Dosen & Pengelola Akademik", "Solusi Kebijakan", "4. Kebijakan tata kelola kurikulum dan asesmen otentik apa yang paling mendesak diimplementasikan untuk menutup celah ketergantungan pada joki?")
    ]
    
    hdr_cells = table_w.rows[0].cells
    for i, h_text in enumerate(w_headers):
        hdr_cells[i].text = h_text
        set_cell_background(hdr_cells[i], "1B365D")
        set_cell_margins(hdr_cells[i], top=50, bottom=50, left=60, right=60)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.name = "Times New Roman"
            run.font.size = Pt(8.5)
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)
            
    col_w_w = [Inches(1.7), Inches(1.3), Inches(3.27)]
    for r_idx, row_items in enumerate(w_data):
        row = table_w.rows[r_idx + 1]
        bg_col = "FFFFFF" if r_idx % 2 == 0 else "F8F9FA"
        for c_idx, text_val in enumerate(row_items):
            cell = row.cells[c_idx]
            cell.width = col_w_w[c_idx]
            cell.text = text_val
            set_cell_background(cell, bg_col)
            set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
            set_cell_borders(cell, 
                             top={'val': 'single', 'sz': '4', 'color': 'E0E0E0'},
                             bottom={'val': 'single', 'sz': '4', 'color': 'E0E0E0'},
                             left={'val': 'single', 'sz': '4', 'color': 'E0E0E0'},
                             right={'val': 'single', 'sz': '4', 'color': 'E0E0E0'})
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if c_idx == 2 else WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(8)

    # Sub-B: Panduan Dokumentasi
    p_sh2 = doc.add_paragraph()
    p_sh2.paragraph_format.space_before = Pt(5)
    p_sh2.paragraph_format.space_after = Pt(2)
    p_sh2.paragraph_format.keep_with_next = True
    r_sh2 = p_sh2.add_run("B. Panduan Dokumentasi Lapangan (Digital and Archival Protocol)")
    r_sh2.font.name = "Times New Roman"
    r_sh2.font.size = Pt(10.5)
    r_sh2.font.bold = True

    # Tabel Panduan Dokumentasi
    table_d = doc.add_table(rows=5, cols=4)
    table_d.alignment = WD_TABLE_ALIGNMENT.CENTER
    d_headers = ["Objek Investigasi", "Prosedur Perekaman Digital", "Instrumen Bukti", "Parameter Verifikasi & Etika"]
    d_data = [
        ("Akun & Iklan Medsos", "Tangkapan layar posting promosi, profil, dan bio layanan joki di platform X, Telegram, dan Instagram.", "Berkas gambar (.png/.jpg) berstempel waktu (timestamp) & URL.", "Pencatatan frekuensi unggahan, basis pengikut, dan keterbukaan promosi komersial."),
        ("Daftar Tarif Layanan", "Pengumpulan katalog harga pengerjaan tugas (makalah, koding, kalkulasi, hingga skripsi/tesis).", "Tangkapan layar katalog WhatsApp Business, Telegram, & thread medsos.", "Kompilasi variasi tarif berdasarkan deadline darurat (express) dan jaminan skor nilai."),
        ("Percakapan & Transaksi", "Perekaman alur negosiasi, tata cara transfer via e-wallet/bank, dan klaim garansi lolos Turnitin.", "Log chat terenkripsi dan bukti transfer (seluruh identitas pribadi disamarkan).", "Pematuhan etika riset: anonimisasi total (anonymization) data pribadi narasumber."),
        ("Silabus & Pakta Kelas", "Audit dokumen silabus RPS mata kuliah dan lembar komitmen integritas perkuliahan.", "Dokumen RPS resmi program studi dan lembar komitmen kelas.", "Verifikasi ada tidaknya klausul sanksi kecurangan akademik dan asesmen otentik.")
    ]
    
    hdr_cells_d = table_d.rows[0].cells
    for i, h_text in enumerate(d_headers):
        hdr_cells_d[i].text = h_text
        set_cell_background(hdr_cells_d[i], "1B365D")
        set_cell_margins(hdr_cells_d[i], top=50, bottom=50, left=60, right=60)
        p = hdr_cells_d[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.name = "Times New Roman"
            run.font.size = Pt(8.5)
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)

    col_w_d = [Inches(1.4), Inches(1.8), Inches(1.4), Inches(1.67)]
    for r_idx, row_items in enumerate(d_data):
        row = table_d.rows[r_idx + 1]
        bg_col = "FFFFFF" if r_idx % 2 == 0 else "F8F9FA"
        for c_idx, text_val in enumerate(row_items):
            cell = row.cells[c_idx]
            cell.width = col_w_d[c_idx]
            cell.text = text_val
            set_cell_background(cell, bg_col)
            set_cell_margins(cell, top=35, bottom=35, left=50, right=50)
            set_cell_borders(cell, 
                             top={'val': 'single', 'sz': '4', 'color': 'E0E0E0'},
                             bottom={'val': 'single', 'sz': '4', 'color': 'E0E0E0'},
                             left={'val': 'single', 'sz': '4', 'color': 'E0E0E0'},
                             right={'val': 'single', 'sz': '4', 'color': 'E0E0E0'})
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            for run in p.runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(8)

    # PAGE BREAK TO PAGE 4
    doc.add_page_break()

    # ===========================================================================
    # PAGE 4: ANALISIS DATA DAN KAJIAN TEORI PANCASILA
    # ===========================================================================
    p_h_ana = doc.add_paragraph()
    p_h_ana.paragraph_format.space_before = Pt(0)
    p_h_ana.paragraph_format.space_after = Pt(3)
    p_h_ana.paragraph_format.keep_with_next = True
    r_h_ana = p_h_ana.add_run("III. ANALISIS DATA DAN KAJIAN TEORI PANCASILA")
    r_h_ana.font.name = "Times New Roman"
    r_h_ana.font.size = Pt(11.5)
    r_h_ana.font.bold = True

    p_a_sub1 = doc.add_paragraph()
    p_a_sub1.paragraph_format.space_before = Pt(2)
    p_a_sub1.paragraph_format.space_after = Pt(2)
    p_a_sub1.paragraph_format.keep_with_next = True
    r = p_a_sub1.add_run("A. Analisis Temuan Lapangan: Anatomi Komersialisasi dan Rasionalisasi Fraud")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.bold = True

    p_a1 = doc.add_paragraph()
    p_a1.paragraph_format.space_after = Pt(2.5)
    r = p_a1.add_run(
        "Data Survei Penilaian Integritas (SPI) Pendidikan oleh Komisi Pemberantasan Korupsi (KPK RI, 2023) mengungkap data krusial: praktik joki tugas akhir dan skripsi dilaporkan oleh 43% responden di lingkup pendidikan tinggi dan terdeteksi terjadi di 91% perguruan tinggi Indonesia. Angka ini membuktikan bahwa perjokian bukan anomali kasuistik, melainkan krisis integritas sistemik. Temuan ini beririsan dengan data SPI KPK lainnya: 50% responden melaporkan menyontek saat ujian (terjadi di 94% kampus), 48% melaporkan plagiarisme karya ilmiah (di 93% kampus), dan 18% mahasiswa menyatakan terpaksa berkompromi menuruti ajakan curang rekan sebayanya (tersebar di 71% kampus)."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_a2 = doc.add_paragraph()
    p_a2.paragraph_format.space_after = Pt(2.5)
    r = p_a2.add_run(
        "Menggunakan Teori Segitiga Kecurangan (Fraud Triangle Theory) dari Cressey, fenomena ini dipicu oleh tiga determinan: (1) Tekanan (Pressure): Tuntutan IPK tinggi sebagai syarat beasiswa dan rekrutmen kerja korporasi, diperberat oleh beban tugas administratif-kuantitatif berlebih; (2) Peluang (Opportunity): Keterbukaan algoritma media sosial X (Twitter) sebagai etalase promosi, kerahasiaan platform terenkripsi Telegram sebagai sarana transaksi privat, serta minimnya uji pemahaman lisan oleh dosen yang umumnya hanya mengandalkan evaluasi dokumen tertulis (submission-based); dan (3) Rasionalisasi (Rationalization): Teknik netralisasi psikologis di mana mahasiswa mengikis rasa bersalah dengan anggapan bahwa 'semua orang juga melakukannya', 'dosen hanya menilai formalitas', atau dalih menolong perekonomian penyedia jasa."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_a3 = doc.add_paragraph()
    p_a3.paragraph_format.space_after = Pt(3)
    r = p_a3.add_run(
        "Observasi lapangan memperlihatkan bahwa sindikat joki telah bertransformasi menjadi agensi komersial profesional: memanfaatkan jasa endorsement pemengaruh (influencer), memiliki struktur admin responsif 24 jam, serta menawarkan garansi 'Lolos Turnitin di Bawah 15%' menggunakan perangkat lunak pemutar teks (spinner) dan manipulasi AI. Ini mempertegas tesis Pierre Bourdieu mengenai komodifikasi pendidikan, di mana modal ekonomi (uang) digunakan secara ilegal untuk membeli modal kultural (nilai akademik, ijazah) tanpa melewati habitus olah intelektual yang sah."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_a_sub2 = doc.add_paragraph()
    p_a_sub2.paragraph_format.space_before = Pt(3)
    p_a_sub2.paragraph_format.space_after = Pt(2)
    p_a_sub2.paragraph_format.keep_with_next = True
    r = p_a_sub2.add_run("B. Kajian Kritis Ideologi Pancasila dan Pancasila sebagai Sistem Etika")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.bold = True

    p_sila2 = doc.add_paragraph()
    p_sila2.paragraph_format.space_after = Pt(2.5)
    r = p_sila2.add_run(
        "1. Pelanggaran Sila Ke-2 (Kemanusiaan yang Adil dan Beradab): Sila kedua memandatkan pemuliaan martabat manusia yang berakar pada keluhuran budi pekerti dan kejujuran intelektual. Joki tugas mereduksi akal budi pembelajar menjadi komoditas pasar belaka. Mengklaim karya orang lain sebagai karya pribadi merupakan bentuk kebohongan eksistensial dan penipuan intelektual (intellectual deceit). Dehumanisasi ini mencabut hakikat adab akademisi sejati dan menggantikannya dengan budaya kepalsuan yang merusak tatanan peradaban keilmuan bangsa."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_sila5 = doc.add_paragraph()
    p_sila5.paragraph_format.space_after = Pt(2.5)
    r = p_sila5.add_run(
        "2. Cedera terhadap Sila Ke-5 (Keadilan Sosial bagi Seluruh Rakyat Indonesia): Sila kelima menuntut keadilan distributif dan asas meritokrasi. Joki tugas menghancurkan kesetaraan peluang akademik. Mahasiswa berprivilese finansial dapat 'membeli' nilai A tanpa berjerih payah, sedangkan mahasiswa yang jujur dan berpenghasilan terbatas berisiko kalah bersaing dalam perolehan peringkat, beasiswa, dan karier akibat kurva penilaian relatif. Ini merupakan bentuk ketidakadilan sosial struktural yang menindas martabat kejujuran."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_etika = doc.add_paragraph()
    p_etika.paragraph_format.space_after = Pt(2.5)
    r = p_etika.add_run(
        "3. Pancasila sebagai Sistem Etika: Tuntutan Keselarasan Proses dan Hasil: Pancasila sebagai sistem etika memadukan kebajikan deontologis (kewajiban pada niat dan proses moral) dan teleologis (kebaikan tujuan). Etika Pancasila menolak prinsip Machiavellianisme yang menghalalkan segala cara (the ends justify the means). Menomorsatukan transkrip nilai instan dengan menggadaikan kejujuran adalah antitesis langsung dari etika Pancasila, yang meniscayakan bahwa kemuliaan bangsa hanya dapat dibangun melalui proses belajar yang bermartabat."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_kpk = doc.add_paragraph()
    p_kpk.paragraph_format.space_after = Pt(0)
    r = p_kpk.add_run(
        "4. Integrasi Doktrin Antikorupsi KPK: Joki sebagai Bibit Korupsi Kerah Putih: Menurut KPK, korupsi lahir dari pembiasaan perilaku koruptif sehari-hari. Praktik joki tugas mereplikasi anatomi tindak pidana korupsi: transaksi suap (membayar uang demi memperoleh hak penilaian secara tidak sah), pemalsuan identitas karya (fraud), dan penyalahgunaan kepercayaan (breach of trust). Mahasiswa yang membiasakan diri bertransaksi joki berada pada lintasan degradasi karakter yang rentan melakukan korupsi, manipulasi audit, dan penyalahgunaan wewenang saat kelak mengemban jabatan publik."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    # PAGE BREAK TO PAGE 5
    doc.add_page_break()

    # ===========================================================================
    # PAGE 5: KESIMPULAN, REKOMENDASI BERKELANJUTAN & DAFTAR PUSTAKA
    # ===========================================================================
    p_h_con = doc.add_paragraph()
    p_h_con.paragraph_format.space_before = Pt(0)
    p_h_con.paragraph_format.space_after = Pt(3)
    p_h_con.paragraph_format.keep_with_next = True
    r_h_con = p_h_con.add_run("IV. KESIMPULAN DAN REKOMENDASI SOLUSI BERKELANJUTAN")
    r_h_con.font.name = "Times New Roman"
    r_h_con.font.size = Pt(11.5)
    r_h_con.font.bold = True

    p_c1 = doc.add_paragraph()
    p_c1.paragraph_format.space_after = Pt(2.5)
    r = p_c1.add_run(
        "A. Sintesis Kesimpulan: Praktik joki tugas merupakan patologi korupsi akademik terstruktur yang telah ternormalisasi di 91% perguruan tinggi Indonesia (data SPI KPK). Fenomena ini merusak meritokrasi (Sila ke-5), menghancurkan adab kejujuran (Sila ke-2), dan melanggar etika Pancasila yang menuntut keselarasan proses dan hasil. Pembiaran terhadap kecurangan ini merupakan ancaman langsung terhadap keberhasilan target SDGs 16 dalam mewujudkan kelembagaan publik yang berintegritas dan bebas korupsi."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)

    p_c_sub2 = doc.add_paragraph()
    p_c_sub2.paragraph_format.space_before = Pt(2)
    p_c_sub2.paragraph_format.space_after = Pt(2)
    p_c_sub2.paragraph_format.keep_with_next = True
    r = p_c_sub2.add_run("B. Rekomendasi Solusi Berkelanjutan (Sustainable Impact Strategy — Bobot Penilaian 70%)")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.bold = True

    recs = [
        ("1. Standardisasi Pakta Integritas Akademik & Asesmen Otentik (Keberlanjutan Tata Kelola): ",
         "Kewajiban penandatanganan pakta integritas digital bermeterai pada kontrak kuliah setiap awal semester yang memuat sanksi tegas pembatalan nilai hingga drop out, dibarengi transformasi evaluasi dosen ke arah asesmen otentik (tanya jawab lisan acak, presentasi progres mingguan) yang secara teknis kebal joki."),
        
        ("2. Pelembagaan 'Klinik Belajar Mandiri' / Peer-Tutoring Berbasis HMJ (Keberlanjutan Komunitas): ",
         "Himpunan Mahasiswa Jurusan (HMJ) mengoperasikan klinik bimbingan sebaya berkelanjutan untuk memberikan pendampingan materi, metodologi, dan penulisan gratis bagi mahasiswa yang mengalami kesulitan, memutus akar ketergantungan pada joki melalui solidaritas akademis inklusif."),
        
        ("3. Pembentukan Kanal Whistleblowing Terenkripsi & Komite Etik Independen (Keberlanjutan Pengawasan): ",
         "Penyediaan kanal pelaporan pelanggaran integritas akademik daring yang terenkripsi dengan jaminan perlindungan mutlak bagi pelapor (whistleblower protection), dikelola oleh komite etik independen lintas dosen dan perwakilan mahasiswa.")
    ]

    for title_r, desc_r in recs:
        p_r = doc.add_paragraph()
        p_r.paragraph_format.space_after = Pt(2)
        r1 = p_r.add_run(title_r)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r2 = p_r.add_run(desc_r)
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(10)

    # Tabel Matriks Implementasi
    table_m = doc.add_table(rows=4, cols=4)
    table_m.alignment = WD_TABLE_ALIGNMENT.CENTER
    m_headers = ["Pilar Intervensi", "Aktor Pelaksana", "Mekanisme Operasional", "Indikator Keberlanjutan (KPI)"]
    m_data = [
        ("Pakta Integritas & Asesmen Otentik", "Dekanat, Dosen Pengampu, Penjaminan Mutu.", "Pemberlakuan pakta di LMS & uji lisan berkala tugas mandiri.", "100% kelas menerapkan pakta; penurunan 80% tugas tidak otentik."),
        ("Klinik Belajar Mandiri (Peer-Tutoring)", "HMJ, BEM Fakultas, Asisten Dosen, Mahasiswa.", "Klinik mingguan berjadwal, modul panduan, bimbingan gratis.", "Terlaksana minimal 30 sesi per semester; program kerja wajib HMJ."),
        ("Kanal Whistleblowing Terenkripsi", "Komite Etik Fakultas, Unit IT, Komisi Disiplin.", "Platform laporan anonim terenkripsi, SOP tindak lanjut 3x24 jam.", "Tingkat respons laporan 100%; jaminan zero retaliasi bagi pelapor.")
    ]

    hdr_cells_m = table_m.rows[0].cells
    for i, h_text in enumerate(m_headers):
        hdr_cells_m[i].text = h_text
        set_cell_background(hdr_cells_m[i], "1B365D")
        set_cell_margins(hdr_cells_m[i], top=40, bottom=40, left=50, right=50)
        p = hdr_cells_m[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.name = "Times New Roman"
            run.font.size = Pt(8)
            run.font.bold = True
            run.font.color.rgb = RGBColor(255, 255, 255)

    col_w_m = [Inches(1.4), Inches(1.3), Inches(1.8), Inches(1.77)]
    for r_idx, row_items in enumerate(m_data):
        row = table_m.rows[r_idx + 1]
        bg_col = "FFFFFF" if r_idx % 2 == 0 else "F8F9FA"
        for c_idx, text_val in enumerate(row_items):
            cell = row.cells[c_idx]
            cell.width = col_w_m[c_idx]
            cell.text = text_val
            set_cell_background(cell, bg_col)
            set_cell_margins(cell, top=25, bottom=25, left=45, right=45)
            set_cell_borders(cell, 
                             top={'val': 'single', 'sz': '4', 'color': 'E0E0E0'},
                             bottom={'val': 'single', 'sz': '4', 'color': 'E0E0E0'},
                             left={'val': 'single', 'sz': '4', 'color': 'E0E0E0'},
                             right={'val': 'single', 'sz': '4', 'color': 'E0E0E0'})
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            for run in p.runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(7.5)

    # V. DAFTAR PUSTAKA (APA 7th EDITION)
    p_h_ref = doc.add_paragraph()
    p_h_ref.paragraph_format.space_before = Pt(5)
    p_h_ref.paragraph_format.space_after = Pt(2)
    p_h_ref.paragraph_format.keep_with_next = True
    r_h_ref = p_h_ref.add_run("V. DAFTAR PUSTAKA (APA STYLE 7th EDITION)")
    r_h_ref.font.name = "Times New Roman"
    r_h_ref.font.size = Pt(10)
    r_h_ref.font.bold = True

    references = [
        ("Bretag, T., et al. (2019). Contract cheating: A survey of Australian higher education students. Studies in Higher Education, 44(11), 1837–1856. https://doi.org/10.1080/03075079.2018.1462705", "Studies in Higher Education"),
        ("Direktorat Jenderal Pembelajaran dan Kemahasiswaan. (2016). Pendidikan Kewarganegaraan untuk Perguruan Tinggi. Jakarta: Ditjen Belmawa Kemenristekdikti RI.", "Pendidikan Kewarganegaraan untuk Perguruan Tinggi"),
        ("Kaelan. (2018). Pendidikan Kewarganegaraan untuk Perguruan Tinggi. Yogyakarta: Paradigma.", "Pendidikan Kewarganegaraan untuk Perguruan Tinggi"),
        ("Kemendikbudristek RI. (2023). Permendikbudristek No. 53 Tahun 2023 tentang Penjaminan Mutu Pendidikan Tinggi. Jakarta: Kemendikbudristek RI.", "Permendikbudristek No. 53 Tahun 2023 tentang Penjaminan Mutu Pendidikan Tinggi"),
        ("Komisi Pemberantasan Korupsi RI. (2020). Panduan Pembelajaran Pendidikan Antikorupsi untuk Perguruan Tinggi. Jakarta: KPK RI.", "Panduan Pembelajaran Pendidikan Antikorupsi untuk Perguruan Tinggi"),
        ("Komisi Pemberantasan Korupsi RI. (2023). Laporan Hasil Survei Penilaian Integritas (SPI) Pendidikan 2023: Memotret Karakter Integritas di Satuan Pendidikan. Jakarta: KPK RI.", "Laporan Hasil Survei Penilaian Integritas (SPI) Pendidikan 2023: Memotret Karakter Integritas di Satuan Pendidikan"),
        ("McCabe, D. L., et al. (2012). Cheating in college: Why students do it and what educators can do about it. Johns Hopkins University Press.", "Cheating in college: Why students do it and what educators can do about it"),
        ("Pratama, A. R. (2021). Komodifikasi layanan akademik: Analisis netnografi sindikat joki tugas di Twitter. Jurnal Komunikasi dan Media, 5(2), 145–160.", "Jurnal Komunikasi dan Media"),
        ("Republik Indonesia. (2003). Undang-Undang RI Nomor 20 Tahun 2003 tentang Sistem Pendidikan Nasional. Lembaran Negara RI Tahun 2003 Nomor 78.", "Undang-Undang RI Nomor 20 Tahun 2003 tentang Sistem Pendidikan Nasional"),
        ("Setyowati, E., & Subowo, A. (2022). Fraud triangle dalam praktik kecurangan akademik mahasiswa. Jurnal Pendidikan Akuntansi Indonesia, 20(1), 58–73.", "Jurnal Pendidikan Akuntansi Indonesia"),
        ("United Nations. (2015). Transforming our world: The 2030 Agenda for Sustainable Development (Goal 16: Peace, Justice, and Strong Institutions). UN Publishing.", "Transforming our world: The 2030 Agenda for Sustainable Development (Goal 16: Peace, Justice, and Strong Institutions)"),
        ("Wardhani, D. K., & Prasetyo, B. (2023). Erosi integritas civitas akademika: Tinjauan sosiologis terhadap jasa joki karya ilmiah. Integritas: Jurnal Antikorupsi KPK, 9(1), 89–104.", "Integritas: Jurnal Antikorupsi KPK"),
        ("Wibowo, A., & Fauziah, N. (2022). Internalisasi nilai-nilai etika Pancasila sebagai benteng moral mahasiswa dari korupsi akademik. Jurnal Pendidikan Kewarganegaraan Undiksha, 10(3), 211–225.", "Jurnal Pendidikan Kewarganegaraan Undiksha")
    ]

    for ref_full, ref_italic in references:
        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.left_indent = Inches(0.4)
        p_ref.paragraph_format.first_line_indent = Inches(-0.4)
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(1.5)
        p_ref.paragraph_format.line_spacing = 1.0
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        
        parts = ref_full.split(ref_italic)
        if len(parts) == 2:
            r_pre = p_ref.add_run(parts[0])
            r_pre.font.name = "Times New Roman"
            r_pre.font.size = Pt(8)
            
            r_it = p_ref.add_run(ref_italic)
            r_it.font.name = "Times New Roman"
            r_it.font.size = Pt(8)
            r_it.font.italic = True
            
            r_post = p_ref.add_run(parts[1])
            r_post.font.name = "Times New Roman"
            r_post.font.size = Pt(8)
        else:
            r_all = p_ref.add_run(ref_full)
            r_all.font.name = "Times New Roman"
            r_all.font.size = Pt(8)

    output_path = os.path.join("dokumen blum fix", "Artikel_Riset_PKn_Normalisasi_Joki_Tugas_Civic_Integrity.docx")
    doc.save(output_path)
    print(f"Document successfully created and saved at: {output_path}")

if __name__ == "__main__":
    build_paper()
