import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_margins(cell, top=30, bottom=30, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)

def set_table_borders(table, color="000000", sz_outer="6", sz_inner="4", inner_color="CCCCCC"):
    tblPr = table._tbl.tblPr
    borders_xml = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>\n'
        f'  <w:top w:val="single" w:sz="{sz_outer}" w:space="0" w:color="{color}"/>\n'
        f'  <w:bottom w:val="single" w:sz="{sz_outer}" w:space="0" w:color="{color}"/>\n'
        f'  <w:insideH w:val="single" w:sz="{sz_inner}" w:space="0" w:color="{inner_color}"/>\n'
        f'  <w:insideV w:val="none"/>\n'
        f'  <w:left w:val="none"/>\n'
        f'  <w:right w:val="none"/>\n'
        f'</w:tblBorders>'
    )
    tblPr.append(borders_xml)

def add_page_number_to_footer(doc):
    section = doc.sections[0]
    section.different_first_page_header_footer = True
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.first_line_indent = Inches(0)
    run = p.add_run()
    run.font.name = "Times New Roman"
    run.font.size = Pt(10)
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

def add_heading_p(doc, text, size_pt=11.0, space_before=3.0, space_after=1.5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.05
    p.paragraph_format.first_line_indent = Inches(0)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size_pt)
    r.font.bold = True
    return p

def add_body_p(doc, text, size_pt=10.0, space_before=0, space_after=2.0, line_spacing=1.06, first_indent=0.30, align=WD_ALIGN_PARAGRAPH.JUSTIFY, bold_prefix=None):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    p.paragraph_format.first_line_indent = Inches(first_indent)
    if bold_prefix:
        r_b = p.add_run(bold_prefix)
        r_b.font.name = "Times New Roman"
        r_b.font.size = Pt(size_pt)
        r_b.font.bold = True
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size_pt)
    return p

