import os
import docx
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def sync():
    base_path = os.path.join("dokumen blum fix", "Artikel_Riset_PKn_Normalisasi_Titip_Absen_Civic_Integrity.docx")
    out_docx = os.path.join("dokumen blum fix", "Artikel_Riset_PKn_Normalisasi_Joki_Tugas_Civic_Integrity.docx")
    
    doc = docx.Document(base_path)
    
    # P1: Title
    doc.paragraphs[1].text = "Normalisasi Joki Tugas di Kalangan Mahasiswa: Pelanggaran Sila Kedua dan Sila Kelima Pancasila serta Ancaman Budaya Antikorupsi"
    doc.paragraphs[1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in doc.paragraphs[1].runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.bold = True
        
    # P8: Ringkasan
    doc.paragraphs[8].text = "Praktik joki tugas di kalangan mahasiswa melanggar etika Pancasila dan memicu korupsi akademik. Pencegahan terstruktur melalui pakta integritas, bimbingan sebaya, dan kanal pelaporan aman harus segera diterapkan."
    doc.paragraphs[8].paragraph_format.first_line_indent = Inches(0.4)
    for r in doc.paragraphs[8].runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

    # P10-P12: Latar Belakang
    latar = [
        "Dalam beberapa waktu terakhir, media sosial di Indonesia diramaikan oleh maraknya penawaran jasa joki tugas kuliah, pengerjaan makalah, hingga skripsi yang diiklankan secara terbuka di platform X (Twitter) dan Telegram (Yoanda et al., 2025; Yustika & Karsidi, 2025). Akun penyedia jasa joki beroperasi menyerupai bisnis profesional dengan ribuan pengikut, memajang testimoni pelanggan, dan menawarkan garansi nilai tinggi. Fenomena ini viral dan menuai keprihatinan luas karena dilakukan secara terbuka tanpa ada rasa bersalah.",
        "Kami memilih judul ini karena fenomena perjokian terjadi di sekitar kita dan mengalami normalisasi sosial. Joki tugas tidak lagi dipandang sebagai pelanggaran akademik, melainkan 'bantuan berbayar' yang lumrah. Masalah ini bukan kasus kecil. Berdasarkan temuan Survei Penilaian Integritas (SPI) Pendidikan KPK, praktik joki tugas akhir dan skripsi dilaporkan oleh 43% responden dan ditemukan di 91% perguruan tinggi di Indonesia (KPK, 2023). Selain itu, 50% responden melaporkan menyontek saat ujian di 94% kampus. Angka ini membuktikan bahwa integritas akademik mahasiswa sedang mengalami krisis.",
        "Tujuan tulisan ini ada tiga: (1) menyajikan fakta keterbukaan industri joki tugas, (2) menganalisisnya dengan nilai Pancasila dan konsep korupsi akademik, dan (3) mengusulkan langkah pencegahan. Urgensinya jelas: joki tugas bukan sekadar malas. Ia merendahkan martabat budi pekerti dan membiasakan jalan pintas curang. Jika dibiarkan, kebiasaan ini menjadi bibit korupsi saat mahasiswa kelak bekerja. Isu ini juga sejalan dengan tema Civic Integrity dan SDGs 16 (perdamaian, keadilan, dan kelembagaan yang tangguh)."
    ]
    for idx, txt in enumerate(latar):
        p = doc.paragraphs[10 + idx]
        p.text = txt
        p.paragraph_format.first_line_indent = Inches(0.4)
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)

    # P15: 1. Dokumentasi
    p15 = doc.paragraphs[15]
    p15.text = ""
    r1 = p15.add_run("1. Dokumentasi: ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11.5)
    r1.font.bold = True
    r2 = p15.add_run("Mengumpulkan bukti publik tangkapan layar promosi akun joki di media sosial X, katalog harga di Telegram, serta contoh format pemesanan dan testimoni yang dipajang secara terbuka oleh penyedia jasa. Setiap data dicek silang dengan tetap menjaga etika dan menyamarkan identitas akun.")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    # P16: 2. Kajian Pustaka
    p16 = doc.paragraphs[16]
    p16.text = ""
    r1 = p16.add_run("2. Kajian Pustaka: ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11.5)
    r1.font.bold = True
    r2 = p16.add_run("Laporan resmi SPI Pendidikan KPK (2023), buku ajar Pendidikan Kewarganegaraan (Kemenristekdikti, 2016), UU No. 20 Tahun 2003 tentang Sisdiknas, dan Permendikbudristek No. 53 Tahun 2023.")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    # P17: 3. Kuesioner Daring (Google Form)
    p17 = doc.paragraphs[17]
    p17.text = ""
    r1 = p17.add_run("3. Kuesioner Daring (Google Form): ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11.5)
    r1.font.bold = True
    r2 = p17.add_run("Menjaring data kuantitatif persepsi mahasiswa mengenai frekuensi melihat penawaran joki di media sosial, jenis tugas yang paling sering dijokikan, serta faktor pendorong utama secara acak dan anonim.")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    # P18: 4. Wawancara
    p18 = doc.paragraphs[18]
    p18.text = ""
    r1 = p18.add_run("4. Wawancara: ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11.5)
    r1.font.bold = True
    r2 = p18.add_run("Narasumber: mahasiswa pengguna/pengamat joki dan dosen pengampu. Etika: meminta izin, merahasiakan identitas, dan tidak merekam tanpa izin. Panduan pertanyaan:")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    # P19-P23: Wawancara questions
    questions = [
        "a. Apa alasan utama mahasiswa menggunakan atau memaklumi jasa joki tugas?",
        "b. Di mana batas etis antara belajar bersama teman dengan membayar joki?",
        "c. Apakah ada rasa bersalah atau takut sanksi saat memakai jasa joki?",
        "d. Bagaimana cara dosen mendeteksi tugas yang dikerjakan pihak ketiga?",
        "e. Apa langkah nyata yang perlu dibuat kampus agar joki tidak berulang?"
    ]
    for idx, q in enumerate(questions):
        p = doc.paragraphs[19 + idx]
        p.text = q
        p.paragraph_format.left_indent = Inches(0.4)
        p.paragraph_format.first_line_indent = Inches(0)
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(10.5)

    # P27-P31: Hasil Data
    num_data = [
        ("1. Waktu dan media: ", "promosi joki aktif setiap hari di platform X, Instagram, dan Telegram, dengan lonjakan permintaan menjelang masa UTS, UAS, dan batas akhir skripsi (Yoanda et al., 2025)."),
        ("2. Pihak terlibat: ", "mahasiswa aktif sebagai pemesan, serta penyedia joki dari kalangan mahasiswa senior, alumni, hingga agensi komersial terorganisir."),
        ("3. Motif dan celah: ", "tekanan mempertahankan IPK tinggi untuk beasiswa, manajemen waktu buruk, serta minimnya wadah bertanya tugas di hari biasa karena bimbingan lab/himpunan hanya ada musiman saat UTS/UAS (Sagoro, 2013)."),
        ("4. Modus dan tarif: ", "tarif tugas esai berkisar Rp 25.000–Rp 75.000; tugas analisis/koding berkisar Rp 100.000–Rp 300.000; dan skripsi berkisar Rp 1.500.000–Rp 4.500.000 dengan jaminan lolos Turnitin memakai teknik parafrase manipulatif."),
        ("5. Temuan KPK: ", "data SPI Pendidikan KPK membuktikan perjokian dan kecurangan akademik telah meluas di mayoritas kampus.")
    ]
    for idx, (b_title, b_desc) in enumerate(num_data):
        p = doc.paragraphs[27 + idx]
        p.text = ""
        r1 = p.add_run(b_title)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(11.5)
        r1.font.bold = True
        r2 = p.add_run(b_desc)
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(11.5)

    # Table 0: Table 1 KPK Data
    table = doc.tables[0]
    kpk_rows = [
        ("Joki Tugas Akhir & Skripsi", "43% responden Dikti", "Ditemukan di 91% kampus"),
        ("Menyontek Saat Ujian", "50% responden Dikti", "Tersebar di 94% kampus"),
        ("Plagiarisme Karya Ilmiah", "48% responden Dikti", "Ditemukan di 93% kampus"),
        ("Kompromi Teman (Takut Tolak Curang)", "18% responden Dikti", "Terjadi di 71% kampus")
    ]
    for r_idx, items in enumerate(kpk_rows):
        row = table.rows[r_idx + 1]
        for c_idx, val in enumerate(items):
            cell = row.cells[c_idx]
            cell.text = val
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx > 0 else WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(9)

    # P34: Pancasila intro
    p34 = doc.paragraphs[34]
    p34.text = "Pancasila adalah dasar negara, pandangan hidup (Weltanschauung), dan ideologi bangsa Indonesia. Setiap sila memuat nilai yang menjadi aturan dan norma hidup bersama (Kaelan, 2018). Sebagai ideologi, Pancasila tidak cukup dihafal. Ia harus tampak dalam perilaku sehari-hari, termasuk dalam kejujuran akademik di kampus."
    p34.paragraph_format.first_line_indent = Inches(0.4)
    for r in p34.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(11.5)

    # P35: Sila kedua intro
    p35 = doc.paragraphs[35]
    p35.text = ""
    r1 = p35.add_run("Sila kedua. ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11.5)
    r1.font.bold = True
    r2 = p35.add_run("Sila “Kemanusiaan yang Adil dan Beradab” menuntut kita menjunjung tinggi budi pekerti, kejujuran budi, dan adab intelektual (KPK, 2020; Yustika & Karsidi, 2025). Kasus joki melanggar sila ini dalam empat hal:")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    # P36-P39: Sila kedua points (Native Numbered List)
    sila2_pts = [
        "Martabat diabaikan. Mahasiswa merendahkan akal budinya dengan membeli karya orang lain.",
        "Tidak beradab. Menyerahkan karya pihak ketiga atas nama diri sendiri adalah kebohongan intelektual.",
        "Mematikan kemandirian. Mahasiswa kehilangan proses olah pikir yang mengasah karakter.",
        "Empati rendah. Mahasiswa bersikap egois dan pragmatis demi mengejar nilai semu."
    ]
    for idx, pt in enumerate(sila2_pts):
        p = doc.paragraphs[36 + idx]
        p.text = pt
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)

    # P40: Sila kelima intro
    p40 = doc.paragraphs[40]
    p40.text = ""
    r1 = p40.add_run("Sila kelima. ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11.5)
    r1.font.bold = True
    r2 = p40.add_run("Sila “Keadilan Sosial bagi Seluruh Rakyat Indonesia” menuntut keadilan dan meritokrasi. Joki mencederai keadilan dalam tiga hal:")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    # P41-P43: Sila kelima points (Native Numbered List)
    sila5_pts = [
        "Tidak adil bagi mahasiswa jujur. Mahasiswa mandiri berisiko kalah nilai dari pengguna joki.",
        "Ketimpangan uang. Mahasiswa berduit membeli nilai A tanpa bersusah payah belajar.",
        "Merusak persaingan sehat. Prestasi palsu merebut hak beasiswa dan peluang kerja dari mahasiswa jujur."
    ]
    for idx, pt in enumerate(sila5_pts):
        p = doc.paragraphs[41 + idx]
        p.text = pt
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)

    # P45: Dasar hukum heading
    doc.paragraphs[45].text = "Dasar hukum"
    doc.paragraphs[45].paragraph_format.first_line_indent = Inches(0.4)
    for r in doc.paragraphs[45].runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.bold = True

    # P46: Dasar hukum text
    p46 = doc.paragraphs[46]
    p46.text = "UUD 1945 Pasal 31 ayat (3) memandatkan pendidikan yang mencerdaskan dan berakhlak mulia. UU No. 20 Tahun 2003 (Sisdiknas) Pasal 25 ayat (2) dan Pasal 70 melarang karya jiplakan atau hasil karya pihak lain untuk meraih gelar dengan ancaman pidana penjara 2 tahun atau denda Rp 200 juta serta pencabutan gelar kesarjanaan. Permendikbudristek No. 53 Tahun 2023 juga mewajibkan perguruan tinggi menjamin penjaminan mutu dan integritas akademik."
    p46.paragraph_format.first_line_indent = Inches(0.4)
    for r in p46.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(11.5)

    # P47: Penilaian kami heading
    doc.paragraphs[47].text = "Penilaian kami"
    doc.paragraphs[47].paragraph_format.first_line_indent = Inches(0.4)
    for r in doc.paragraphs[47].runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.bold = True

    # P48: Penilaian kami text
    p48 = doc.paragraphs[48]
    p48.text = "Penanganan joki di kampus saat ini masih sebatas sanksi pasif dalam buku kode etik yang jarang ditegakkan karena dosen sulit membuktikan tugas joki. Padahal Pancasila menuntut pencegahan nyata, bukan hanya aturan tertulis. Mahasiswa terdorong memakai joki karena asesmen dosen sering hanya menilai berkas tertulis (submission-based) tanpa menguji pemahaman secara langsung. Tekanan IPK untuk beasiswa juga memperparah keadaan. Namun, kompromi integritas demi nilai instan adalah bibit suap dan korupsi kerah putih di masa depan. Kampus harus membangun pencegahan sistemik yang memutus permintaan dan penawaran joki."
    p48.paragraph_format.first_line_indent = Inches(0.4)
    for r in p48.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(11.5)

    # P49: Rekomendasi
    p49 = doc.paragraphs[49]
    p49.text = ""
    r1 = p49.add_run("Rekomendasi\n")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(12)
    r1.font.bold = True
    r2 = p49.add_run("(1) Pengesahan Pakta Integritas Akademik digital pada kontrak kuliah awal semester, dengan sanksi pembatalan nilai hingga skorsing bagi pemesan dan penyedia joki. (2) Redesain evaluasi dosen menjadi asesmen berbasis proses (seperti tanya jawab lisan acak atau presentasi tugas) yang tidak bisa diwakilkan joki. (3) Pembentukan program bimbingan sebaya ('Klinik Belajar Mandiri' / peer-tutoring) di bawah Himpunan Mahasiswa Jurusan (HMJ) untuk mendampingi mahasiswa kesulitan secara gratis dan legal. (4) Pembentukan kanal pelaporan (whistleblowing system) anonim yang aman di tingkat program studi untuk memutus sindikat joki. (5) Sosialisasi budaya antikorupsi dan nilai Pancasila secara berkala dalam kegiatan kemahasiswaan dan PKKMB.")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    # P50: Kesimpulan
    p50 = doc.paragraphs[50]
    p50.text = ""
    r1 = p50.add_run("Kesimpulan\n")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(12)
    r1.font.bold = True
    r2 = p50.add_run("Praktik joki tugas bertentangan dengan Sila Kedua dan Sila Kelima Pancasila karena merusak adab kejujuran intelektual, mencederai rasa keadilan mahasiswa jujur, dan menanam bibit korupsi skala mikro. Fenomena ini telah menjadi krisis integritas sistemik di 91% perguruan tinggi Indonesia. Kampus tidak boleh diam. Pencegahan harus diperkuat melalui pakta integritas di kelas, asesmen proses oleh dosen, bimbingan belajar sebaya oleh HMJ, dan kanal pelaporan yang aman. Dengan begitu, nilai Pancasila dan budaya antikorupsi hadir dalam perilaku nyata mahasiswa, bukan hanya menjadi teori di ruang kelas.")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11.5)

    # P52: Daftar Pustaka (CENTER)
    doc.paragraphs[52].text = "Daftar Pustaka"
    doc.paragraphs[52].alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in doc.paragraphs[52].runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.bold = True

    # P53-P65: Daftar Pustaka 13 references
    joki_refs = [
        "Bretag, T., Harper, R., Burton, M., Ellis, C., Newton, P., & Rozenberg, P. (2019). Contract cheating: A survey of Australian higher education students. Studies in Higher Education, 44(11), 1837–1856. https://doi.org/10.1080/03075079.2018.1462788",
        "Kaelan. (2018). Pendidikan Kewarganegaraan untuk Perguruan Tinggi (Edisi Revisi). Yogyakarta: Penerbit Paradigma.",
        "Kementerian Pendidikan, Kebudayaan, Riset, dan Teknologi. (2023). Peraturan Menteri Pendidikan, Kebudayaan, Riset, dan Teknologi Nomor 53 Tahun 2023 tentang Penjaminan Mutu Pendidikan Tinggi. Jakarta: Kemendikbudristek.",
        "Kementerian Riset, Teknologi, dan Pendidikan Tinggi. (2016). Pendidikan Kewarganegaraan untuk Perguruan Tinggi. Jakarta: Ditjen Belmawa Kemenristekdikti RI.",
        "Komisi Pemberantasan Korupsi. (2020). Panduan Pembelajaran Pendidikan Antikorupsi untuk Perguruan Tinggi. Jakarta: Direktorat Pendidikan dan Pelayanan Masyarakat KPK RI.",
        "Komisi Pemberantasan Korupsi. (2023). Laporan Hasil Survei Penilaian Integritas (SPI) Pendidikan 2023: Memotret Karakter Integritas di Satuan Pendidikan. Jakarta: KPK RI.",
        "McCabe, D. L., Butterfield, K. D., & Treviño, L. K. (2012). Cheating in college: Why students do it and what educators can do about it. Baltimore: Johns Hopkins University Press.",
        "Republik Indonesia. (2003). Undang-Undang Republik Indonesia Nomor 20 Tahun 2003 tentang Sistem Pendidikan Nasional. Lembaran Negara RI Tahun 2003 Nomor 78.",
        "Sagoro, E. M. (2013). Pensinergian mahasiswa, dosen, dan lembaga dalam pencegahan kecurangan akademik mahasiswa akuntansi. Jurnal Pendidikan Akuntansi Indonesia, 11(2), 54–67. https://doi.org/10.21831/jpai.v11i2.1691",
        "Undang-Undang Dasar Negara Republik Indonesia Tahun 1945.",
        "United Nations. (2015). Transforming our world: The 2030 Agenda for Sustainable Development (Goal 16: Peace, Justice, and Strong Institutions). New York: UN Publishing.",
        "Yoanda, I. S., Rafni, A., Hasrul, & Bakhtiar, Y. (2025). Fenomena praktik joki tugas mata kuliah PPkn pada kalangan mahasiswa di aplikasi Twitter. Jurnal Pendidikan Tambusai, 9(1), 3409–3417. https://doi.org/10.31004/jptam.v9i1.25665",
        "Yustika, N., & Karsidi, R. (2025). Fenomena joki tugas mahasiswa di ruang digital: Studi netnografi grup Telegram. Jurnal Diskursus Pendidikan Sosiologi, 3(2), 112–126. http://journal.unj.ac.id/unj/index.php/jdps"
    ]
    for idx, ref in enumerate(joki_refs):
        p = doc.paragraphs[53 + idx]
        p.text = ref
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.first_line_indent = Inches(-0.3)
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(9)

    # P67: Lampiran Essay
    doc.paragraphs[67].text = "Lampiran Essay"
    for r in doc.paragraphs[67].runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.bold = True

    # P68: Poster Joki
    p68 = doc.paragraphs[68]
    p68.text = ""
    p68.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if os.path.exists("poster_joki.png"):
        p68.add_run().add_picture("poster_joki.png", width=Inches(3.7))

    doc.save(out_docx)
    print(f"Synchronized Joki Tugas document saved at: {out_docx}")

if __name__ == "__main__":
    sync()

