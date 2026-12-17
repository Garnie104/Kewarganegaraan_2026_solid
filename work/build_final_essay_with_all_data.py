import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_margins(cell, top=5, bottom=5, left=20, right=20):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_footer_page_number(doc):
    for sec in doc.sections:
        footer = sec.footer
        p = footer.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.first_line_indent = Inches(0)
        p.text = ""

def build_paper():
    doc = docx.Document()
    
    # Page setup: A4, 0.75 in top/bottom, 0.92 in left/right
    s = doc.sections[0]
    s.page_width = Inches(8.27)
    s.page_height = Inches(11.69)
    s.top_margin = Inches(0.75)
    s.bottom_margin = Inches(0.75)
    s.left_margin = Inches(0.92)
    s.right_margin = Inches(0.92)
    
    # Configure default Normal style
    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(11)
    style.font.color.rgb = RGBColor(0, 0, 0)
    
    # ===========================================================================
    # PAGE 1: COVER
    # ===========================================================================
    p_header = doc.add_paragraph()
    p_header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_header.paragraph_format.space_before = Pt(6)
    p_header.paragraph_format.space_after = Pt(14)
    p_header.paragraph_format.first_line_indent = Inches(0)
    r = p_header.add_run("ESAI PROYEK RISET")
    r.font.name = "Times New Roman"
    r.font.size = Pt(14)
    r.font.bold = True

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(22)
    p_title.paragraph_format.line_spacing = 1.15
    p_title.paragraph_format.first_line_indent = Inches(0)
    r = p_title.add_run("Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa:\nPencegahan Celah Korupsi Dana Publik di Lingkungan Kampus")
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.font.bold = True

    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(0)
    p_logo.paragraph_format.space_after = Pt(22)
    p_logo.paragraph_format.first_line_indent = Inches(0)
    
    logo_path = "work/telkom_logo.png" if os.path.exists("work/telkom_logo.png") else "telkom_logo.png"
    if os.path.exists(logo_path):
        p_logo.add_run().add_picture(logo_path, width=Inches(1.85))

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(18)
    p_sub.paragraph_format.line_spacing = 1.15
    p_sub.paragraph_format.first_line_indent = Inches(0)
    r = p_sub.add_run("Disusun untuk memenuhi tugas Proyek Riset\nMata Kuliah: Pendidikan Kewarganegaraan")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_group = doc.add_paragraph()
    p_group.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_group.paragraph_format.space_before = Pt(0)
    p_group.paragraph_format.space_after = Pt(24)
    p_group.paragraph_format.line_spacing = 1.15
    p_group.paragraph_format.first_line_indent = Inches(0)
    r = p_group.add_run("Disusun oleh Kelompok 1:\nRahmad Hamdi Siregar (101032330026)\nMuhammad Al Qarnie (101032330043)\nDaffa Hermansyah (101032330090)\nMuhammad Azhar Ismail (101032300061)\nAhmad Ghazali El-Faruqi Hsb (101032330080)\nFarrel Erza Farandi (101032330169)")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(0)
    p_inst.paragraph_format.space_after = Pt(0)
    p_inst.paragraph_format.line_spacing = 1.15
    p_inst.paragraph_format.first_line_indent = Inches(0)
    r = p_inst.add_run("Program Studi S1 Teknik Komputer\nFakultas Teknik Elektro\nTelkom University\nBandung\n2026")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    doc.add_page_break()

    # ===========================================================================
    # PAGE 2: I. Ringkasan, II. Latar Belakang, III. Cara Pengambilan Data
    # ===========================================================================
    p_h_ringkasan = doc.add_paragraph()
    p_h_ringkasan.paragraph_format.space_before = Pt(0)
    p_h_ringkasan.paragraph_format.space_after = Pt(2)
    p_h_ringkasan.paragraph_format.first_line_indent = Inches(0)
    p_h_ringkasan.paragraph_format.keep_with_next = True
    r = p_h_ringkasan.add_run("I. Ringkasan")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    p_ringkasan = doc.add_paragraph()
    p_ringkasan.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_ringkasan.paragraph_format.space_before = Pt(0)
    p_ringkasan.paragraph_format.space_after = Pt(3)
    p_ringkasan.paragraph_format.line_spacing = 1.07
    p_ringkasan.paragraph_format.first_line_indent = Inches(0.35)
    r = p_ringkasan.add_run("Survei 26 mahasiswa Tel-U membuktikan 92.3% menuntut saldo terbuka dan 76.9% resah rekening pribadi panitia. Berlandaskan etika Pancasila, riset ini merumuskan sistem kas digital guna menjamin akuntabilitas ormawa.")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_h_lb = doc.add_paragraph()
    p_h_lb.paragraph_format.space_before = Pt(3.5)
    p_h_lb.paragraph_format.space_after = Pt(2)
    p_h_lb.paragraph_format.first_line_indent = Inches(0)
    p_h_lb.paragraph_format.keep_with_next = True
    r = p_h_lb.add_run("II. Latar Belakang Masalah")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    lb_texts = [
        "Dalam aksi tanggap darurat bencana, organisasi mahasiswa (ormawa) kampus seperti himpunan dan unit pecinta alam kerap menghimpun dana sosial masyarakat melalui perbankan, dompet digital, maupun posko terbuka. Namun, penggalangan dana sukarela ini rentan mengalami kendala akuntabilitas apabila pencatatan mutasi kas masih manual sehingga publikasi laporan berlangsung lambat. Terkait hal tersebut, Mardiasmo (2018) menegaskan bahwa prinsip pertanggungjawaban dana publik mewajibkan adanya keterbukaan informasi keuangan agar donatur mengetahui aliran kas secara jelas dan terhindar dari prasangka.",
        "Topik ini kami pilih karena rekan kelompok kami aktif di bidang administrasi ormawa kegiatan alam terbuka Telkom University, sehingga kami memahami alur praktis di lapangan. Saat bencana, uang donasi sering ditampung di rekening pribadi bendahara demi kecepatan belanja darurat. Kebiasaan ini berisiko mencampurkan kas bantuan dengan saldo pribadi, pencatatan mutasi lambat, dan verifikasi transfer hanya mengandalkan tangkapan layar WhatsApp. Kajian tren korupsi ICW (2024) menunjukkan bahwa bantuan sosial sangat rawan diselewengkan apabila sistem pembukuannya tertutup.",
        "Tujuan penulisan ini ada tiga: (1) memetakan titik rawan tata kelola donasi pada ormawa kampus, (2) menganalisis akuntabilitas kas berlandaskan etika Sila Kedua dan Sila Kelima Pancasila, dan (3) merumuskan alternatif media pencatatan donasi digital yang terbuka bagi publik. Langkah ini mendukung gerakan integritas kampus serta target institusi yang transparan pada SDGs 16 (United Nations General Assembly [UNGA], 2015)."
    ]
    for p_idx, text in enumerate(lb_texts):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.line_spacing = 1.06
        p.paragraph_format.first_line_indent = Inches(0.35)
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)

    p_h_data = doc.add_paragraph()
    p_h_data.paragraph_format.space_before = Pt(3.5)
    p_h_data.paragraph_format.space_after = Pt(2)
    p_h_data.paragraph_format.first_line_indent = Inches(0)
    p_h_data.paragraph_format.keep_with_next = True
    r = p_h_data.add_run("III. Cara Pengambilan Data")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    p_data_intro = doc.add_paragraph()
    p_data_intro.paragraph_format.space_before = Pt(0)
    p_data_intro.paragraph_format.space_after = Pt(2)
    p_data_intro.paragraph_format.line_spacing = 1.05
    p_data_intro.paragraph_format.first_line_indent = Inches(0)
    r = p_data_intro.add_run("Kami memakai empat cara dalam pengambilan data penelitian yaitu:")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    methods = [
        "1. Dokumentasi: Mengumpulkan poster donasi, arsip catatan kas, format LPJ ormawa, dan Peraturan Rektor No. PU.010/AKD27/WR1-BAA/2020 tentang Pedoman Ormawa (Telkom University, 2020).",
        "2. Kajian Pustaka: Mempelajari UU No. 9 Tahun 1961 (Republik Indonesia, 1961) jo. Permensos No. 8/2021, delik penggelapan KUHP (Republik Indonesia, 2023), standar ISAK 35 (IAI, 2019), serta etika antikorupsi (Kemenristekdikti & KPK, 2018).",
        "3. Kuesioner Daring (Google Form): Menjaring data 26 responden mahasiswa aktif Telkom University (lintas FTE, FIF, FEB, FKB, FIT) guna memetakan persepsi transparansi donasi (instrumen kuesioner dapat diakses pada tautan publik Google Forms: https://docs.google.com/forms/d/19nQsQ-hoJmoLZ3SOveUISZh9KISPAstKVDzfqE3xvA0/viewform).",
        "4. Wawancara Mendalam Triangulasi: Berlandaskan etika kerahasiaan subjek (informed consent), kami mewawancarai empat pihak: donatur aktif (inisial AN), calon donatur (inisial AR), serta Sekretaris dan Bendahara ormawa dengan fokus lima pertanyaan:"
    ]
    for text in methods:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(1.5)
        p.paragraph_format.line_spacing = 1.05
        p.paragraph_format.first_line_indent = Inches(0.2)
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)

    questions = [
        "a. Bagaimana alur perizinan aksi donasi darurat di kampus serta status hukum rekening penampung?",
        "b. Bagaimana alur teknis verifikasi bukti transfer donatur dan penanganan potensi risiko selisih kas?",
        "c. Bagaimana pembagian tugas komando lapangan (SMC/SRU) dalam belanja darurat dan pengamanan nota?",
        "d. Seberapa rutin mutasi saldo disampaikan ke publik serta transparansi rilis LPJ di media sosial?",
        "e. Kendala apa pada pembukuan Excel lokal dan apa urgensi sistem informasi web mandiri (astacala.org)?"
    ]
    for q in questions:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(1.2)
        p.paragraph_format.line_spacing = 1.04
        p.paragraph_format.first_line_indent = Inches(0.35)
        r = p.add_run(q)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)

    doc.add_page_break()

    # ===========================================================================
    # PAGE 3: IV. Analisa, A. Identifikasi Masalah, Tabel 1, B. Nilai Pancasila
    # ===========================================================================
    p_h_analisa = doc.add_paragraph()
    p_h_analisa.paragraph_format.space_before = Pt(0)
    p_h_analisa.paragraph_format.space_after = Pt(0.5)
    p_h_analisa.paragraph_format.first_line_indent = Inches(0)
    p_h_analisa.paragraph_format.keep_with_next = True
    r = p_h_analisa.add_run("IV. Analisa")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    p_h_identifikasi = doc.add_paragraph()
    p_h_identifikasi.paragraph_format.space_before = Pt(0)
    p_h_identifikasi.paragraph_format.space_after = Pt(0.5)
    p_h_identifikasi.paragraph_format.first_line_indent = Inches(0)
    p_h_identifikasi.paragraph_format.keep_with_next = True
    r = p_h_identifikasi.add_run("A. Identifikasi Masalah Awal & Kerangka Data Lapangan")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    crisp_p27_31 = [
        "1. Izin Darurat & Rekening Yayasan: Survei mencatat 50% donatur memakai QRIS dan 38.5% ragu menyumbang (dikonfirmasi calon donatur AR). Sekretaris mengungkap donasi dibuka spontan tanpa izin kampus demi kecepatan tanggap bencana, sementara Bendahara menjelaskan kas dilindungi rekening resmi Yayasan Astacala (patuh UU No. 9/1961 dan bebas pajak), kontras dari ormawa yang memakai rekening pribadi.",
        "2. Komando SAR & Rekonsiliasi Kas: Survei mencatat 42.3% donatur konfirmasi via form dan 11.5% via WhatsApp (donatur AN mengaku transfer tanpa form). Sekretaris memaparkan aksi bencana memakai komando SAR (SMC, OSC, SRU) di mana pelaporan ditangani tim operasional. Bendahara memakai kode unik (Rp 50.001), namun terkendala validasi manual rekening koran.",
        "3. Akuntabilitas Belanja Lapangan (Kasus Starlink): Sebanyak 84.6% responden menuntut nota belanja fisik. Menjawab belanja darurat tanpa nota pasar, Bendahara Astacala membuktikan akuntabilitas nyata dengan membeli bantuan teknologi bernilai tinggi dari kota asal berfaktur resmi—seperti pengadaan unit internet satelit Starlink guna memulihkan komunikasi darurat bencana di Aceh/Sumatra.",
        "4. Publikasi Instagram & Kesenjangan Informasi: Sebanyak 92.3% donatur butuh pembaruan saldo dan 73.1% tidak memantau LPJ. Pengurus mengungkap saldo mingguan dirilis di grup internal, sedangkan medsos hanya menerima rilis berkala di Instagram yayasan. Ketiadaan data terbuka membuat donatur (AN) dan publik (AR) merasa laporan minim.",
        "5. Kebutuhan Sistem Digital Mandiri (astacala.org): Standar ISAK 35 (IAI, 2019) dan kajian ICW (2024) menuntut tata kelola terbuka. Sekretaris dan Bendahara mengonfirmasi pembukuan selama ini masih berbasis file Excel lokal yang merepotkan dan tertutup, sehingga ormawa kini merintis web portal di astacala.org yang didukung antusias oleh mahasiswa (AR) untuk pelacakan kas terbuka."
    ]
    for text in crisp_p27_31:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0.4)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.first_line_indent = Inches(0.2)
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)

    p_tbl_cap = doc.add_paragraph()
    p_tbl_cap.paragraph_format.space_before = Pt(0.5)
    p_tbl_cap.paragraph_format.space_after = Pt(0.5)
    p_tbl_cap.paragraph_format.first_line_indent = Inches(0)
    p_tbl_cap.paragraph_format.keep_with_next = True
    r = p_tbl_cap.add_run("Tabel 1. Data Survei Persepsi Akuntabilitas Donasi Ormawa Telkom University (2026, N=26)")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.bold = True

    # 5-row table
    table = doc.add_table(rows=5, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    col_widths = [Inches(2.4), Inches(1.0), Inches(3.0)]
    table_data = [
        ["Pernyataan Survei Donatur", "% Responden Setuju", "Keterangan & Analisis"],
        ["Donatur butuh update saldo real-time", "92.3%", "24 dari 26 responden (skor 4.54/5.00) menuntut mutasi saldo terbuka berkala."],
        ["Khawatir donasi masuk ke rekening pribadi", "76.9%", "20 dari 26 responden (skor 4.31/5.00) resah atas risiko percampuran kas."],
        ["Panitia wajib unggah nota belanja logistik", "84.6%", "22 dari 26 responden (skor 4.42/5.00) menuntut bukti kuitansi fisik belanja."],
        ["Pemantauan terhadap publikasi LPJ ormawa", "73.1% / 11.5%", "73.1% tidak memantau LPJ; 11.5% mendapati rilis LPJ terlambat."]
    ]

    for r_idx, row_data in enumerate(table_data):
        row = table.rows[r_idx]
        for c_idx, text in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.width = col_widths[c_idx]
            cell.text = text
            set_cell_margins(cell, top=3, bottom=3, left=14, right=14)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.first_line_indent = Inches(0)
            if c_idx == 1:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            elif r_idx == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(8.5)
                if r_idx == 0:
                    run.font.bold = True

    # Table borders XML
    tblPr = table._tbl.tblPr
    borders_xml = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>\n'
        f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>\n'
        f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>\n'
        f'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>\n'
        f'  <w:insideV w:val="none"/>\n'
        f'  <w:left w:val="none"/>\n'
        f'  <w:right w:val="none"/>\n'
        f'</w:tblBorders>'
    )
    tblPr.append(borders_xml)

    p_h_pancasila = doc.add_paragraph()
    p_h_pancasila.paragraph_format.space_before = Pt(1)
    p_h_pancasila.paragraph_format.space_after = Pt(0.5)
    p_h_pancasila.paragraph_format.first_line_indent = Inches(0)
    p_h_pancasila.paragraph_format.keep_with_next = True
    r = p_h_pancasila.add_run("B. Analisis dengan Nilai Pancasila")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    p_pan_intro = doc.add_paragraph()
    p_pan_intro.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_pan_intro.paragraph_format.space_before = Pt(0)
    p_pan_intro.paragraph_format.space_after = Pt(0.5)
    p_pan_intro.paragraph_format.line_spacing = 1.0
    p_pan_intro.paragraph_format.first_line_indent = Inches(0.35)
    r = p_pan_intro.add_run("Pancasila adalah kompas moral integritas bangsa (Kaelan & Zubaidi, 2016; Kemenristekdikti, 2016). Setiap rupiah donasi memuat amanah kemanusiaan yang wajib dipertanggungjawabkan secara jujur di hadapan Tuhan dan sesama.")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_h_sila2 = doc.add_paragraph()
    p_h_sila2.paragraph_format.space_before = Pt(0.5)
    p_h_sila2.paragraph_format.space_after = Pt(0.5)
    p_h_sila2.paragraph_format.first_line_indent = Inches(0)
    p_h_sila2.paragraph_format.keep_with_next = True
    r = p_h_sila2.add_run("Sila kedua. Sila “Kemanusiaan yang Adil dan Beradab” menuntut integritas moral (Kemenristekdikti, 2016) dan amanah publik (Kemenristekdikti & KPK, 2018) melalui empat sikap:")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    crisp_sila2 = [
        "1. Niat tulus: Donatur menyumbang atas dasar empati, pantang bagi pengurus menyalahgunakan kas demi kepentingan pribadi.",
        "2. Menghargai donatur: Keterbukaan nota fisik dan mutasi kas adalah adab memuliakan donatur (diharapkan narasumber AN dan AR).",
        "3. Rekening resmi: Pemakaian rekening yayasan berbadan hukum menegakkan komitmen moral menolak percampuran rekening pribadi.",
        "4. Amanah kemanusiaan: Menyalurkan bantuan tepat guna membuktikan keluhuran budi pengurus memegang amanah donasi."
    ]
    for text in crisp_sila2:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0.4)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.first_line_indent = Inches(0.2)
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)

    p_h_sila5 = doc.add_paragraph()
    p_h_sila5.paragraph_format.space_before = Pt(0.5)
    p_h_sila5.paragraph_format.space_after = Pt(0.5)
    p_h_sila5.paragraph_format.first_line_indent = Inches(0)
    p_h_sila5.paragraph_format.keep_with_next = True
    r = p_h_sila5.add_run("Sila kelima. Sila “Keadilan Sosial bagi Seluruh Rakyat Indonesia” menuntut keadilan dan keterbukaan dalam tiga hal:")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    crisp_sila5 = [
        "1. Keadilan korban: Penyaluran tepat sasaran, seperti pengadaan Starlink pada bencana Sumatra, memenuhi hak korban secara adil.",
        "2. Keadilan informasi: Donatur berhak mengetahui alur kas bantuan secara transparan melalui sistem pelaporan terbuka.",
        "3. Marwah ormawa: Pembukuan yang tertib dan bebas manipulasi menegakkan marwah keadilan sosial mahasiswa."
    ]
    for text in crisp_sila5:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0.4)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.first_line_indent = Inches(0.2)
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)

    doc.add_page_break()

    # ===========================================================================
    # PAGE 4: V. Dasar Hukum, VI. Penilaian, VII. Rekomendasi, VIII. Kesimpulan
    # ===========================================================================
    p_h_dh = doc.add_paragraph()
    p_h_dh.paragraph_format.space_before = Pt(0)
    p_h_dh.paragraph_format.space_after = Pt(2.5)
    p_h_dh.paragraph_format.first_line_indent = Inches(0)
    p_h_dh.paragraph_format.keep_with_next = True
    r = p_h_dh.add_run("V. Dasar Hukum")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    p_dh = doc.add_paragraph()
    p_dh.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_dh.paragraph_format.space_before = Pt(0)
    p_dh.paragraph_format.space_after = Pt(4.5)
    p_dh.paragraph_format.line_spacing = 1.13
    p_dh.paragraph_format.first_line_indent = Inches(0.35)
    r = p_dh.add_run("Penggalangan dana donasi publik diatur dalam UU No. 9 Tahun 1961 tentang Pengumpulan Uang atau Barang (Republik Indonesia, 1961) jo. Permensos No. 8 Tahun 2021 dan Permensos No. 8 Tahun 2024 (Kemensos RI, 2021) tentang izin dan pelaporan donasi masyarakat. Terhadap penyimpangan dana sumbangan yang dipercayakan kepada pengurus organisasi kemahasiswaan, delik pidana yang berlaku adalah penggelapan dalam jabatan berdasarkan Pasal 486–488 KUHP baru (Republik Indonesia, 2023), bukan Pasal 8 UU Tipikor karena mahasiswa bukan aparatur sipil negara. Di lingkungan kampus, Peraturan Rektor No. PU.010/AKD27/WR1-BAA/2020 mewajibkan pembukuan yang tertib dan audit LPJ ormawa (Telkom University, 2020). Ketentuan ini berpijak pada UUD 1945 Pasal 31 ayat (3) serta UU Sisdiknas No. 20 Tahun 2003 (Republik Indonesia, 2003) untuk membangun akhlak mulia sivitas akademika, yang ditegaskan kembali dalam Permendiktisaintek No. 39 Tahun 2025 tentang penjaminan mutu tata kelola perguruan tinggi (Kemendiktisaintek, 2025).")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_h_penilaian = doc.add_paragraph()
    p_h_penilaian.paragraph_format.space_before = Pt(5)
    p_h_penilaian.paragraph_format.space_after = Pt(2.5)
    p_h_penilaian.paragraph_format.first_line_indent = Inches(0)
    p_h_penilaian.paragraph_format.keep_with_next = True
    r = p_h_penilaian.add_run("VI. Penilaian Kami")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    p_penilaian = doc.add_paragraph()
    p_penilaian.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_penilaian.paragraph_format.space_before = Pt(0)
    p_penilaian.paragraph_format.space_after = Pt(4.5)
    p_penilaian.paragraph_format.line_spacing = 1.13
    p_penilaian.paragraph_format.first_line_indent = Inches(0.35)
    r = p_penilaian.add_run("Berdasarkan hasil survei 26 responden dan wawancara mendalam bersama donatur, non-donatur, sekretaris, serta bendahara ormawa, kami menilai kendala akuntabilitas donasi kampus bukan berakar dari niat jahat pengurus, melainkan kelemahan sistem administrasi manual. Penyerapan fokus pengurus pada komando lapangan SAR (SMC/SRU) demi penyelamatan korban membuat pembukuan keuangan berbasis file Excel lokal dan validasi rekening koran manual tertunda. Keberhasilan Yayasan Astacala memayungi legalitas kas dan merintis portal astacala.org membuktikan bahwa integritas kemanusiaan mahasiswa memerlukan dukungan infrastruktur teknologi informasi yang adaptif.")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_h_rek = doc.add_paragraph()
    p_h_rek.paragraph_format.space_before = Pt(5)
    p_h_rek.paragraph_format.space_after = Pt(2.5)
    p_h_rek.paragraph_format.first_line_indent = Inches(0)
    p_h_rek.paragraph_format.keep_with_next = True
    r = p_h_rek.add_run("VII. Rekomendasi")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    p_rek = doc.add_paragraph()
    p_rek.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_rek.paragraph_format.space_before = Pt(0)
    p_rek.paragraph_format.space_after = Pt(4.5)
    p_rek.paragraph_format.line_spacing = 1.13
    p_rek.paragraph_format.first_line_indent = Inches(0.35)
    r = p_rek.add_run("(1) Menyediakan sistem kas donasi digital terbuka (open ledger publik seperti Google Sheets atau portal mandiri astacala.org yang didukung 65.4% responden) agar mutasi kas dan bukti nota terverifikasi secara transparan. (2) Menerbitkan SOP perizinan kilat (fast-track disaster permission) dari pihak kampus serta mewajibkan rekening donasi resmi berbadan hukum yayasan/lembaga (didukung 19.2% responden) guna melarang pemakaian rekening pribadi panitia. (3) Memprioritaskan pengadaan logistik terencana dengan faktur resmi dari penyedia terpercaya (sebagaimana pengadaan Starlink pada bencana Sumatra) guna mengamankan akuntabilitas bukti belanja. (4) Merilis pemaparan rekapitulasi berkala di media sosial umum tiap 1–2 hari (solusi utama pilihan 34.6% responden) serta mempublikasikan LPJ ringkas maksimal 7 hari pasca-kegiatan.")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_h_kes = doc.add_paragraph()
    p_h_kes.paragraph_format.space_before = Pt(5)
    p_h_kes.paragraph_format.space_after = Pt(2.5)
    p_h_kes.paragraph_format.first_line_indent = Inches(0)
    p_h_kes.paragraph_format.keep_with_next = True
    r = p_h_kes.add_run("VIII. Kesimpulan")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    p_kes = doc.add_paragraph()
    p_kes.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_kes.paragraph_format.space_before = Pt(0)
    p_kes.paragraph_format.space_after = Pt(0)
    p_kes.paragraph_format.line_spacing = 1.13
    p_kes.paragraph_format.first_line_indent = Inches(0.35)
    r = p_kes.add_run("Pengelolaan donasi kemanusiaan oleh organisasi mahasiswa di kampus merupakan wujud kepedulian sosial yang mengamalkan Sila Kedua dan Sila Kelima Pancasila. Niat luhur menolong sesama harus ditopang tata kelola berbadan hukum dan sistem pembukuan digital yang transparan agar kepercayaan publik tetap kokoh. Melalui perpaduan nilai integritas sivik Pancasila dan keahlian Teknik Komputer, ormawa kampus dapat menjadi pelopor gerakan antikorupsi, menjaga kehormatan lingkungan akademik, serta menyukseskan target institusi yang akuntabel pada SDGs 16 (UNGA, 2015).")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    doc.add_page_break()

    # ===========================================================================
    # PAGE 5: DAFTAR PUSTAKA & LAMPIRAN DOKUMENTASI WAWANCARA
    # ===========================================================================
    p_h_dp = doc.add_paragraph()
    p_h_dp.paragraph_format.space_before = Pt(0)
    p_h_dp.paragraph_format.space_after = Pt(3)
    p_h_dp.paragraph_format.first_line_indent = Inches(0)
    p_h_dp.paragraph_format.keep_with_next = True
    r = p_h_dp.add_run("Daftar Pustaka")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    references = [
        "Ikatan Akuntan Indonesia. (2019). Interpretasi Standar Akuntansi Keuangan 35: Penyajian Laporan Keuangan Entitas Berorientasi Nonlaba. Jakarta: Dewan Standar Akuntansi Keuangan IAI. https://www.iaiglobal.or.id",
        "Indonesia Corruption Watch. (2024). Laporan Hasil Pemantauan Tren Penindakan Korupsi Tahun 2023. Jakarta: Indonesia Corruption Watch. https://antikorupsi.org",
        "Kaelan, & Zubaidi, A. (2016). Pendidikan Kewarganegaraan untuk Perguruan Tinggi (Edisi Revisi). Yogyakarta: Penerbit Paradigma.",
        "Kelompok 1 BS1TK-47-REG-03. (2026). Kuesioner Persepsi Akuntabilitas Donasi Ormawa Telkom University [Dataset]. Google Forms. https://docs.google.com/forms/d/19nQsQ-hoJmoLZ3SOveUISZh9KISPAstKVDzfqE3xvA0/viewform",
        "Kementerian Pendidikan Tinggi, Sains, dan Teknologi. (2025). Peraturan Menteri Pendidikan Tinggi, Sains, dan Teknologi Nomor 39 Tahun 2025 tentang Penjaminan Mutu Pendidikan Tinggi. Jakarta: Kemendiktisaintek RI. https://peraturan.bpk.go.id",
        "Kementerian Riset, Teknologi, dan Pendidikan Tinggi. (2016). Pendidikan Kewarganegaraan untuk Perguruan Tinggi. Jakarta: Ditjen Belmawa Kemenristekdikti RI. https://lldikti6.kemdikbud.go.id",
        "Kementerian Riset, Teknologi, dan Pendidikan Tinggi, & Komisi Pemberantasan Korupsi. (2018). Pendidikan Antikorupsi untuk Perguruan Tinggi (Edisi Revisi). Jakarta: Ditjen Belmawa Kemenristekdikti RI. https://aclc.kpk.go.id",
        "Kementerian Sosial Republik Indonesia. (2021). Peraturan Menteri Sosial Nomor 8 Tahun 2021 tentang Penyelenggaraan Pengumpulan Uang atau Barang. Jakarta: Kemensos RI. https://peraturan.bpk.go.id",
        "Mardiasmo. (2018). Akuntansi Sektor Publik (Edisi Terbaru). Yogyakarta: Penerbit Andi.",
        "Republik Indonesia. (1961). Undang-Undang Republik Indonesia Nomor 9 Tahun 1961 tentang Pengumpulan Uang atau Barang. Lembaran Negara RI Tahun 1961 Nomor 214. https://peraturan.bpk.go.id",
        "Republik Indonesia. (2003). Undang-Undang Republik Indonesia Nomor 20 Tahun 2003 tentang Sistem Pendidikan Nasional. Lembaran Negara RI Tahun 2003 Nomor 78. https://peraturan.bpk.go.id",
        "Republik Indonesia. (2023). Undang-Undang Republik Indonesia Nomor 1 Tahun 2023 tentang Kitab Undang-Undang Hukum Pidana (Pasal 486–488). Lembaran Negara RI Tahun 2023 Nomor 1. https://peraturan.bpk.go.id",
        "Telkom University. (2020). Peraturan Rektor Nomor PU.010/AKD27/WR1-BAA/2020 tentang Pedoman Umum Organisasi Mahasiswa Telkom University. Bandung: Telkom University.",
        "United Nations General Assembly. (2015). Transforming our world: The 2030 Agenda for Sustainable Development (Resolution A/RES/70/1). New York: United Nations. https://sdgs.un.org"
    ]
    for ref in references:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.left_indent = Inches(0.35)
        p.paragraph_format.first_line_indent = Inches(-0.35)
        r = p.add_run(ref)
        r.font.name = "Times New Roman"
        r.font.size = Pt(8.5)

    # Lampiran Dokumentasi Wawancara di bagian bawah Halaman 5
    p_dok_h = doc.add_paragraph()
    p_dok_h.paragraph_format.space_before = Pt(6)
    p_dok_h.paragraph_format.space_after = Pt(2)
    p_dok_h.paragraph_format.first_line_indent = Inches(0)
    p_dok_h.paragraph_format.keep_with_next = True
    r = p_dok_h.add_run("Lampiran 1. Dokumentasi Wawancara Lapangan (Tersamar/Anonim)")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.bold = True

    # 1-row, 3-column table for side-by-side interview documentation
    dok_table = doc.add_table(rows=1, cols=3)
    dok_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    dok_table.autofit = False

    sekre_img = "Dokumentasi/Wawancara dengan bendahara & Sekre.jpg" if os.path.exists("Dokumentasi/Wawancara dengan bendahara & Sekre.jpg") else "Dokumentasi/Wawancara dengan bendahara & Sekre.png"
    dok_items = [
        (sekre_img, "(a) Pengurus Ormawa (Bendahara & Sekre)"),
        ("Dokumentasi/Wawancara dengan mahasiswa - Pernah Donasi.jpeg", "(b) Mahasiswa Donatur (Inisial AN)"),
        ("Dokumentasi/Wawancara dengan mahasiswa - Blum Pernah Donasi.png", "(c) Mahasiswa Non-Donatur (Inisial AR)")
    ]

    for c_idx, (img_path, caption) in enumerate(dok_items):
        cell = dok_table.rows[0].cells[c_idx]
        cell.width = Inches(2.14)
        set_cell_margins(cell, top=2, bottom=2, left=4, right=4)
        p_img = cell.paragraphs[0]
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(0)
        p_img.paragraph_format.space_after = Pt(1)
        if os.path.exists(img_path):
            p_img.add_run().add_picture(img_path, width=Inches(2.05))
        
        p_cap = cell.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(0)
        p_cap.paragraph_format.space_after = Pt(0)
        r = p_cap.add_run(caption)
        r.font.name = "Times New Roman"
        r.font.size = Pt(8)
        r.font.bold = True

    doc.add_page_break()

    # ===========================================================================
    # PAGE 6: POSTER INFOGRAFIS (FULL PAGE IMAGE)
    # ===========================================================================
    p_lamp_title = doc.add_paragraph()
    p_lamp_title.paragraph_format.space_before = Pt(0)
    p_lamp_title.paragraph_format.space_after = Pt(2)
    p_lamp_title.paragraph_format.first_line_indent = Inches(0)
    p_lamp_title.paragraph_format.keep_with_next = True
    r = p_lamp_title.add_run("Lampiran 2. Poster Infografis Riset")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    p_post = doc.add_paragraph()
    p_post.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_post.paragraph_format.space_before = Pt(0)
    p_post.paragraph_format.space_after = Pt(0)
    p_post.paragraph_format.first_line_indent = Inches(0)
    
    poster_path = "work/poster_donasi_ormawa.png" if os.path.exists("work/poster_donasi_ormawa.png") else "poster_donasi_ormawa.png"
    if os.path.exists(poster_path):
        p_post.add_run().add_picture(poster_path, width=Inches(5.90))

    # Add page numbers to footers
    add_footer_page_number(doc)

    out_dir = "dokumen blum fix"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx")
    doc.save(out_path)
    print(f"Master document successfully rebuilt at: {out_path}")

if __name__ == "__main__":
    build_paper()
