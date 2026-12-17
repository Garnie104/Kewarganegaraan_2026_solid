import docx
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def full_document_synchronization():
    doc_path = 'dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx'
    doc = docx.Document(doc_path)

    # ==========================================
    # 1. PAGE 2: Latar Belakang & Cara Pengambilan Data
    # ==========================================
    # P10: Latar Belakang Paragraf 1
    p10 = doc.paragraphs[10]
    p10.clear()
    p10.paragraph_format.first_line_indent = Inches(0.4)
    p10.paragraph_format.space_after = Pt(2)
    p10.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r10 = p10.add_run(
        "Aksi tanggap darurat bencana dan penggalangan donasi sosial merupakan wujud nyata kepedulian sivik mahasiswa yang kerap digerakkan oleh organisasi mahasiswa (ormawa), seperti himpunan mahasiswa, unit kegiatan pecinta alam, maupun komunitas relawan kampus. Ketika bencana melanda, ormawa bergerak cepat menghimpun dana masyarakat melalui transfer perbankan, dompet digital, dan posko terbuka. Namun, teori akuntabilitas sektor publik menegaskan bahwa setiap penghimpunan dana publik wajib disertai transparansi tata kelola dan pelaporan mutasi yang jelas agar terhindar dari krisis kepercayaan donatur (Mardiasmo, 2018; IAI, 2019)."
    )
    r10.font.name = "Times New Roman"
    r10.font.size = Pt(12)

    # P11: Latar Belakang Paragraf 2
    p11 = doc.paragraphs[11]
    p11.clear()
    p11.paragraph_format.first_line_indent = Inches(0.4)
    p11.paragraph_format.space_after = Pt(2)
    p11.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r11 = p11.add_run(
        "Kami memilih topik ini karena salah satu anggota kelompok kami merupakan pengurus bidang kesekretariatan dan administrasi pelaporan di salah satu ormawa kegiatan alam terbuka dan relawan kampus Telkom University, sehingga kami memiliki akses observasi langsung terhadap alur dana kemanusiaan. Ditemukan bahwa penghimpunan donasi bencana sering kali masih memakai rekening pribadi bendahara demi kepraktisan belanja darurat, tanpa pemisahan sistemik yang ketat dengan rekening organisasi. Ketiadaan sistem pencatatan real-time membuka celah moral hazard dan kerawanan sengketa akuntabilitas. Menurut laporan tren pemantauan ICW (2024) serta fakta penindakan hukum pada kasus penyalahgunaan dana bencana, penyimpangan dana sosial merupakan pelanggaran integritas berat yang mencederai rasa keadilan masyarakat."
    )
    r11.font.name = "Times New Roman"
    r11.font.size = Pt(12)

    # P12: Latar Belakang Paragraf 3
    p12 = doc.paragraphs[12]
    p12.clear()
    p12.paragraph_format.first_line_indent = Inches(0.4)
    p12.paragraph_format.space_after = Pt(2)
    p12.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r12 = p12.add_run(
        "Tujuan tulisan ini ada tiga: (1) mengungkap titik rawan tata kelola donasi kemanusiaan pada ormawa kampus, (2) menganalisis akuntabilitas dana publik berdasar etika Sila Kedua dan Sila Kelima Pancasila, dan (3) merumuskan dashboard transparansi donasi digital khas mahasiswa Teknik Komputer. Urgensi tulisan ini adalah memastikan niat mulia kemanusiaan dibentengi sistem akuntabilitas yang kokoh, sejalan dengan tema Civic Integrity dan target SDGs 16 (United Nations General Assembly [UNGA], 2015)."
    )
    r12.font.name = "Times New Roman"
    r12.font.size = Pt(12)

    # P15: 1. Dokumentasi
    p15 = doc.paragraphs[15]
    p15.clear()
    p15.paragraph_format.first_line_indent = Inches(0.4)
    p15.paragraph_format.space_before = Pt(1)
    p15.paragraph_format.space_after = Pt(1)
    p15.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r15_1 = p15.add_run("1. Dokumentasi: ")
    r15_1.font.name = "Times New Roman"
    r15_1.font.size = Pt(11)
    r15_1.font.bold = True
    r15_2 = p15.add_run(
        "Mengumpulkan poster publikasi open donation di media sosial, rekapitulasi mutasi kas masuk-keluar, format LPJ penyaluran logistik bencana, serta Peraturan Rektor Telkom University Nomor PU.010 tentang Pedoman Umum Ormawa (Telkom University, 2020)."
    )
    r15_2.font.name = "Times New Roman"
    r15_2.font.size = Pt(11)

    # P16: 2. Kajian Pustaka
    p16 = doc.paragraphs[16]
    p16.clear()
    p16.paragraph_format.first_line_indent = Inches(0.4)
    p16.paragraph_format.space_before = Pt(1)
    p16.paragraph_format.space_after = Pt(1)
    p16.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r16_1 = p16.add_run("2. Kajian Pustaka: ")
    r16_1.font.name = "Times New Roman"
    r16_1.font.size = Pt(11)
    r16_1.font.bold = True
    r16_2 = p16.add_run(
        "UU No. 9/1961 (Republik Indonesia, 1961), Permensos No. 8/2021 (Kemensos RI, 2021), KUHP Pasal 486–488 (Republik Indonesia, 2023), ISAK 35 (IAI, 2019), modul PKn (Kemenristekdikti, 2016; Kaelan & Zubaidi, 2016), dan buku antikorupsi (Kemenristekdikti & KPK, 2018)."
    )
    r16_2.font.name = "Times New Roman"
    r16_2.font.size = Pt(11)

    # ==========================================
    # 2. PAGE 3: Poin 5 & Nilai Pancasila
    # ==========================================
    # P31: Poin 5 Temuan Pembanding
    p31 = doc.paragraphs[31]
    p31.clear()
    p31.paragraph_format.left_indent = Inches(0.2)
    p31.paragraph_format.first_line_indent = Inches(-0.2)
    p31.paragraph_format.space_after = Pt(1.5)
    r31_1 = p31.add_run("5. Kajian pembanding: ")
    r31_1.font.name = "Times New Roman"
    r31_1.font.size = Pt(11)
    r31_1.font.bold = True
    r31_2 = p31.add_run(
        "telaah laporan pemantauan ICW (2024) dan kajian integritas (Kemenristekdikti & KPK, 2018) membuktikan ketiadaan sistem pembukuan terintegrasi membuka celah moral hazard, pengaburan sisa kas (silpa), dan erosi kepercayaan publik."
    )
    r31_2.font.name = "Times New Roman"
    r31_2.font.size = Pt(11)

    # P34: Pancasila Intro
    p34 = doc.paragraphs[34]
    p34.clear()
    p34.paragraph_format.first_line_indent = Inches(0.4)
    p34.paragraph_format.space_after = Pt(1.5)
    p34.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r34 = p34.add_run(
        "Pancasila adalah dasar negara, pandangan hidup (Weltanschauung), dan ideologi bangsa Indonesia (Kemenristekdikti, 2016; Kaelan & Zubaidi, 2016). Setiap rupiah sumbangan publik memuat amanah kemanusiaan yang wajib dipertanggungjawabkan di hadapan Tuhan dan sesama."
    )
    r34.font.name = "Times New Roman"
    r34.font.size = Pt(11)

    # P35: Sila Kedua Intro
    p35 = doc.paragraphs[35]
    p35.clear()
    p35.paragraph_format.first_line_indent = Inches(0.4)
    p35.paragraph_format.space_after = Pt(1)
    p35.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r35_1 = p35.add_run("Sila kedua. ")
    r35_1.font.name = "Times New Roman"
    r35_1.font.size = Pt(11)
    r35_1.font.bold = True
    r35_2 = p35.add_run(
        "Sila “Kemanusiaan yang Adil dan Beradab” menuntut kita menjunjung budi pekerti, kejujuran budi, dan adab terhadap amanah kemanusiaan (Kemenristekdikti & KPK, 2018). Akuntabilitas donasi mengamalkan sila ini dalam empat hal:"
    )
    r35_2.font.name = "Times New Roman"
    r35_2.font.size = Pt(11)

    # ==========================================
    # 3. PAGE 4: Dasar Hukum, Rekomendasi, Kesimpulan
    # ==========================================
    # P46: Dasar Hukum Body
    p46 = doc.paragraphs[46]
    p46.clear()
    p46.paragraph_format.space_before = Pt(0)
    p46.paragraph_format.space_after = Pt(2.5)
    p46.paragraph_format.first_line_indent = Inches(0.4)
    p46.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r46 = p46.add_run(
        "Undang-Undang No. 9 Tahun 1961 tentang Pengumpulan Uang atau Barang (Republik Indonesia, 1961) jo. Permensos No. 8 Tahun 2021 (Kemensos RI, 2021) mewajibkan perizinan, transparansi, dan pertanggungjawaban donasi publik. Dalam pengelolaan keuangan entitas ormawa, delik penggelapan dana publik dalam jabatan diancam pidana Pasal 486–488 KUHP (Republik Indonesia, 2023). Peraturan Rektor Telkom University PU.010 tentang Pedoman Umum Ormawa mewajibkan asas akuntabilitas dan audit LPJ kegiatan (Telkom University, 2020). UUD 1945 Pasal 31 ayat (3) dan UU Sisdiknas No. 20 Tahun 2003 (Republik Indonesia, 2003) mewajibkan pendidikan berakhlak mulia, diperkuat Permendiktisaintek No. 39 Tahun 2025 (Kemendiktisaintek, 2025) tentang penjaminan mutu tata kelola kampus berintegritas."
    )
    r46.font.name = "Times New Roman"
    r46.font.size = Pt(11)

    # P49: Rekomendasi Body
    p49 = doc.paragraphs[49]
    p49.clear()
    p49.paragraph_format.space_before = Pt(0)
    p49.paragraph_format.space_after = Pt(2.5)
    p49.paragraph_format.first_line_indent = Inches(0.4)
    p49.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r49 = p49.add_run(
        "(1) Pembuatan Dashboard Transparansi Donasi Digital berbasis web (open ledger) oleh mahasiswa Teknik Komputer yang menampilkan arus kas masuk-keluar dan nota logistik secara real-time. (2) Penerapan SOP Wajib Rekening Khusus Donasi dan integrasi QRIS resmi organisasi berdasar standar ISAK 35 (IAI, 2019) guna memutus percampuran saldo pribadi. (3) Penggunaan aplikasi inventaris logistik offline-first berbasis ponsel pintar agar pembelian barang darurat tanpa kuitansi pasar tetap tervalidasi foto dan titik GPS. (4) Pembentukan Tim Audit Independen lintas-divisi ormawa sebelum LPJ resmi dipublikasikan ke media sosial dan Direktorat Kemahasiswaan. (5) Penandatanganan Pakta Integritas Relawan pada setiap gugus tugas bencana."
    )
    r49.font.name = "Times New Roman"
    r49.font.size = Pt(11)

    # P51: Kesimpulan Body
    p51 = doc.paragraphs[51]
    p51.clear()
    p51.paragraph_format.space_before = Pt(0)
    p51.paragraph_format.space_after = Pt(2)
    p51.paragraph_format.first_line_indent = Inches(0.4)
    p51.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r51 = p51.add_run(
        "Pengelolaan donasi kemanusiaan oleh organisasi mahasiswa di lingkungan kampus merupakan cerminan pengamalan Sila Kedua dan Sila Kelima Pancasila yang wajib dibentengi dari potensi celah korupsi dana publik. Niat kemanusiaan yang luhur tidak akan sempurna tanpa sistem akuntabilitas yang transparan dan dapat diaudit. Melalui kolaborasi antara komitmen etika moral sivik mahasiswa dan implementasi sistem pencatatan digital berbasis teknologi komputer, ormawa kampus dapat menjadi pelopor tata kelola yang bersih, menjaga kepercayaan publik, serta mewujudkan kelembagaan akuntabel yang sejalan dengan SDGs 16 (UNGA, 2015)."
    )
    r51.font.name = "Times New Roman"
    r51.font.size = Pt(11)

    # ==========================================
    # 4. PAGE 5: DAFTAR PUSTAKA (13 REFS IN HARMONY)
    # ==========================================
    # Find start of references
    p_dp_idx = None
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip() == "Daftar Pustaka":
            p_dp_idx = i
            break

    new_references = [
        "Ikatan Akuntan Indonesia. (2019). Interpretasi Standar Akuntansi Keuangan 35: Penyajian Laporan Keuangan Entitas Berorientasi Nonlaba. Jakarta: Dewan Standar Akuntansi Keuangan IAI. https://www.iaiglobal.or.id",
        "Indonesia Corruption Watch. (2024). Laporan Hasil Pemantauan Tren Penindakan Korupsi Tahun 2023. Jakarta: Indonesia Corruption Watch. https://antikorupsi.org",
        "Kaelan, & Zubaidi, A. (2016). Pendidikan Kewarganegaraan untuk Perguruan Tinggi (Edisi Revisi). Yogyakarta: Penerbit Paradigma.",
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

    ref_start = p_dp_idx + 1
    for r_i, ref_text in enumerate(new_references):
        p_ref = doc.paragraphs[ref_start + r_i]
        p_ref.clear()
        p_ref.paragraph_format.left_indent = Inches(0.4)
        p_ref.paragraph_format.first_line_indent = Inches(-0.4)
        p_ref.paragraph_format.space_after = Pt(2.5)
        p_ref.paragraph_format.line_spacing = 1.0
        r = p_ref.add_run(ref_text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)

    doc.save(doc_path)
    print("Full document synchronization completed successfully!")

if __name__ == "__main__":
    full_document_synchronization()