def build_perfected_doc():
    doc = docx.Document()

    # Page setup: A4, 0.72 in top/bottom, 0.90 in left/right
    s = doc.sections[0]
    s.page_width = Inches(8.27)
    s.page_height = Inches(11.69)
    s.top_margin = Inches(0.72)
    s.bottom_margin = Inches(0.72)
    s.left_margin = Inches(0.90)
    s.right_margin = Inches(0.90)

    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(10)
    style.font.color.rgb = RGBColor(0, 0, 0)

    add_page_number_to_footer(doc)

    # =========================================================================
    # PAGE 1: COVER
    # =========================================================================
    p_header = doc.add_paragraph()
    p_header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_header.paragraph_format.space_before = Pt(12)
    p_header.paragraph_format.space_after = Pt(16)
    r = p_header.add_run("LAPORAN PROYEK RISET")
    r.font.name = "Times New Roman"
    r.font.size = Pt(14)
    r.font.bold = True

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(24)
    p_title.paragraph_format.line_spacing = 1.2
    r = p_title.add_run("Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa:\nPencegahan Celah Korupsi Dana Publik di Lingkungan Kampus")
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.font.bold = True

    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(0)
    p_logo.paragraph_format.space_after = Pt(24)
    logo_path = "work/extracted_imgs/image1.png" if os.path.exists("work/extracted_imgs/image1.png") else "work/telkom_logo.png"
    if os.path.exists(logo_path):
        p_logo.add_run().add_picture(logo_path, width=Inches(1.85))

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(20)
    p_sub.paragraph_format.line_spacing = 1.2
    r = p_sub.add_run("Disusun untuk memenuhi tugas Proyek Riset\nMata Kuliah: Pendidikan Kewarganegaraan\nDosen Pengampu: Dr. Epin Saepudin, M.Pd.")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p_group = doc.add_paragraph()
    p_group.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_group.paragraph_format.space_before = Pt(0)
    p_group.paragraph_format.space_after = Pt(28)
    p_group.paragraph_format.line_spacing = 1.2
    r_g1 = p_group.add_run("Disusun oleh Kelompok 1:\n")
    r_g1.font.name = "Times New Roman"
    r_g1.font.size = Pt(11)
    r_g1.font.bold = True
    r_g2 = p_group.add_run(
        "Rahmad Hamdi Siregar (101032330026)\n"
        "Muhammad Al Qarnie (101032330043)\n"
        "Daffa Hermansyah (101032330090)\n"
        "Muhammad Azhar Ismail (101032300061)\n"
        "Ahmad Ghazali El-Faruqi Hsb (101032330080)\n"
        "Farrel Erza Farandi (101032330169)"
    )
    r_g2.font.name = "Times New Roman"
    r_g2.font.size = Pt(11)

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(0)
    p_inst.paragraph_format.space_after = Pt(0)
    p_inst.paragraph_format.line_spacing = 1.2
    r = p_inst.add_run("Program Studi S1 Teknik Komputer\nFakultas Teknik Elektro\nTelkom University\nBandung\n2026")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

    doc.add_page_break()

    # =========================================================================
    # PAGE 2: I. Ringkasan, II. Latar Belakang Masalah, III. Cara Pengambilan Data
    # =========================================================================
    add_heading_p(doc, "I. Ringkasan", size_pt=11.0, space_before=0, space_after=2.0)
    # 28 words (< 30 words requirement, covers method, N=30 sample, findings, Pancasila, conclusions)
    add_body_p(
        doc,
        "Riset mixed-methods pada 30 mahasiswa Telkom University membuktikan 93,3% responden menuntut saldo terbuka dan 76,7% resah rekening pribadi. Berlandaskan Pancasila, direkomendasikan SOP izin kilat dan open ledger digital.",
        size_pt=10.5, space_after=3.5, line_spacing=1.08, first_indent=0.30
    )

    add_heading_p(doc, "II. Latar Belakang Masalah", size_pt=11.0, space_before=3.0, space_after=2.0)
    add_body_p(
        doc,
        "Dalam aksi tanggap darurat bencana, organisasi mahasiswa (ormawa) kampus kerap menghimpun dana sosial publik melalui perbankan, dompet digital, maupun posko terbuka. Penggalangan dana sukarela ini memiliki kerentanan akuntabilitas tinggi apabila pencatatan mutasi kas masih bertumpu pada spreadsheet lokal sehingga laporan pertanggungjawaban (LPJ) tertunda. Mardiasmo (2018) menegaskan bahwa tata kelola dana publik menuntut pertanggungjawaban transparan agar aliran kas terverifikasi secara objektif dan bebas dari asimetri informasi.",
        size_pt=10.5, space_after=2.5, line_spacing=1.08, first_indent=0.30
    )
    add_body_p(
        doc,
        "Berdasarkan observasi pada publikasi aksi sosial kemahasiswaan, penggalangan dana darurat kerap mencantumkan rekening perbankan atau dompet digital pribadi pengurus demi kecepatan transaksi logistik. Kebiasaan ini memicu keraguan publik, sebagaimana dibuktikan oleh survei kami terhadap 30 mahasiswa Telkom University di mana 76,7% responden mengkhawatirkan risiko percampuran kas bantuan pada rekening pribadi panitia dan 43,3% ragu berdonasi karena ketidakjelasan status rekening (Kelompok 1, 2026). Kajian Indonesia Corruption Watch (ICW, 2024) turut mengonfirmasi bahwa penghimpunan dana sosial kemanusiaan rentan diselewengkan apabila sistem pembukuannya tertutup. Guna membedah dinamika tersebut secara faktual, penelitian ini mengambil studi kasus pada salah satu organisasi kemahasiswaan pecinta alam (Ormawa X) di Telkom University yang aktif dalam operasi tanggap bencana.",
        size_pt=10.5, space_after=2.5, line_spacing=1.08, first_indent=0.30
    )
    add_body_p(
        doc,
        "Penelitian ini bertujuan: (1) mengidentifikasi titik rawan administratif tata kelola donasi kemahasiswaan, (2) menganalisis akuntabilitas kas berlandaskan etika Sila Kedua dan Sila Kelima Pancasila, serta (3) merumuskan model pencatatan kas digital terbuka (open ledger) beserta rencana kerja implementasinya. Langkah ini diarahkan untuk menumbuhkan budaya integritas sivik (civic integrity) di lingkungan kampus sekaligus mendukung target kelembagaan yang efektif, akuntabel, dan transparan pada SDGs 16 (United Nations General Assembly [UNGA], 2015).",
        size_pt=10.5, space_after=3.5, line_spacing=1.08, first_indent=0.30
    )

    add_heading_p(doc, "III. Cara Pengambilan Data", size_pt=11.0, space_before=3.0, space_after=2.0)
    add_body_p(
        doc,
        "Penelitian ini menerapkan metode kombinasi (mixed-methods sequential explanatory), di mana pemetaan kuantitatif melalui survei diperdalam dengan penelusuran kualitatif melalui empat tahapan terstruktur:",
        size_pt=10.5, space_after=2.0, line_spacing=1.06, first_indent=0.0
    )
    add_body_p(
        doc,
        "Mengkaji poster aksi donasi, arsip pencatatan kas, draf LPJ operasional ormawa, serta Peraturan Rektor No. PU.010/AKD27/WR1-BAA/2020 tentang Pedoman Ormawa (Telkom University, 2020).",
        size_pt=10.0, space_after=1.8, line_spacing=1.06, first_indent=0.15, bold_prefix="1. Dokumentasi: "
    )
    add_body_p(
        doc,
        "Mempelajari UU No. 9 Tahun 1961 (Republik Indonesia, 1961), Permensos No. 8 Tahun 2021 (Kementerian Sosial RI, 2021), delik penggelapan Pasal 486–488 KUHP (Republik Indonesia, 2023), standar pelaporan entitas nonlaba ISAK 35 (Ikatan Akuntan Indonesia [IAI], 2019), serta modul pendidikan antikorupsi (Kemenristekdikti & KPK, 2018).",
        size_pt=10.0, space_after=1.8, line_spacing=1.06, first_indent=0.15, bold_prefix="2. Kajian Pustaka: "
    )
    add_body_p(
        doc,
        "Menjaring data primer dari 30 mahasiswa aktif Telkom University lintas lima fakultas (FTE 86,7%, FEB 3,3%, FIF 3,3%, FKB 3,3%, dan FIT 3,3%) via Google Forms (https://docs.google.com/forms/d/19nQsQ-hoJmoLZ3SOveUISZh9KISPAstKVDzfqE3xvA0/viewform) (Kelompok 1, 2026). Alasan pemilihan sampel: Jumlah 30 responden memenuhi batas minimum kecukupan sampel statistik deskriptif dan dipilih secara purposive random sampling dengan kriteria mahasiswa aktif yang pernah berdonasi (26,7%) maupun calon donatur potensial (73,3%) yang terpapar informasi aksi kemanusiaan kampus, guna memetakan tingkat kepercayaan dan ekspektasi transparansi konstituen secara representatif.",
        size_pt=10.0, space_after=1.8, line_spacing=1.06, first_indent=0.15, bold_prefix="3. Kuesioner Daring (N = 30): "
    )
    add_body_p(
        doc,
        "Melaksanakan wawancara terstruktur berbasis informed consent bersama empat informan dari dua kalangan berbeda: pengelola internal (Bendahara dan Sekretaris Ormawa X) serta konstituen eksternal (mahasiswa donatur aktif berinisial AN dan calon donatur kritis berinisial AR). Alasan pemilihan informan: Keempat pihak dipilih secara purposive sampling untuk melakukan triangulasi sumber guna menguji kesesuaian antara klaim prosedur internal pengurus dengan realitas pengalaman donatur di lapangan melalui lima fokus pertanyaan:",
        size_pt=10.0, space_after=1.5, line_spacing=1.06, first_indent=0.15, bold_prefix="4. Wawancara Mendalam Triangulasi (4 Informan Kunci): "
    )

    qs = [
        "a. Bagaimana alur perizinan aksi donasi darurat di kampus serta status hukum rekening penampung yayasan mitra?",
        "b. Bagaimana alur teknis verifikasi bukti transfer donatur dan penanganan risiko selisih kas di lapangan?",
        "c. Bagaimana pembagian tugas komando lapangan (SMC/OSC/SRU) dalam belanja darurat dan pengamanan bukti nota?",
        "d. Bagaimana periodisitas penyampaian mutasi saldo ke publik serta transparansi rilis LPJ di media sosial?",
        "e. Apa kendala pembukuan spreadsheet lokal serta urgensi pengembangan sistem informasi web mandiri terintegrasi?"
    ]
    for q in qs:
        add_body_p(doc, q, size_pt=9.5, space_after=1.0, line_spacing=1.03, first_indent=0.30, align=WD_ALIGN_PARAGRAPH.LEFT)

    doc.add_page_break()

    # =========================================================================
    # PAGE 3: IV. Analisa (A. Identifikasi Masalah + Gambar 1 + Tabel 1 + B. Pancasila)
    # =========================================================================
    add_heading_p(doc, "IV. Analisa", size_pt=11.0, space_before=0, space_after=1.0)
    add_heading_p(doc, "A. Identifikasi Masalah Awal & Kerangka Data Lapangan", size_pt=10.0, space_before=0, space_after=1.0)

    analisa_items = [
        ("1. Legalitas Izin & Status Rekening: ", "Survei (N = 30) membuktikan 46,7% responden berdonasi via QRIS, 10,0% via transfer bank, dan 43,3% ragu menyumbang karena khawatir dana masuk ke rekening pribadi atau modus penipuan pihak ketiga (dikonfirmasi narasumber AR serta masukan terbuka responden). Sekretaris Ormawa X mengungkap aksi darurat kerap dibuka spontan tanpa izin birokrasi kampus demi kecepatan respons bencana. Namun, Bendahara menegaskan kas dihimpun melalui rekening resmi yayasan mitra berbadan hukum yang patuh UU No. 9 Tahun 1961 (Republik Indonesia, 1961), memitigasi peluang (opportunity) percampuran dana dalam teori Fraud Triangle (Kemenristekdikti & KPK, 2018)."),
        ("2. Komando Operasi SAR & Rekonsiliasi Kas: ", "Sebanyak 36,7% responden mengonfirmasi transfer via Google Form, 10,0% via WhatsApp, dan 10,0% tanpa konfirmasi (dikonfirmasi donatur AN). Sekretaris memaparkan operasi bencana menggunakan sistem komando SAR (SMC, OSC, SRU) sehingga sumber daya terfokus pada evakuasi korban. Meski Bendahara telah menerapkan kode nominal unik (Rp50.001), rekonsiliasi tetap terhambat pengecekan mutasi rekening koran secara manual."),
        ("3. Akuntabilitas Belanja Lapangan (Kasus Starlink): ", "Sebanyak 86,7% responden menuntut unggahan bukti nota fisik (skor 4,47/5,00). Menjawab kendala ketiadaan kuitansi di pasar darurat bencana, Bendahara Ormawa X mengalihkan pengadaan pada barang berteknologi tinggi dari kota asal yang memiliki faktur resmi, seperti pembelian unit internet satelit Starlink guna memulihkan komunikasi darurat di wilayah bencana Sumatra."),
        ("4. Asimetri Informasi & Publikasi Laporan: ", "Sebanyak 93,3% responden menuntut pembaruan saldo berkala (skor 4,53/5,00), namun 76,7% tidak memantau LPJ akhir dan 10,0% mendapati LPJ terlambat. Responden yang pernah menjadi penyalur donasi menegaskan bahwa pembaruan rutin di media sosial adalah kewajiban moral pengelola guna mencegah asimetri informasi (Mardiasmo, 2018) sebagaimana dikeluhkan donatur AN."),
        ("5. Kebutuhan Sistem Digital Terpadu: ", "Standar ISAK 35 (IAI, 2019) dan kajian ICW (2024) menuntut pelaporan entitas nonlaba yang terverifikasi publik. Survei mencatat 70,0% responden memprioritaskan pembaruan mutasi berkala tiap 1–2 hari (40,0%) dan portal spreadsheet/web publik (30,0%) (Kelompok 1, 2026). Bendahara mengakui file Excel lokal rentan desinkronisasi, sehingga pengembangan portal web mandiri ormawa menjadi kebutuhan mendesak.")
    ]
    for prefix, body in analisa_items:
        add_body_p(doc, body, size_pt=9.2, space_after=1.0, line_spacing=1.02, first_indent=0.15, bold_prefix=prefix)

    # Gambar 1: Diagram Hasil Survei (N=30)
    p_fig = doc.add_paragraph()
    p_fig.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_fig.paragraph_format.space_before = Pt(1.5)
    p_fig.paragraph_format.space_after = Pt(0.5)
    p_fig.paragraph_format.keep_with_next = True
    if os.path.exists("work/diagram_survei_ormawa.png"):
        p_fig.add_run().add_picture("work/diagram_survei_ormawa.png", width=Inches(6.25))

    p_fig_cap = doc.add_paragraph()
    p_fig_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_fig_cap.paragraph_format.space_before = Pt(0)
    p_fig_cap.paragraph_format.space_after = Pt(2.0)
    r_fc = p_fig_cap.add_run("Gambar 1. Diagram Persepsi Akuntabilitas dan Prioritas Solusi Transparansi Donasi Ormawa (Kelompok 1, 2026, N=30)")
    r_fc.font.name = "Times New Roman"
    r_fc.font.size = Pt(8.5)
    r_fc.font.bold = True

    # Tabel 1
    p_tbl_cap = doc.add_paragraph()
    p_tbl_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_tbl_cap.paragraph_format.space_before = Pt(1.0)
    p_tbl_cap.paragraph_format.space_after = Pt(1.0)
    p_tbl_cap.paragraph_format.keep_with_next = True
    r_tc = p_tbl_cap.add_run("Tabel 1. Matriks Data Survei Kuesioner & Triangulasi Wawancara Lapangan (2026, N=30)")
    r_tc.font.name = "Times New Roman"
    r_tc.font.size = Pt(8.5)
    r_tc.font.bold = True

    t1 = doc.add_table(rows=5, cols=3)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    t1.autofit = False
    t1_widths = [Inches(2.15), Inches(1.05), Inches(3.25)]
    t1_data = [
        ["Indikator Survei Donatur", "Proporsi & Skor", "Temuan Triangulasi & Analisis Teoretis"],
        ["Kebutuhan update saldo berkala (real-time)", "93,3% (28/30)\nSkor 4,53/5,00", "Publik menuntut keterbukaan mutasi kas rutin setiap 1–2 hari (40,0%) guna mencegah asimetri informasi (Mardiasmo, 2018)."],
        ["Kekhawatiran pemakaian rekening pribadi", "76,7% (23/30)\nSkor 4,30/5,00", "43,3% ragu menyumbang karena risiko rekening pribadi (AR); Ormawa X memitigasinya melalui rekening resmi yayasan (UU No. 9/1961)."],
        ["Kewajiban unggah bukti nota belanja fisik", "86,7% (26/30)\nSkor 4,47/5,00", "Mengatasi ketiadaan nota pasar darurat, pengurus memprioritaskan pengadaan berfaktur resmi seperti unit internet satelit Starlink."],
        ["Pemantauan publikasi LPJ akhir ormawa", "76,7% abai /\n10,0% terlambat", "Penurunan atensi pascabencana (AN) dan pembukuan Excel lokal menuntut transformasi ke portal open ledger sesuai standar ISAK 35 (IAI, 2019)."]
    ]
    for r_idx, row_vals in enumerate(t1_data):
        row = t1.rows[r_idx]
        for c_idx, val in enumerate(row_vals):
            cell = row.cells[c_idx]
            cell.width = t1_widths[c_idx]
            cell.text = val
            set_cell_margins(cell, top=20, bottom=20, left=60, right=60)
            if r_idx == 0:
                set_cell_shading(cell, "F1F5F9")
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.first_line_indent = Inches(0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if (r_idx == 0 or c_idx == 1) else WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(8.2)
                if r_idx == 0:
                    run.font.bold = True
    set_table_borders(t1)

    add_heading_p(doc, "B. Analisis dengan Nilai Pancasila", size_pt=10.0, space_before=2.5, space_after=1.0)
    add_body_p(
        doc,
        "Pancasila berkedudukan sebagai sumber nilai dan kompas moral integritas kelembagaan mahasiswa (Kaelan & Zubaidi, 2016; Kemenristekdikti, 2016). Pengelolaan dana kemanusiaan menuntut keselarasan antara empati sosial dan prinsip akuntabilitas antikorupsi (Kemenristekdikti & KPK, 2018):",
        size_pt=9.2, space_after=1.0, line_spacing=1.02, first_indent=0.25
    )
    add_body_p(
        doc,
        "Menuntut tanggung jawab etis pengurus melalui empat prinsip: (1) Integritas Kas, yakni menyalurkan donasi seutuhnya bagi penyintas bencana tanpa konflik kepentingan (Kemenristekdikti & KPK, 2018); (2) Penghormatan Hak Donatur, yakni menyajikan bukti kuitansi dan mutasi kas secara jujur (harapan informan AN dan AR); (3) Pemisahan Rekening Resmi, yakni menggunakan rekening berbadan hukum yayasan guna menolak pencampuran saldo pribadi (Mardiasmo, 2018); serta (4) Efektivitas Kemanusiaan, yakni menyalurkan bantuan berbasis kebutuhan kritis korban di lapangan.",
        size_pt=9.2, space_after=1.0, line_spacing=1.02, first_indent=0.15, bold_prefix="1. Sila Kedua (Kemanusiaan yang Adil dan Beradab): "
    )
    add_body_p(
        doc,
        "Menuntut keadilan distributif dan transparansi kelembagaan dalam tiga aspek: (1) Keadilan bagi Penyintas, yakni distribusi logistik yang tepat sasaran seperti penyediaan akses komunikasi Starlink di wilayah terisolasi; (2) Keadilan Informasi Publik, yakni menjamin hak konstituen mengakses rincian realisasi dana sesuai standar ISAK 35 (IAI, 2019); serta (3) Akuntabilitas Kelembagaan Kampus, yakni tertib administrasi LPJ guna menjaga marwah gerakan mahasiswa (Telkom University, 2020).",
        size_pt=9.2, space_after=0, line_spacing=1.02, first_indent=0.15, bold_prefix="2. Sila Kelima (Keadilan Sosial bagi Seluruh Rakyat Indonesia): "
    )

    doc.add_page_break()

    # =========================================================================
    # PAGE 4: V. Dasar Hukum, VI. Penilaian Kami, VII. Rekomendasi & Rencana Kerja, VIII. Kesimpulan
    # =========================================================================
    add_heading_p(doc, "V. Dasar Hukum", size_pt=11.0, space_before=0, space_after=1.2)
    add_body_p(
        doc,
        "Tata kelola penggalangan donasi dan akuntabilitas dana publik diatur secara tegas dalam hierarki yuridis nasional dan institusional: (1) UU No. 9 Tahun 1961 tentang Pengumpulan Uang atau Barang (Republik Indonesia, 1961) jo. Permensos No. 8 Tahun 2021 (Kementerian Sosial RI, 2021) yang mewajibkan legalitas izin penghimpunan dana, pemisahan rekening kelembagaan, serta penyerahan laporan pertanggungjawaban berkala; (2) Pasal 486–488 KUHP Baru dalam UU No. 1 Tahun 2023 (Republik Indonesia, 2023) mengenai tindak pidana penggelapan dalam jabatan (pemberatan pidana atas penguasaan dana amanah organisasi kemasyarakatan/kemahasiswaan), yang menjadi instrumen hukum tepat mengingat delik UU Tipikor hanya menyasar penyelenggara negara/ASN; serta (3) Peraturan Rektor Telkom University No. PU.010/AKD27/WR1-BAA/2020 tentang kewajiban pembukuan tertib dan audit LPJ ormawa (Telkom University, 2020), yang berakar pada amanat pembentukan karakter berintegritas dalam UU Sisdiknas No. 20 Tahun 2003 (Republik Indonesia, 2003) dan penjaminan mutu tata kelola perguruan tinggi dalam Permendiktisaintek No. 39 Tahun 2025 (Kemendiktisaintek, 2025).",
        size_pt=10.0, space_after=2.2, line_spacing=1.04, first_indent=0.30
    )

    add_heading_p(doc, "VI. Penilaian Kami", size_pt=11.0, space_before=1.5, space_after=1.2)
    add_body_p(
        doc,
        "Berdasarkan sintesis survei kuesioner (N = 30) dan wawancara triangulasi, kami menilai bahwa kerentanan akuntabilitas donasi ormawa bukan bersumber dari kesengajaan koruptif pengurus, melainkan keterbatasan struktural pada dua aspek: (1) fragmentasi komando operasional di mana pengurus lapangan memprioritaskan penyelamatan darurat bencana (sistem komando SAR SMC, OSC, dan SRU) sehingga pencatatan administrasi mengalami penundaan, serta (2) ketergantungan pada pembukuan manual (spreadsheet lokal dan pengecekan mutasi rekening koran) yang memperlambat rekonsiliasi kas. Dalam perspektif pencegahan korupsi (Kemenristekdikti & KPK, 2018), kelemahan pencatatan manual dan ketiadaan kanal pemantauan terbuka menciptakan celah kesempatan (opportunity) dan asimetri informasi yang menggerus kepercayaan donatur. Langkah Ormawa X mengamankan legalitas kas melalui rekening resmi yayasan dan merintis portal informasi daring membuktikan bahwa integritas kemanusiaan mahasiswa mutlak memerlukan dukungan rekayasa sistem informasi yang terotomatisasi.",
        size_pt=10.0, space_after=2.2, line_spacing=1.04, first_indent=0.30
    )

    add_heading_p(doc, "VII. Rekomendasi dan Rencana Kerja Implementasi", size_pt=11.0, space_before=1.5, space_after=1.2)
    add_body_p(
        doc,
        "Guna menutup celah kerentanan kas dan menjawab tuntutan transparansi donatur, kami merumuskan empat rekomendasi strategis yang dioperasionalkan ke dalam matriks rencana kerja berkelanjutan: (1) mengembangkan sistem pencatatan kas digital terbuka (open ledger publik via portal web mandiri atau Google Sheets terintegrasi yang didukung 70,0% responden) sesuai standar ISAK 35 (IAI, 2019); (2) menetapkan regulasi kampus yang mewajibkan rekening resmi lembaga/yayasan dan menerbitkan SOP perizinan kilat (fast-track disaster permission) maksimal 1×24 jam (didukung 16,7% responden; Republik Indonesia, 1961; Telkom University, 2020); (3) menerapkan standar pengadaan logistik berfaktur resmi (sebagaimana praktik pengadaan Starlink) disertai unggahan foto nota berpenanda waktu (timestamp) untuk belanja pasar darurat; serta (4) mewajibkan pembaruan mutasi saldo setiap 1–2 hari di media sosial (pilihan utama 40,0% responden) dan rilis LPJ ringkas maksimal 7 hari pascapenutupan donasi (13,3% responden).",
        size_pt=10.0, space_after=1.8, line_spacing=1.04, first_indent=0.30
    )

    p_t2_cap = doc.add_paragraph()
    p_t2_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t2_cap.paragraph_format.space_before = Pt(0.5)
    p_t2_cap.paragraph_format.space_after = Pt(1.0)
    p_t2_cap.paragraph_format.keep_with_next = True
    r_t2 = p_t2_cap.add_run("Tabel 2. Matriks Rencana Kerja dan Keberlanjutan Program Transparansi Donasi Ormawa")
    r_t2.font.name = "Times New Roman"
    r_t2.font.size = Pt(9.0)
    r_t2.font.bold = True

    t2 = doc.add_table(rows=5, cols=4)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    t2.autofit = False
    t2_widths = [Inches(1.15), Inches(2.55), Inches(1.25), Inches(1.50)]
    t2_data = [
        ["Tahap Program", "Aksi Nyata & Inovasi Tata Kelola", "Penanggung Jawab", "Target & Keberlanjutan"],
        ["1. Pra-Aksi\n(Regulasi & Izin)", "Penerbitan SOP Fast-Track Permission (1×24 jam), penguncian rekening resmi yayasan/ormawa, & penandatanganan Pakta Integritas.", "Direktorat Kemahasiswaan & Ketua Ormawa", "100% aksi donasi bebas rekening pribadi panitia."],
        ["2. Tanggap Darurat\n(Open Ledger)", "Penerapan kode transfer unik, input nota belanja ber-timestamp oleh SRU logistik, & publikasi mutasi kas tiap 1–2 hari di medsos.", "Bendahara, Sekretaris, & Tim SRU Logistik", "Mutasi saldo & bukti kuitansi terverifikasi real-time."],
        ["3. Pasca-Aksi\n(Audit & LPJ)", "Rekonsiliasi kas otomatis pada portal web/spreadsheet publik & unggah LPJ ringkas sesuai standar ISAK 35 maksimal H+7.", "Bendahara & Tim Audit Internal Ormawa", "Keraguan donatur turun dari 43,3% menjadi <10%."],
        ["4. Keberlanjutan\n(Institusionalisasi)", "Integrasi modul Open Ledger Donasi ke portal resmi ormawa kampus & evaluasi kepatuhan LPJ setiap akhir semester.", "Tim Pengembang S1 Teknik Komputer & Kemahasiswaan", "Standar baku tata kelola dana sosial menuju SDGs 16."]
    ]
    for r_idx, row_vals in enumerate(t2_data):
        row = t2.rows[r_idx]
        for c_idx, val in enumerate(row_vals):
            cell = row.cells[c_idx]
            cell.width = t2_widths[c_idx]
            cell.text = val
            set_cell_margins(cell, top=20, bottom=20, left=50, right=50)
            if r_idx == 0:
                set_cell_shading(cell, "F1F5F9")
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.first_line_indent = Inches(0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if r_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(8.2)
                if r_idx == 0 or c_idx == 0:
                    run.font.bold = True
    set_table_borders(t2)

    add_heading_p(doc, "VIII. Kesimpulan", size_pt=11.0, space_before=2.5, space_after=1.2)
    add_body_p(
        doc,
        "Pengelolaan donasi kemanusiaan oleh organisasi kemahasiswaan merupakan wujud pengamalan nilai kemanusiaan yang adil dan beradab serta keadilan sosial dalam Pancasila (Kaelan & Zubaidi, 2016; Kemenristekdikti, 2016). Riset ini menyimpulkan bahwa niat filantropi mahasiswa wajib ditopang oleh kepatuhan yuridis penggalangan dana publik (Kementerian Sosial RI, 2021; Republik Indonesia, 1961) serta modernisasi sistem pencatatan keuangan yang terbuka (IAI, 2019; Mardiasmo, 2018). Melalui sinergi budaya integritas sivik (civic integrity), kepatuhan regulasi rekening kelembagaan, dan inovasi open ledger digital, ormawa kampus mampu memitigasi risiko penyelewengan dana sosial, memulihkan kepercayaan konstituen publik, serta berkontribusi nyata pada pencapaian institusi pendidikan tinggi yang transparan dan akuntabel sesuai target SDGs 16 (UNGA, 2015).",
        size_pt=10.0, space_after=0, line_spacing=1.04, first_indent=0.30
    )

    doc.add_page_break()

    # =========================================================================
    # PAGE 5: DAFTAR PUSTAKA (APA STYLE) & LAMPIRAN 1. DOKUMENTASI WAWANCARA
    # =========================================================================
    add_heading_p(doc, "Daftar Pustaka", size_pt=11.0, space_before=0, space_after=2.5)

    apa_references = [
        "Ikatan Akuntan Indonesia. (2019). Interpretasi Standar Akuntansi Keuangan 35: Penyajian Laporan Keuangan Entitas Berorientasi Nonlaba. Jakarta: Dewan Standar Akuntansi Keuangan IAI. https://www.iaiglobal.or.id",
        "Indonesia Corruption Watch. (2024). Laporan Hasil Pemantauan Tren Penindakan Korupsi Tahun 2023. Jakarta: Indonesia Corruption Watch. https://antikorupsi.org",
        "Kaelan, & Zubaidi, A. (2016). Pendidikan Kewarganegaraan untuk Perguruan Tinggi (Edisi Revisi). Yogyakarta: Penerbit Paradigma.",
        "Kelompok 1. (2026). Kuesioner Persepsi Akuntabilitas Donasi Ormawa Telkom University (N = 30) [Dataset]. Google Forms. https://docs.google.com/forms/d/19nQsQ-hoJmoLZ3SOveUISZh9KISPAstKVDzfqE3xvA0/viewform",
        "Kementerian Pendidikan Tinggi, Sains, dan Teknologi. (2025). Peraturan Menteri Pendidikan Tinggi, Sains, dan Teknologi Nomor 39 Tahun 2025 tentang Penjaminan Mutu Pendidikan Tinggi. Jakarta: Kemendiktisaintek RI. https://peraturan.bpk.go.id",
        "Kementerian Riset, Teknologi, dan Pendidikan Tinggi. (2016). Pendidikan Kewarganegaraan untuk Perguruan Tinggi. Jakarta: Ditjen Belmawa Kemenristekdikti RI. https://lldikti6.kemdikbud.go.id",
        "Kementerian Riset, Teknologi, dan Pendidikan Tinggi, & Komisi Pemberantasan Korupsi. (2018). Pendidikan Antikorupsi untuk Perguruan Tinggi (Edisi Revisi). Jakarta: Ditjen Belmawa Kemenristekdikti RI. https://aclc.kpk.go.id",
        "Kementerian Sosial Republik Indonesia. (2021). Peraturan Menteri Sosial Nomor 8 Tahun 2021 tentang Penyelenggaraan Pengumpulan Uang atau Barang. Jakarta: Kemensos RI. https://peraturan.bpk.go.id",
        "Mardiasmo. (2018). Akuntansi Sektor Publik (Edisi Terbaru). Yogyakarta: Penerbit Andi.",
        "Republik Indonesia. (1961). Undang-Undang Republik Indonesia Nomor 9 Tahun 1961 tentang Pengumpulan Uang atau Barang. Lembaran Negara RI Tahun 1961 Nomor 214. https://peraturan.bpk.go.id",
        "Republik Indonesia. (2003). Undang-Undang Republik Indonesia Nomor 20 Tahun 2003 tentang Sistem Pendidikan Nasional. Lembaran Negara RI Tahun 2003 Nomor 78. https://peraturan.bpk.go.id",
        "Republik Indonesia. (2023). Undang-Undang Republik Indonesia Nomor 1 Tahun 2023 tentang Kitab Undang-Undang Hukum Pidana. Lembaran Negara RI Tahun 2023 Nomor 1. https://peraturan.bpk.go.id",
        "Telkom University. (2020). Peraturan Rektor Nomor PU.010/AKD27/WR1-BAA/2020 tentang Pedoman Umum Organisasi Mahasiswa Telkom University. Bandung: Telkom University.",
        "United Nations General Assembly. (2015). Transforming our world: The 2030 Agenda for Sustainable Development (Resolution A/RES/70/1). New York: United Nations. https://sdgs.un.org"
    ]

    for ref in apa_references:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(1.8)
        p.paragraph_format.line_spacing = 1.02
        p.paragraph_format.left_indent = Inches(0.30)
        p.paragraph_format.first_line_indent = Inches(-0.30)
        r = p.add_run(ref)
        r.font.name = "Times New Roman"
        r.font.size = Pt(8.5)

    add_heading_p(doc, "Lampiran 1. Dokumentasi Wawancara Lapangan (Tersamar/Anonim)", size_pt=10.0, space_before=4.0, space_after=2.0)

    dok_table = doc.add_table(rows=1, cols=3)
    dok_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    dok_table.autofit = False

    img_a = "work/extracted_imgs/image2.jpg" if os.path.exists("work/extracted_imgs/image2.jpg") else "Dokumentasi/Wawancara dengan bendahara & Sekre.jpg"
    img_b = "work/extracted_imgs/image3.jpeg" if os.path.exists("work/extracted_imgs/image3.jpeg") else "Dokumentasi/Wawancara dengan mahasiswa - Pernah Donasi.jpeg"
    img_c = "work/extracted_imgs/image4.png" if os.path.exists("work/extracted_imgs/image4.png") else "Dokumentasi/Wawancara dengan mahasiswa - Blum Pernah Donasi.png"

    dok_items = [
        (img_a, "(a) Pengurus Ormawa (Bendahara & Sekre)"),
        (img_b, "(b) Mahasiswa Donatur (Inisial AN)"),
        (img_c, "(c) Mahasiswa Non-Donatur (Inisial AR)")
    ]

    for c_idx, (img_path, caption) in enumerate(dok_items):
        cell = dok_table.rows[0].cells[c_idx]
        cell.width = Inches(2.14)
        set_cell_margins(cell, top=15, bottom=15, left=30, right=30)
        p_img = cell.paragraphs[0]
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(0)
        p_img.paragraph_format.space_after = Pt(1.5)
        if os.path.exists(img_path):
            p_img.add_run().add_picture(img_path, width=Inches(1.98))

        p_cap = cell.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(0)
        p_cap.paragraph_format.space_after = Pt(0)
        r = p_cap.add_run(caption)
        r.font.name = "Times New Roman"
        r.font.size = Pt(8.5)
        r.font.bold = True

    out_docx = r"dokumen fix\Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.docx"
    doc.save(out_docx)
    print("Successfully built perfected N=30 Laporan DOCX:", out_docx)

if __name__ == "__main__":
    build_perfected_doc()
