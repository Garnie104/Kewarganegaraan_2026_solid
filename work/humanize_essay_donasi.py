import docx
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def simplify_and_humanize():
    doc_path = 'dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx'
    doc = docx.Document(doc_path)

    # =========================================================================
    # PAGE 2: Ringkasan, Latar Belakang, Cara Pengambilan Data
    # =========================================================================
    # P08: Ringkasan
    p8 = doc.paragraphs[8]
    p8.clear()
    p8.paragraph_format.first_line_indent = Inches(0.4)
    p8.paragraph_format.space_before = Pt(0)
    p8.paragraph_format.space_after = Pt(2)
    p8.paragraph_format.line_spacing = 1.0
    p8.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r8 = p8.add_run(
        "Pengelolaan donasi bencana oleh organisasi mahasiswa (ormawa) rawan terjadi penyimpangan jika pencatatan kas masih manual dan memakai rekening pribadi. Tulisan ini merancang kerangka kerja riset dan konsep sistem pembukuan digital berdasarkan nilai Sila Kedua dan Sila Kelima Pancasila agar pengelolaan uang sumbangan lebih transparan, rapi, dan dapat dipercaya publik."
    )
    r8.font.name = "Times New Roman"
    r8.font.size = Pt(11)

    # P10: Latar Belakang Paragraf 1
    p10 = doc.paragraphs[10]
    p10.clear()
    p10.paragraph_format.first_line_indent = Inches(0.4)
    p10.paragraph_format.space_before = Pt(0)
    p10.paragraph_format.space_after = Pt(2)
    p10.paragraph_format.line_spacing = 1.0
    p10.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r10 = p10.add_run(
        "Setiap kali terjadi bencana alam, organisasi mahasiswa (ormawa) di kampus—mulai dari himpunan, unit kegiatan pecinta alam, hingga komunitas relawan—bergerak cepat menggalang bantuan sosial. Mahasiswa menghimpun dana dari masyarakat melalui transfer bank, dompet digital, QRIS, dan posko langsung. Sayangnya, pengelolaan dana sumbangan ini kerap terkendala oleh sistem pencatatan yang masih manual dan laporan mutasi kas yang lambat dibagikan ke donatur. Menurut Mardiasmo (2018), prinsip pertanggungjawaban dana publik mewajibkan adanya keterbukaan informasi keuangan agar masyarakat mengetahui aliran dana secara jelas dan terhindar dari prasangka maupun kecurangan."
    )
    r10.font.name = "Times New Roman"
    r10.font.size = Pt(11)

    # P11: Latar Belakang Paragraf 2
    p11 = doc.paragraphs[11]
    p11.clear()
    p11.paragraph_format.first_line_indent = Inches(0.4)
    p11.paragraph_format.space_before = Pt(0)
    p11.paragraph_format.space_after = Pt(2)
    p11.paragraph_format.line_spacing = 1.0
    p11.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r11 = p11.add_run(
        "Topik ini kami pilih karena salah satu rekan kelompok kami bertugas di bidang administrasi ormawa kegiatan alam terbuka Telkom University, sehingga kami melihat langsung kendala alur dana di lapangan. Saat bencana terjadi, uang donasi sering kali ditampung di rekening pribadi bendahara atau panitia agar mudah ditarik tunai untuk belanja darurat. Namun, penggunaan rekening pribadi ini berisiko mencampurkan kas organisasi dengan uang pribadi, pencatatan mutasi sering terlambat, dan verifikasi transfer hanya mengandalkan tangkapan layar (screenshot) WhatsApp. Laporan tren penindakan korupsi oleh Indonesia Corruption Watch (ICW, 2024) serta berbagai kasus penyelewengan dana bencana di Indonesia menunjukkan bahwa bantuan sosial sangat rawan disalahgunakan jika pembukuannya tidak transparan."
    )
    r11.font.name = "Times New Roman"
    r11.font.size = Pt(11)

    # P12: Latar Belakang Paragraf 3
    p12 = doc.paragraphs[12]
    p12.clear()
    p12.paragraph_format.first_line_indent = Inches(0.4)
    p12.paragraph_format.space_before = Pt(0)
    p12.paragraph_format.space_after = Pt(2)
    p12.paragraph_format.line_spacing = 1.0
    p12.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r12 = p12.add_run(
        "Tujuan penulisan ini ada tiga: (1) memetakan titik rawan pengelolaan donasi pada ormawa kampus, (2) menganalisis tata kelola dana sosial berdasarkan etika Sila Kedua dan Sila Kelima Pancasila, dan (3) merancang konsep sistem pencatatan donasi digital berbasis web. Melalui riset awal ini, kami ingin memastikan niat baik menolong sesama didukung oleh sistem pertanggungjawaban yang jelas, sejalan dengan budaya antikorupsi dan target institusi yang transparan pada SDGs 16 (United Nations General Assembly [UNGA], 2015)."
    )
    r12.font.name = "Times New Roman"
    r12.font.size = Pt(11)

    # P15: Cara Pengambilan Data 1 - Dokumentasi
    p15 = doc.paragraphs[15]
    p15.clear()
    p15.paragraph_format.first_line_indent = Inches(0.4)
    p15.paragraph_format.space_before = Pt(1)
    p15.paragraph_format.space_after = Pt(1)
    p15.paragraph_format.line_spacing = 1.0
    p15.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r15_1 = p15.add_run("1. Dokumentasi: ")
    r15_1.font.name = "Times New Roman"
    r15_1.font.size = Pt(11)
    r15_1.font.bold = True
    r15_2 = p15.add_run(
        "Mengumpulkan poster penggalangan donasi di media sosial, catatan mutasi kas masuk-keluar, format LPJ kegiatan ormawa, serta Peraturan Rektor No. PU.010/AKD27/WR1-BAA/2020 tentang Pedoman Umum Organisasi Mahasiswa Telkom University (Telkom University, 2020)."
    )
    r15_2.font.name = "Times New Roman"
    r15_2.font.size = Pt(11)

    # P16: Cara Pengambilan Data 2 - Kajian Pustaka
    p16 = doc.paragraphs[16]
    p16.clear()
    p16.paragraph_format.first_line_indent = Inches(0.4)
    p16.paragraph_format.space_before = Pt(1)
    p16.paragraph_format.space_after = Pt(1)
    p16.paragraph_format.line_spacing = 1.0
    p16.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r16_1 = p16.add_run("2. Kajian Pustaka: ")
    r16_1.font.name = "Times New Roman"
    r16_1.font.size = Pt(11)
    r16_1.font.bold = True
    r16_2 = p16.add_run(
        "Mempelajari aturan pengumpulan uang publik pada UU No. 9 Tahun 1961 (Republik Indonesia, 1961) jo. Permensos No. 8 Tahun 2021 dan Permensos No. 8 Tahun 2024 (Kemensos RI, 2021), delik penggelapan pada Pasal 486–488 KUHP (Republik Indonesia, 2023), standar keuangan nonlaba ISAK 35 (IAI, 2019), buku Pendidikan Antikorupsi (Kemenristekdikti & KPK, 2018), buku ajar PKn (Kemenristekdikti, 2016), dan etika Pancasila (Kaelan & Zubaidi, 2016)."
    )
    r16_2.font.name = "Times New Roman"
    r16_2.font.size = Pt(11)

    # P17: Cara Pengambilan Data 3 - Kuesioner Daring
    p17 = doc.paragraphs[17]
    p17.clear()
    p17.paragraph_format.first_line_indent = Inches(0.4)
    p17.paragraph_format.space_before = Pt(1)
    p17.paragraph_format.space_after = Pt(1)
    p17.paragraph_format.line_spacing = 1.0
    p17.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r17_1 = p17.add_run("3. Kuesioner Daring (Google Form): ")
    r17_1.font.name = "Times New Roman"
    r17_1.font.size = Pt(11)
    r17_1.font.bold = True
    r17_2 = p17.add_run(
        "Menyebarkan kuesioner kepada mahasiswa Telkom University untuk mengetahui harapan mereka terkait keterbukaan saldo donasi dan kekhawatiran terhadap tata kelola kas di kampus."
    )
    r17_2.font.name = "Times New Roman"
    r17_2.font.size = Pt(11)

    # P18: Cara Pengambilan Data 4 - Wawancara
    p18 = doc.paragraphs[18]
    p18.clear()
    p18.paragraph_format.first_line_indent = Inches(0.4)
    p18.paragraph_format.space_before = Pt(1)
    p18.paragraph_format.space_after = Pt(1)
    p18.paragraph_format.line_spacing = 1.0
    p18.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r18_1 = p18.add_run("4. Wawancara: ")
    r18_1.font.name = "Times New Roman"
    r18_1.font.size = Pt(11)
    r18_1.font.bold = True
    r18_2 = p18.add_run(
        "Menyiapkan wawancara dengan pengurus sekretariat/logistik ormawa dan donatur secara sukarela tanpa paksaan. Daftar pertanyaan utama yang dirancang:"
    )
    r18_2.font.name = "Times New Roman"
    r18_2.font.size = Pt(11)

    # P19 to P23: Questions
    questions = [
        "a. Bagaimana alur teknis penerimaan sumbangan dan pemisahan rekening donasi di ormawa?",
        "b. Apa kesulitan panitia dalam menyusun laporan keuangan secara cepat saat bertugas di posko?",
        "c. Mengapa keterbukaan mutasi dana secara rutin penting bagi kepercayaan donatur?",
        "d. Bagaimana pengawasan internal ormawa agar uang sumbangan tidak disalahgunakan?",
        "e. Sistem digital seperti apa yang paling dibutuhkan agar pembukuan donasi mudah diperiksa bersama?"
    ]
    for idx, q in enumerate(questions):
        pq = doc.paragraphs[19 + idx]
        pq.clear()
        pq.paragraph_format.left_indent = Inches(0.6)
        pq.paragraph_format.first_line_indent = Inches(-0.2)
        pq.paragraph_format.space_before = Pt(0)
        pq.paragraph_format.space_after = Pt(0.5)
        pq.paragraph_format.line_spacing = 1.0
        rq = pq.add_run(q)
        rq.font.name = "Times New Roman"
        rq.font.size = Pt(10)

    # =========================================================================
    # PAGE 3: Analisa A, Tabel 1, Analisa B
    # =========================================================================
    # P27-P31: Poin Rencana Analisis
    pts = [
        ("1. Rencana Analisis Saluran Donasi: ", "Mengidentifikasi saluran penerimaan donasi (transfer bank, QRIS, dompet digital) yang digunakan ormawa, serta mengecek pemisahan antara rekening resmi organisasi dengan rekening pribadi pengurus saat tanggap bencana."),
        ("2. Rencana Analisis Verifikasi Kas: ", "Menguraikan alur pencatatan dana masuk berbasis tangkapan layar WhatsApp, meneliti potensi selisih hitung, dan memetakan kendala rekapitulasi harian oleh panitia."),
        ("3. Rencana Analisis Belanja Lapangan: ", "Memetakan kendala belanja logistik darurat tanpa kuitansi resmi di pasar tradisional, serta menyusun format nota pengeluaran darurat yang tetap dapat dipertanggungjawabkan."),
        ("4. Rencana Analisis Persepsi Publik: ", "Menyajikan data kuesioner mengenai harapan donatur agar informasi saldo kas diumumkan berkala tanpa harus menunggu LPJ akhir kepengurusan ormawa selesai."),
        ("5. Kajian Regulasi dan Pembanding: ", "Menelaah standar pembukuan nonlaba ISAK 35 (IAI, 2019) dan laporan ICW (2024) yang membuktikan bahwa ketiadaan sistem catatan terbuka memudahkan terjadinya kerancuan kas dan penyalahgunaan dana.")
    ]

    for idx, (bold_prefix, text) in enumerate(pts):
        p = doc.paragraphs[27 + idx]
        p.clear()
        p.paragraph_format.left_indent = Inches(0.2)
        p.paragraph_format.first_line_indent = Inches(-0.2)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0.5)
        p.paragraph_format.line_spacing = 1.0
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        
        r1 = p.add_run(bold_prefix)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(11)
        r1.font.bold = True
        
        r2 = p.add_run(text)
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(11)

    # P34: Pengantar Pancasila
    p34 = doc.paragraphs[34]
    p34.clear()
    p34.paragraph_format.first_line_indent = Inches(0.4)
    p34.paragraph_format.space_before = Pt(0)
    p34.paragraph_format.space_after = Pt(1)
    p34.paragraph_format.line_spacing = 1.0
    p34.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r34 = p34.add_run(
        "Pancasila adalah dasar negara dan pedoman moral bangsa Indonesia yang menjadi kompas perilaku dalam kehidupan bermasyarakat dan berorganisasi (Kaelan & Zubaidi, 2016; Kemenristekdikti, 2016). Setiap rupiah sumbangan masyarakat memuat amanah kemanusiaan yang wajib dipertanggungjawabkan secara jujur di hadapan Tuhan dan sesama."
    )
    r34.font.name = "Times New Roman"
    r34.font.size = Pt(11)

    # P35: Sila Kedua
    p35 = doc.paragraphs[35]
    p35.clear()
    p35.paragraph_format.first_line_indent = Inches(0.4)
    p35.paragraph_format.space_before = Pt(0)
    p35.paragraph_format.space_after = Pt(0.8)
    p35.paragraph_format.line_spacing = 1.0
    p35.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r35_1 = p35.add_run("Sila kedua. ")
    r35_1.font.name = "Times New Roman"
    r35_1.font.size = Pt(11)
    r35_1.font.bold = True
    r35_2 = p35.add_run(
        "Sila “Kemanusiaan yang Adil dan Beradab” menuntut kita menghargai harkat manusia (Kemenristekdikti, 2016) serta menjaga kejujuran budi dan tanggung jawab atas amanah orang lain (Kemenristekdikti & KPK, 2018). Dalam pengelolaan donasi, sila ini diterapkan lewat empat sikap:"
    )
    r35_2.font.name = "Times New Roman"
    r35_2.font.size = Pt(11)

    # P36-P39: Sila 2 points
    pts_s2 = [
        "1. Menjaga niat tulus menolong. Donasi dihimpun untuk meringankan beban korban, sehingga memakai uang bantuan demi kebutuhan pribadi adalah perbuatan nir-adab.",
        "2. Menghargai para penyumbang. Mencatat dan mengumumkan mutasi dana secara terbuka merupakan bentuk adab menghormati niat baik para donatur.",
        "3. Menolak percampuran dana. Pengurus ormawa wajib menahan diri dari godaan memakai uang sumbangan meski hanya untuk keperluan pribadi sementara.",
        "4. Bertanggung jawab penuh. Menyalurkan bantuan tepat sasaran dan tepat jumlah membuktikan kejujuran panitia dalam memegang amanah kemanusiaan."
    ]
    for idx, pt in enumerate(pts_s2):
        p_pt = doc.paragraphs[36 + idx]
        p_pt.clear()
        p_pt.paragraph_format.left_indent = Inches(0.35)
        p_pt.paragraph_format.first_line_indent = Inches(0)
        p_pt.paragraph_format.space_before = Pt(0)
        p_pt.paragraph_format.space_after = Pt(0.6)
        p_pt.paragraph_format.line_spacing = 1.0
        r = p_pt.add_run(pt)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)

    # P40: Sila Kelima
    p40 = doc.paragraphs[40]
    p40.clear()
    p40.paragraph_format.first_line_indent = Inches(0.4)
    p40.paragraph_format.space_before = Pt(0.8)
    p40.paragraph_format.space_after = Pt(0.8)
    p40.paragraph_format.line_spacing = 1.0
    p40.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r40_1 = p40.add_run("Sila kelima. ")
    r40_1.font.name = "Times New Roman"
    r40_1.font.size = Pt(11)
    r40_1.font.bold = True
    r40_2 = p40.add_run(
        "Sila “Keadilan Sosial bagi Seluruh Rakyat Indonesia” menuntut pembagian hak secara adil, patut, dan transparan. Pengelolaan donasi yang baik menjamin keadilan dalam tiga hal:"
    )
    r40_2.font.name = "Times New Roman"
    r40_2.font.size = Pt(11)

    # P41-P43: Sila 5 points
    pts_s5 = [
        "1. Memastikan hak korban bencana. Setiap rupiah donasi adalah hak mutlak korban untuk meringankan beban mereka di lokasi bencana tanpa potongan liar.",
        "2. Keadilan informasi bagi donatur. Donatur berhak mengetahui secara transparan ke mana saja dana yang mereka titipkan disalurkan oleh panitia.",
        "3. Menjaga marwah organisasi kampus. Organisasi mahasiswa yang tertib keuangan membuktikan bahwa generasi muda kampus mampu memegang amanah dengan bersih."
    ]
    for idx, pt in enumerate(pts_s5):
        p_pt = doc.paragraphs[41 + idx]
        p_pt.clear()
        p_pt.paragraph_format.left_indent = Inches(0.35)
        p_pt.paragraph_format.first_line_indent = Inches(0)
        p_pt.paragraph_format.space_before = Pt(0)
        p_pt.paragraph_format.space_after = Pt(0.6)
        p_pt.paragraph_format.line_spacing = 1.0
        r = p_pt.add_run(pt)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)

    # Ensure page break is in P43
    r_pb = p_pt.add_run()
    r_pb.add_break(docx.enum.text.WD_BREAK.PAGE)

    # =========================================================================
    # PAGE 4: Dasar Hukum, Penilaian Kami, Rekomendasi, Kesimpulan
    # =========================================================================
    # P45: Dasar Hukum
    p45 = doc.paragraphs[45]
    p45.clear()
    p45.paragraph_format.space_before = Pt(0)
    p45.paragraph_format.space_after = Pt(2.5)
    p45.paragraph_format.first_line_indent = Inches(0.4)
    p45.paragraph_format.line_spacing = 1.0
    p45.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r45 = p45.add_run(
        "Penggalangan dana donasi publik diatur dalam UU No. 9 Tahun 1961 tentang Pengumpulan Uang atau Barang (Republik Indonesia, 1961) jo. Permensos No. 8 Tahun 2021 dan Permensos No. 8 Tahun 2024 (Kemensos RI, 2021) tentang izin dan pelaporan donasi masyarakat. Terhadap penyimpangan dana sumbangan yang dipercayakan kepada pengurus organisasi kemahasiswaan, delik pidana yang berlaku adalah penggelapan dalam jabatan berdasarkan Pasal 486–488 KUHP baru (Republik Indonesia, 2023), bukan Pasal 8 UU Tipikor karena mahasiswa bukan aparatur sipil negara. Di lingkungan kampus, Peraturan Rektor No. PU.010/AKD27/WR1-BAA/2020 mewajibkan pembukuan yang tertib dan audit LPJ ormawa (Telkom University, 2020). Ketentuan ini berpijak pada UUD 1945 Pasal 31 ayat (3) serta UU Sisdiknas No. 20 Tahun 2003 (Republik Indonesia, 2003) untuk membangun akhlak mulia sivitas akademika, yang ditegaskan kembali dalam Permendiktisaintek No. 39 Tahun 2025 tentang penjaminan mutu tata kelola perguruan tinggi (Kemendiktisaintek, 2025)."
    )
    r45.font.name = "Times New Roman"
    r45.font.size = Pt(11)

    # P47: Penilaian Kami
    p47 = doc.paragraphs[47]
    p47.clear()
    p47.paragraph_format.space_before = Pt(0)
    p47.paragraph_format.space_after = Pt(2.5)
    p47.paragraph_format.first_line_indent = Inches(0.4)
    p47.paragraph_format.line_spacing = 1.0
    p47.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r47 = p47.add_run(
        "Menurut penilaian kami, kendala pertanggungjawaban donasi ormawa selama ini umumnya bukan karena pengurus berniat buruk sejak awal, melainkan karena cara pencatatannya masih sederhana dan manual. Kebiasaan menampung sumbangan di rekening pribadi bendahara demi kepraktisan belanja darurat membuat kas organisasi mudah bercampur dengan saldo pribadi. Celah inilah yang memicu kecurigaan donatur dan risiko selisih kas. Sebagai mahasiswa teknik, kami memandang masalah ini dapat diselesaikan dengan memadukan etika kejujuran mahasiswa dan pembuatan sistem pencatatan digital yang mudah diakses bersama."
    )
    r47.font.name = "Times New Roman"
    r47.font.size = Pt(11)

    # P49: Rekomendasi
    p49 = doc.paragraphs[49]
    p49.clear()
    p49.paragraph_format.space_before = Pt(0)
    p49.paragraph_format.space_after = Pt(2.5)
    p49.paragraph_format.first_line_indent = Inches(0.4)
    p49.paragraph_format.line_spacing = 1.0
    p49.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r49 = p49.add_run(
        "(1) Merancang sistem Dashboard Transparansi Donasi Digital (open ledger) berbasis web oleh mahasiswa Teknik Komputer agar arus kas masuk, pengeluaran, dan bukti nota dapat dicek langsung secara transparan. (2) Menerapkan aturan wajib rekening khusus donasi atas nama lembaga serta standar laporan nirlaba ISAK 35 (IAI, 2019) guna mencegah percampuran kas ormawa dengan rekening pribadi pengurus. (3) Memanfaatkan formulir pencatatan digital lewat ponsel pintar untuk memotret bukti pembelian logistik darurat di pasar saat nota resmi tidak tersedia. (4) Membentuk tim audit verifikasi internal ormawa untuk memeriksa berkas sebelum LPJ diserahkan ke Direktorat Kemahasiswaan dan dipublikasikan ke media sosial. (5) Menandatangani komitmen integritas bagi seluruh pengurus dan relawan posko bencana."
    )
    r49.font.name = "Times New Roman"
    r49.font.size = Pt(11)

    # P51: Kesimpulan
    p51 = doc.paragraphs[51]
    p51.clear()
    p51.paragraph_format.space_before = Pt(0)
    p51.paragraph_format.space_after = Pt(2)
    p51.paragraph_format.first_line_indent = Inches(0.4)
    p51.paragraph_format.line_spacing = 1.0
    p51.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r51 = p51.add_run(
        "Pengelolaan donasi kemanusiaan oleh organisasi mahasiswa di kampus merupakan bentuk nyata kepedulian sosial yang mengamalkan Sila Kedua dan Sila Kelima Pancasila. Niat baik menolong korban bencana harus diimbangi dengan sistem pembukuan yang rapi dan terbuka agar kepercayaan masyarakat tetap terjaga. Melalui komitmen etika sivik mahasiswa dan dukungan teknologi informasi Teknik Komputer, ormawa kampus dapat menjadi pelopor tata kelola yang bersih, menjaga integritas lingkungan akademik, serta mendukung target institusi yang akuntabel pada SDGs 16 (UNGA, 2015)."
    )
    r51.font.name = "Times New Roman"
    r51.font.size = Pt(11)

    doc.save(doc_path)
    print("SUCCESS: Humanized and simplified the entire essay narrative!")

if __name__ == '__main__':
    simplify_and_humanize()

