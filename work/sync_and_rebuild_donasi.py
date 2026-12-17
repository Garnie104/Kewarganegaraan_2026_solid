import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import sys

def sync_citations_and_narrative():
    doc_path = 'dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx'
    doc = docx.Document(doc_path)
    
    print(f"Total paragraphs before: {len(doc.paragraphs)}")
    
    # -------------------------------------------------------------
    # 1. P10: Latar Belakang Paragraf 1 (Mardiasmo 2018 context)
    # -------------------------------------------------------------
    p10 = doc.paragraphs[10]
    p10.clear()
    p10.paragraph_format.first_line_indent = Inches(0.4)
    p10.paragraph_format.space_before = Pt(0)
    p10.paragraph_format.space_after = Pt(2)
    p10.paragraph_format.line_spacing = 1.0
    p10.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r10 = p10.add_run(
        "Aksi tanggap darurat bencana dan penggalangan donasi sosial merupakan wujud nyata kepedulian sivik mahasiswa yang kerap digerakkan oleh organisasi mahasiswa (ormawa), seperti himpunan mahasiswa, unit kegiatan pecinta alam, maupun komunitas relawan kampus. Ketika bencana melanda, ormawa bergerak cepat menghimpun dana masyarakat melalui transfer perbankan, dompet digital, dan posko terbuka. Namun, pengelolaan donasi sukarela di lingkungan kampus kerap menghadapi kendala tata kelola (governance), sistem pencatatan manual, dan lambatnya transparansi pelaporan mutasi dana. Sebagaimana ditegaskan oleh Mardiasmo (2018), prinsip akuntabilitas sektor publik menuntut keterbukaan informasi dan kejelasan pertanggungjawaban kepada masyarakat atas setiap dana yang dihimpun guna menghindari asimetri informasi dan potensi kecurangan."
    )
    r10.font.name = "Times New Roman"
    r10.font.size = Pt(11)

    # -------------------------------------------------------------
    # 2. P11: Latar Belakang Paragraf 2 (ICW 2024 & kasus dana kebencanaan)
    # -------------------------------------------------------------
    p11 = doc.paragraphs[11]
    p11.clear()
    p11.paragraph_format.first_line_indent = Inches(0.4)
    p11.paragraph_format.space_before = Pt(0)
    p11.paragraph_format.space_after = Pt(2)
    p11.paragraph_format.line_spacing = 1.0
    p11.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r11 = p11.add_run(
        "Kami memilih topik ini karena salah satu anggota kelompok kami merupakan pengurus bidang kesekretariatan dan administrasi pelaporan di ormawa kegiatan alam terbuka kampus Telkom University, sehingga memiliki wawasan awal mengenai kendala administrasi alur dana kemanusiaan. Dalam praktiknya, penghimpunan donasi di posko darurat sering kali dialirkan ke rekening pribadi bendahara demi kepraktisan pencairan tunai cepat tanpa segregasi rekening resmi organisasi. Ketiadaan sistem pencatatan real-time membuka celah moral hazard dan kerawanan sengketa akuntabilitas. Menurut laporan tren pemantauan penindakan korupsi oleh Indonesia Corruption Watch (ICW, 2024) serta fakta penyidikan penegak hukum pada kasus penyalahgunaan dana kebencanaan, penyimpangan dana sosial merupakan pelanggaran integritas berat yang mencederai rasa keadilan masyarakat."
    )
    r11.font.name = "Times New Roman"
    r11.font.size = Pt(11)

    # -------------------------------------------------------------
    # 3. P12: Latar Belakang Paragraf 3 (UNGA 2015 SDGs 16)
    # -------------------------------------------------------------
    p12 = doc.paragraphs[12]
    p12.clear()
    p12.paragraph_format.first_line_indent = Inches(0.4)
    p12.paragraph_format.space_before = Pt(0)
    p12.paragraph_format.space_after = Pt(2)
    p12.paragraph_format.line_spacing = 1.0
    p12.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r12 = p12.add_run(
        "Tujuan tulisan ini ada tiga: (1) mengungkap titik rawan tata kelola donasi kemanusiaan pada ormawa kampus, (2) menganalisis akuntabilitas dana publik berdasar etika Sila Kedua dan Sila Kelima Pancasila, dan (3) merumuskan purwarupa sistem transparansi donasi digital khas mahasiswa Teknik Komputer. Urgensi tulisan ini adalah memastikan niat mulia kemanusiaan dibentengi sistem akuntabilitas yang kokoh, sejalan dengan tema Civic Integrity dan target penguatan institusi transparan SDGs 16 (United Nations General Assembly [UNGA], 2015)."
    )
    r12.font.name = "Times New Roman"
    r12.font.size = Pt(11)

    # -------------------------------------------------------------
    # 4. P15: Cara Pengambilan Data 1 - Dokumentasi (Telkom University 2020)
    # -------------------------------------------------------------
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
        "Mengumpulkan poster publikasi open donation di media sosial, rekapitulasi mutasi kas masuk-keluar, format LPJ penyaluran logistik bencana, serta Peraturan Rektor No. PU.010/AKD27/WR1-BAA/2020 tentang Pedoman Umum Organisasi Mahasiswa Telkom University (Telkom University, 2020)."
    )
    r15_2.font.name = "Times New Roman"
    r15_2.font.size = Pt(11)

    # -------------------------------------------------------------
    # 5. P16: Cara Pengambilan Data 2 - Kajian Pustaka (All authentic citations)
    # -------------------------------------------------------------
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
        "Menelaah UU No. 9 Tahun 1961 tentang PUB (Republik Indonesia, 1961) jo. Permensos No. 8 Tahun 2021 dan Permensos No. 8 Tahun 2024 (Kemensos RI, 2021), delik penggelapan Pasal 486–488 KUHP (Republik Indonesia, 2023), standar pelaporan nonlaba ISAK 35 (IAI, 2019), buku Pendidikan Antikorupsi (Kemenristekdikti & KPK, 2018), buku ajar PKn (Kemenristekdikti, 2016), serta etika Pancasila (Kaelan & Zubaidi, 2016)."
    )
    r16_2.font.name = "Times New Roman"
    r16_2.font.size = Pt(11)

    # -------------------------------------------------------------
    # 6. P31: Analisa A Poin 5 - Kajian Pembanding (IAI 2019 & ICW 2024)
    # -------------------------------------------------------------
    p31 = doc.paragraphs[31]
    p31.clear()
    p31.paragraph_format.left_indent = Inches(0.2)
    p31.paragraph_format.first_line_indent = Inches(-0.2)
    p31.paragraph_format.space_before = Pt(0)
    p31.paragraph_format.space_after = Pt(1.5)
    p31.paragraph_format.line_spacing = 1.0
    p31.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r31_1 = p31.add_run("5. Kajian pembanding & regulasi: ")
    r31_1.font.name = "Times New Roman"
    r31_1.font.size = Pt(11)
    r31_1.font.bold = True
    r31_2 = p31.add_run(
        "telaah standar pelaporan nonlaba ISAK 35 (IAI, 2019) serta pemantauan tren korupsi oleh ICW (2024) membuktikan ketiadaan sistem pembukuan terintegrasi membuka celah moral hazard, pengaburan sisa kas (silpa), dan erosi kepercayaan publik."
    )
    r31_2.font.name = "Times New Roman"
    r31_2.font.size = Pt(11)

    # -------------------------------------------------------------
    # 7. P34: Analisis Nilai Pancasila Pengantar (Kaelan & Zubaidi 2016 & Kemenristekdikti 2016)
    # -------------------------------------------------------------
    p34 = doc.paragraphs[34]
    p34.clear()
    p34.paragraph_format.first_line_indent = Inches(0.4)
    p34.paragraph_format.space_before = Pt(0)
    p34.paragraph_format.space_after = Pt(1.5)
    p34.paragraph_format.line_spacing = 1.0
    p34.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r34 = p34.add_run(
        "Pancasila adalah dasar negara, pandangan hidup (Weltanschauung), dan ideologi bangsa Indonesia. Setiap sila memuat nilai moral yang menjadi kompas penuntun perilaku kehidupan bermasyarakat dan berorganisasi (Kaelan & Zubaidi, 2016; Kemenristekdikti, 2016). Setiap rupiah sumbangan publik memuat amanah kemanusiaan yang wajib dipertanggungjawabkan di hadapan Tuhan dan sesama."
    )
    r34.font.name = "Times New Roman"
    r34.font.size = Pt(11)

    # -------------------------------------------------------------
    # 8. P35: Sila Kedua (Kemenristekdikti 2016 & Kemenristekdikti & KPK 2018)
    # -------------------------------------------------------------
    p35 = doc.paragraphs[35]
    p35.clear()
    p35.paragraph_format.first_line_indent = Inches(0.4)
    p35.paragraph_format.space_before = Pt(0)
    p35.paragraph_format.space_after = Pt(1)
    p35.paragraph_format.line_spacing = 1.0
    p35.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r35_1 = p35.add_run("Sila kedua. ")
    r35_1.font.name = "Times New Roman"
    r35_1.font.size = Pt(11)
    r35_1.font.bold = True
    r35_2 = p35.add_run(
        "Sila “Kemanusiaan yang Adil dan Beradab” menuntut penghormatan terhadap harkat kemanusiaan (Kemenristekdikti, 2016), yang dalam tata kelola keuangan diterjemahkan ke dalam nilai integritas, kejujuran budi, dan tanggung jawab memegang amanah donasi (Kemenristekdikti & KPK, 2018). Akuntabilitas donasi mengamalkan sila ini dalam empat hal:"
    )
    r35_2.font.name = "Times New Roman"
    r35_2.font.size = Pt(11)

    # -------------------------------------------------------------
    # 9. P46: Dasar Hukum (UU 9/1961, Permensos 8/2021, KUHP 2023, Tel-U 2020, Sisdiknas 2003, Permendiktisaintek 39/2025)
    # -------------------------------------------------------------
    p46 = doc.paragraphs[46]
    p46.clear()
    p46.paragraph_format.space_before = Pt(0)
    p46.paragraph_format.space_after = Pt(2.5)
    p46.paragraph_format.first_line_indent = Inches(0.4)
    p46.paragraph_format.line_spacing = 1.0
    p46.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r46 = p46.add_run(
        "Penggalangan dana donasi publik diatur dalam UU No. 9 Tahun 1961 tentang Pengumpulan Uang atau Barang (Republik Indonesia, 1961) jo. Permensos No. 8 Tahun 2021 dan Permensos No. 8 Tahun 2024 (Kemensos RI, 2021) mengenai tata cara perizinan dan pelaporan donasi masyarakat. Terhadap penyimpangan dana sumbangan yang dipercayakan kepada pengurus organisasi kemahasiswaan, delik pidana yang berlaku adalah penggelapan dalam jabatan berdasarkan Pasal 486–488 KUHP (Republik Indonesia, 2023), bukan Pasal 8 UU Tipikor yang hanya mengikat aparatur sipil negara. Di lingkungan kampus, Peraturan Rektor No. PU.010/AKD27/WR1-BAA/2020 mewajibkan transparansi pembukuan dan audit LPJ ormawa (Telkom University, 2020). Ketentuan ini berpijak pada amanat UUD 1945 Pasal 31 ayat (3) serta UU Sisdiknas No. 20 Tahun 2003 (Republik Indonesia, 2003) untuk membangun akhlak mulia sivitas akademika, yang ditegaskan kembali dalam Permendiktisaintek No. 39 Tahun 2025 tentang penjaminan mutu tata kelola perguruan tinggi (Kemendiktisaintek, 2025)."
    )
    r46.font.name = "Times New Roman"
    r46.font.size = Pt(11)

    # -------------------------------------------------------------
    # 10. P48: Penilaian kami
    # -------------------------------------------------------------
    p48 = doc.paragraphs[48]
    p48.clear()
    p48.paragraph_format.space_before = Pt(0)
    p48.paragraph_format.space_after = Pt(2.5)
    p48.paragraph_format.first_line_indent = Inches(0.4)
    p48.paragraph_format.line_spacing = 1.0
    p48.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r48 = p48.add_run(
        "Kelemahan akuntabilitas donasi kemanusiaan ormawa selama ini umumnya bermula dari keterbatasan instrumen pencatatan manual dan ketiadaan sistem pembukuan terstandar. Kebiasaan menampung donasi pada rekening pribadi pengurus demi kepraktisan posko darurat menormalisasi percampuran saldo organisasi dengan kas pribadi, yang membuka celah kerawanan moral hazard dan sengketa integritas. Ormawa kampus sebagai wadah calon pemimpin bangsa harus menjadi teladan tata kelola dengan memadukan nilai moral Pancasila, standar pelaporan baku, dan rekayasa teknologi digital."
    )
    r48.font.name = "Times New Roman"
    r48.font.size = Pt(11)

    # -------------------------------------------------------------
    # 11. P50: Rekomendasi (IAI 2019 ISAK 35)
    # -------------------------------------------------------------
    p50 = doc.paragraphs[50]
    p50.clear()
    p50.paragraph_format.space_before = Pt(0)
    p50.paragraph_format.space_after = Pt(2.5)
    p50.paragraph_format.first_line_indent = Inches(0.4)
    p50.paragraph_format.line_spacing = 1.0
    p50.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r50 = p50.add_run(
        "(1) Pembuatan Dashboard Transparansi Donasi Digital berbasis web (open ledger) oleh mahasiswa Teknik Komputer yang menyajikan arus kas masuk-keluar dan bukti nota secara real-time. (2) Penerapan SOP wajib rekening khusus donasi dan standar pelaporan entitas nonlaba berbasis ISAK 35 (IAI, 2019) guna memutus percampuran saldo ormawa dengan kas pribadi pengurus. (3) Penggunaan formulir verifikasi digital dilengkapi dokumentasi foto dan titik lokasi belanja pasar darurat saat kuitansi formal tidak tersedia. (4) Pembentukan tim audit verifikasi internal lintas-divisi ormawa sebelum LPJ resmi dirilis ke media sosial dan Direktorat Kemahasiswaan. (5) Penandatanganan pakta integritas bagi seluruh pengurus dan relawan pengelola donasi."
    )
    r50.font.name = "Times New Roman"
    r50.font.size = Pt(11)

    # -------------------------------------------------------------
    # 12. P52: Kesimpulan (UNGA 2015 SDGs 16)
    # -------------------------------------------------------------
    p52 = doc.paragraphs[52]
    p52.clear()
    p52.paragraph_format.space_before = Pt(0)
    p52.paragraph_format.space_after = Pt(2)
    p52.paragraph_format.first_line_indent = Inches(0.4)
    p52.paragraph_format.line_spacing = 1.0
    p52.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r52 = p52.add_run(
        "Pengelolaan donasi kemanusiaan oleh organisasi mahasiswa di lingkungan kampus merupakan cerminan pengamalan Sila Kedua dan Sila Kelima Pancasila yang wajib dibentengi dari potensi celah korupsi dana publik. Niat kemanusiaan yang luhur tidak akan sempurna tanpa sistem akuntabilitas yang transparan, profesional, dan dapat diaudit. Melalui sinergi antara etika sivik Pancasila dan inovasi teknologi informasi Teknik Komputer, ormawa kampus dapat menjadi pelopor tata kelola yang bersih, menjaga kepercayaan publik, serta mendukung target penguatan institusi akuntabel bebas korupsi SDGs 16 (UNGA, 2015)."
    )
    r52.font.name = "Times New Roman"
    r52.font.size = Pt(11)

    # -------------------------------------------------------------
    # 13. P55-P67: Daftar Pustaka (13 Authentic References)
    # -------------------------------------------------------------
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

    p_dp_idx = None
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip() == "Daftar Pustaka":
            p_dp_idx = i
            break
            
    print(f"Daftar Pustaka heading found at paragraph index {p_dp_idx}")
    
    for r_i, ref_text in enumerate(new_references):
        p_ref = doc.paragraphs[p_dp_idx + 1 + r_i]
        p_ref.clear()
        p_ref.paragraph_format.left_indent = Inches(0.4)
        p_ref.paragraph_format.first_line_indent = Inches(-0.4)
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(2.5)
        p_ref.paragraph_format.line_spacing = 1.0
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r = p_ref.add_run(ref_text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)

    doc.save(doc_path)
    print("SUCCESS: Synchronized all in-text citations, narrative, and bibliography!")

if __name__ == '__main__':
    sync_citations_and_narrative()

