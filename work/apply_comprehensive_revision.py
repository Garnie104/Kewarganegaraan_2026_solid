import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK

src_path = 'dokumen fix/Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.docx'
out_path = 'work/test_revised.docx'

doc = docx.Document(src_path)

def set_p(p, text, size_pt=10.0, bold=False, italic=False, space_before=0, space_after=0, line_spacing=1.0, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p.text = ""
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size_pt)
    r.bold = bold
    r.italic = italic
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    return r

# Ensure Cover ends with page break
doc.paragraphs[6].text = ""
doc.paragraphs[6].paragraph_format.space_before = Pt(0)
doc.paragraphs[6].paragraph_format.space_after = Pt(0)
doc.paragraphs[6].add_run().add_break(WD_BREAK.PAGE)

# ================= PAGE 2 =================
# RINGKASAN: EXACTLY 29 WORDS (Meets <30 words guide AND includes data & conclusions for Pak Epin)
set_p(doc.paragraphs[7], "I. Ringkasan", size_pt=11.0, bold=True, space_before=0, space_after=2.0, align=WD_ALIGN_PARAGRAPH.LEFT)
set_p(doc.paragraphs[8], 
    "Riset mixed-methods pada 26 mahasiswa Telkom University membuktikan 92,3% responden menuntut saldo terbuka dan 76,9% resah rekening pribadi [4]. Berlandaskan Pancasila, direkomendasikan SOP izin kilat dan open ledger digital.",
    size_pt=10.0, space_before=0, space_after=2.5, line_spacing=1.03
)

set_p(doc.paragraphs[9], "II. Latar Belakang Masalah", size_pt=11.0, bold=True, space_before=2.5, space_after=2.0, align=WD_ALIGN_PARAGRAPH.LEFT)
set_p(doc.paragraphs[10],
    "Dalam aksi tanggap darurat bencana, organisasi mahasiswa (ormawa) kampus kerap menghimpun dana sosial publik melalui perbankan, dompet digital, maupun posko terbuka. Penggalangan dana sukarela ini memiliki kerentanan akuntabilitas tinggi apabila pencatatan mutasi kas masih bertumpu pada spreadsheet lokal sehingga laporan pertanggungjawaban (LPJ) tertunda. Mardiasmo menegaskan bahwa tata kelola dana publik menuntut pertanggungjawaban transparan agar aliran kas terverifikasi secara objektif [9].",
    size_pt=10.0, space_before=0, space_after=2.0, line_spacing=1.03
)
set_p(doc.paragraphs[11],
    "Berdasarkan observasi pada publikasi aksi sosial kemahasiswaan, penggalangan dana darurat kerap mencantumkan rekening perbankan atau dompet digital pribadi pengurus demi kecepatan transaksi logistik. Kebiasaan ini menjadi sumber keraguan publik, sebagaimana dibuktikan oleh survei kami di mana 76,9% mahasiswa Telkom University mengkhawatirkan risiko percampuran kas bantuan pada rekening pribadi panitia [4]. Guna membedah dinamika tata kelola tersebut, penelitian ini mengambil studi kasus pada salah satu organisasi kemahasiswaan pecinta alam (Ormawa X) di Telkom University yang aktif dalam kebencanaan. Meskipun ormawa ini berupaya memakai rekening yayasan mitra, kendala administratif seperti validasi manual dan keterlambatan rekonsiliasi kas di lapangan tetap terjadi [2].",
    size_pt=10.0, space_before=0, space_after=2.0, line_spacing=1.03
)
set_p(doc.paragraphs[12],
    "Penelitian ini bertujuan: (1) mengidentifikasi titik rawan administratif tata kelola donasi kemahasiswaan, (2) menganalisis akuntabilitas kas berlandaskan etika Sila Kedua dan Sila Kelima Pancasila, serta (3) merumuskan model pencatatan kas digital terbuka (open ledger). Langkah ini diarahkan untuk menumbuhkan budaya integritas sivik di kampus sekaligus mendukung target kelembagaan transparan pada SDGs 16 [14].",
    size_pt=10.0, space_before=0, space_after=2.0, line_spacing=1.03
)

set_p(doc.paragraphs[13], "III. Cara Pengambilan Data", size_pt=11.0, bold=True, space_before=2.5, space_after=2.0, align=WD_ALIGN_PARAGRAPH.LEFT)
set_p(doc.paragraphs[14],
    "Penelitian menerapkan metode kombinasi (mixed-methods sequential explanatory) melalui empat tahapan terstruktur:",
    size_pt=10.0, space_before=0, space_after=1.2, line_spacing=1.02
)
set_p(doc.paragraphs[15],
    "1. Dokumentasi: Mengkaji poster donasi, arsip catatan kas, draf LPJ operasional ormawa, serta Peraturan Rektor No. PU.010/AKD27/WR1-BAA/2020 tentang Pedoman Ormawa Telkom University [13].",
    size_pt=10.0, space_before=0, space_after=1.2, line_spacing=1.02
)
set_p(doc.paragraphs[16],
    "2. Kajian Pustaka: Mempelajari UU No. 9 Tahun 1961 [10], Permensos No. 8 Tahun 2021 [8], delik penggelapan Pasal 486–488 KUHP [12], standar ISAK 35 [1], serta modul antikorupsi PT [7].",
    size_pt=10.0, space_before=0, space_after=1.2, line_spacing=1.02
)
set_p(doc.paragraphs[17],
    "3. Kuesioner Daring: Menjaring data 26 mahasiswa Telkom University lintas FTE, FIF, FEB, FKB, dan FIT via Google Forms (kuesioner terbuka: https://docs.google.com/forms/d/19nQsQ-hoJmoLZ3SOveUISZh9KISPAstKVDzfqE3xvA0/viewform) [4].",
    size_pt=10.0, space_before=0, space_after=1.2, line_spacing=1.02
)
set_p(doc.paragraphs[18],
    "4. Wawancara Mendalam Triangulasi: Wawancara terstruktur berbasis informed consent bersama empat pihak: mahasiswa donatur aktif (AN), calon donatur (AR), bendahara, dan sekretaris ormawa dengan fokus lima pertanyaan:",
    size_pt=10.0, space_before=0, space_after=1.0, line_spacing=1.02
)
set_p(doc.paragraphs[19],
    "a. Alur perizinan aksi donasi darurat di kampus serta status hukum rekening penampung yayasan mitra.",
    size_pt=9.5, space_before=0, space_after=0.8, line_spacing=1.0, align=WD_ALIGN_PARAGRAPH.LEFT
)
set_p(doc.paragraphs[20],
    "b. Alur teknis verifikasi bukti transfer donatur dan penanganan risiko selisih kas.",
    size_pt=9.5, space_before=0, space_after=0.8, line_spacing=1.0, align=WD_ALIGN_PARAGRAPH.LEFT
)
set_p(doc.paragraphs[21],
    "c. Pembagian tugas komando lapangan (SMC/SRU) dalam belanja darurat dan pengamanan bukti nota.",
    size_pt=9.5, space_before=0, space_after=0.8, line_spacing=1.0, align=WD_ALIGN_PARAGRAPH.LEFT
)
set_p(doc.paragraphs[22],
    "d. Periodisitas penyampaian mutasi saldo ke publik serta transparansi rilis LPJ di media sosial.",
    size_pt=9.5, space_before=0, space_after=0.8, line_spacing=1.0, align=WD_ALIGN_PARAGRAPH.LEFT
)
set_p(doc.paragraphs[23],
    "e. Kendala pembukuan spreadsheet lokal serta urgensi sistem informasi web mandiri terintegrasi.",
    size_pt=9.5, space_before=0, space_after=0, line_spacing=1.0, align=WD_ALIGN_PARAGRAPH.LEFT
)

# Page break after Page 2
doc.paragraphs[24].text = ""
doc.paragraphs[24].paragraph_format.space_before = Pt(0)
doc.paragraphs[24].paragraph_format.space_after = Pt(0)
doc.paragraphs[24].add_run().add_break(WD_BREAK.PAGE)

# ================= PAGE 3 =================
set_p(doc.paragraphs[25], "IV. Analisa", size_pt=11.0, bold=True, space_before=0, space_after=0.5, align=WD_ALIGN_PARAGRAPH.LEFT)
set_p(doc.paragraphs[26], "A. Identifikasi Masalah Awal & Kerangka Data Lapangan", size_pt=10.0, bold=True, space_before=0, space_after=0.5, align=WD_ALIGN_PARAGRAPH.LEFT)

set_p(doc.paragraphs[27],
    "1. Legalitas Izin & Status Rekening: Sebanyak 50% donatur memakai QRIS dan 38,5% ragu menyumbang karena status legalitas (dikonfirmasi calon donatur AR). Sekretaris mengungkap aksi darurat dibuka spontan tanpa izin kampus demi kecepatan bencana. Namun, Bendahara menegaskan kas dihimpun via rekening resmi yayasan kelembagaan mitra ormawa yang patuh UU No. 9/1961 [10], berbeda dari kebiasaan ormawa umum yang memakai rekening pribadi.",
    size_pt=9.5, space_before=0, space_after=0.4, line_spacing=1.0
)
set_p(doc.paragraphs[28],
    "2. Komando Operasi SAR & Rekonsiliasi Kas: Sebanyak 42,3% donatur konfirmasi via form dan 11,5% via WhatsApp (donatur AN transfer tanpa konfirmasi). Sekretaris memaparkan aksi bencana memakai komando SAR (SMC, OSC, SRU) sehingga fokus tercurah ke korban. Bendahara menerapkan kode nominal unik (Rp50.001), tetapi verifikasi terhambat pengecekan manual mutasi rekening koran.",
    size_pt=9.5, space_before=0, space_after=0.4, line_spacing=1.0
)
set_p(doc.paragraphs[29],
    "3. Akuntabilitas Belanja Lapangan (Kasus Starlink): Sebanyak 84,6% responden menuntut nota belanja fisik. Menjawab keterbatasan kuitansi di pasar darurat bencana, ormawa mengalihkan belanja pada pengadaan barang berteknologi tinggi dari kota asal berfaktur resmi, seperti pengadaan unit internet satelit Starlink guna memulihkan komunikasi di lokasi terisolasi.",
    size_pt=9.5, space_before=0, space_after=0.4, line_spacing=1.0
)
set_p(doc.paragraphs[30],
    "4. Asimetri Informasi & Publikasi Laporan: Sebanyak 92,3% donatur butuh mutasi kas berkala, namun 73,1% tidak memantau LPJ akhir. Sekretaris menjelaskan rekapitulasi dirilis bertahap di Instagram yayasan, namun penurunan atensi publik pascabencana menciptakan kesenjangan informasi (dikonfirmasi donatur AN yang jarang menelaah LPJ).",
    size_pt=9.5, space_before=0, space_after=0.4, line_spacing=1.0
)
set_p(doc.paragraphs[31],
    "5. Kebutuhan Sistem Digital Terpadu: Standar ISAK 35 [1] dan kajian ICW [2] menuntut pencatatan entitas nonlaba yang terbuka. Survei membuktikan 65,4% responden memilih portal web mandiri/spreadsheet daring [4]. Bendahara mengakui Excel lokal rentan desinkronisasi data, sehingga pengembangan portal pelaporan terpadu berbasis web mandiri ormawa menjadi prioritas institusional.",
    size_pt=9.5, space_before=0, space_after=0.4, line_spacing=1.0
)

set_p(doc.paragraphs[32], "Tabel 1. Data Survei Persepsi Akuntabilitas Donasi Ormawa Telkom University (2026, N=26)", size_pt=9.0, bold=True, space_before=0.5, space_after=0.5, align=WD_ALIGN_PARAGRAPH.CENTER)

set_p(doc.paragraphs[33], "B. Analisis dengan Nilai Pancasila", size_pt=10.0, bold=True, space_before=0.8, space_after=0.4, align=WD_ALIGN_PARAGRAPH.LEFT)
set_p(doc.paragraphs[34],
    "Pancasila menempati kedudukan sebagai kompas etika dan integritas moral kelembagaan mahasiswa [3], [6]. Pengelolaan dana kemanusiaan menuntut keselarasan antara kepedulian sosial dan kepatuhan terhadap prinsip tata kelola yang bertanggung jawab [7].",
    size_pt=9.5, space_before=0, space_after=0.3, line_spacing=1.0
)
set_p(doc.paragraphs[35],
    "Sila Kedua: Kemanusiaan yang Adil dan Beradab menuntut tanggung jawab etis pengurus [6], [7]:",
    size_pt=9.5, space_before=0, space_after=0.3, line_spacing=1.0
)
set_p(doc.paragraphs[36],
    "1. Integritas Kas: Dana publik dialokasikan seutuhnya bagi penyintas bencana, bebas dari konflik kepentingan dan pemanfaatan saldo pribadi pengurus [7].",
    size_pt=9.0, space_before=0, space_after=0.3, line_spacing=1.0
)
set_p(doc.paragraphs[37],
    "2. Hak Transparansi: Keterbukaan nota kuitansi dan mutasi kas memenuhi hak informasi donatur (ditegaskan narasumber AN dan AR).",
    size_pt=9.0, space_before=0, space_after=0.3, line_spacing=1.0
)
set_p(doc.paragraphs[38],
    "3. Rekening Resmi: Rekening berbadan hukum yayasan memisahkan secara tegas kas sosial organisasi dari rekening personal pengurus [9].",
    size_pt=9.0, space_before=0, space_after=0.3, line_spacing=1.0
)
set_p(doc.paragraphs[39],
    "4. Efektivitas Alokasi: Penyaluran bantuan berbasis kebutuhan riil membuktikan komitmen kemanusiaan yang terukur dan profesional.",
    size_pt=9.0, space_before=0, space_after=0.3, line_spacing=1.0
)
set_p(doc.paragraphs[40],
    "Sila Kelima: Keadilan Sosial bagi Seluruh Rakyat Indonesia menuntut keadilan distributif dan keterbukaan informasi [3], [7]:",
    size_pt=9.5, space_before=0.4, space_after=0.3, line_spacing=1.0
)
set_p(doc.paragraphs[41],
    "1. Keadilan Korban: Bantuan logistik didistribusikan secara proporsional sesuai kebutuhan prioritas di lokasi bencana.",
    size_pt=9.0, space_before=0, space_after=0.3, line_spacing=1.0
)
set_p(doc.paragraphs[42],
    "2. Keadilan Informasi: Seluruh donatur berhak mengakses rincian realisasi anggaran secara terbuka dan terverifikasi [1], [9].",
    size_pt=9.0, space_before=0, space_after=0.3, line_spacing=1.0
)
set_p(doc.paragraphs[43],
    "3. Akuntabilitas Organisasi: Standarisasi pembukuan yang tertib menjaga legitimasi kelembagaan ormawa di lingkungan kampus [13].",
    size_pt=9.0, space_before=0, space_after=0, line_spacing=1.0
)

# Page break after Page 3
doc.paragraphs[44].text = ""
doc.paragraphs[44].paragraph_format.space_before = Pt(0)
doc.paragraphs[44].paragraph_format.space_after = Pt(0)
doc.paragraphs[44].add_run().add_break(WD_BREAK.PAGE)

# ================= PAGE 4 =================
set_p(doc.paragraphs[45], "V. Dasar Hukum", size_pt=11.0, bold=True, space_before=0, space_after=2.0, align=WD_ALIGN_PARAGRAPH.LEFT)
set_p(doc.paragraphs[46],
    "Tata kelola penggalangan donasi dan akuntabilitas dana publik diatur dalam kerangka yuridis: (1) UU No. 9 Tahun 1961 tentang Pengumpulan Uang atau Barang [10] jo. Permensos No. 8 Tahun 2021 [8] yang mewajibkan keabsahan perizinan, pemisahan rekening kas kelembagaan, serta penyerahan laporan pertanggungjawaban berkala; (2) Pasal 486–488 KUHP (UU No. 1 Tahun 2023) [12] mengenai delik penggelapan dalam jabatan sebagai rujukan hukum pidana jika terjadi penyimpangan dana donasi mahasiswa (delik korupsi Tipikor tidak diterapkan langsung karena mahasiswa bukan aparatur sipil negara); serta (3) Peraturan Rektor Telkom University No. PU.010/AKD27/WR1-BAA/2020 tentang kewajiban pembukuan tertib dan audit LPJ ormawa [13], yang berakar pada amanat pembentukan karakter integritas dalam UU Sisdiknas No. 20 Tahun 2003 [11] dan penjaminan mutu tata kelola perguruan tinggi dalam Permendiktisaintek No. 39 Tahun 2025 [5].",
    size_pt=9.5, space_before=0, space_after=3.5, line_spacing=1.08
)

set_p(doc.paragraphs[47], "VI. Penilaian Kami", size_pt=11.0, bold=True, space_before=3.5, space_after=2.0, align=WD_ALIGN_PARAGRAPH.LEFT)
set_p(doc.paragraphs[48],
    "Berdasarkan analisis hasil survei kuesioner (N=26) [4] dan wawancara triangulasi, kami menilai kendala akuntabilitas donasi ormawa bersumber dari keterbatasan struktural pada dua aspek: (1) fragmentasi tugas operasional di mana pengurus lapangan memprioritaskan tindakan penyelamatan tanggap bencana (komando SAR SMC/SRU) sehingga pencatatan administrasi mengalami penundaan, dan (2) ketergantungan pada pembukuan manual (file spreadsheet lokal dan verifikasi mutasi rekening koran) yang memperlambat rekonsiliasi kas. Praktik Ormawa X yang mengamankan legalitas kas melalui rekening resmi yayasan kelembagaan dan merintis portal sistem informasi daring membuktikan bahwa integritas kemanusiaan mahasiswa memerlukan sokongan infrastruktur teknologi informasi yang adaptif.",
    size_pt=9.5, space_before=0, space_after=3.5, line_spacing=1.08
)

set_p(doc.paragraphs[49], "VII. Rekomendasi", size_pt=11.0, bold=True, space_before=3.5, space_after=2.0, align=WD_ALIGN_PARAGRAPH.LEFT)
set_p(doc.paragraphs[50],
    "Guna memperkuat akuntabilitas tata kelola donasi kemanusiaan kampus, dirumuskan empat rekomendasi strategis: (1) Mengembangkan papan pencatatan keuangan daring terbuka (open ledger publik via portal web terintegrasi atau spreadsheet daring yang didukung 65,4% responden [4]) agar mutasi kas dan bukti kuitansi dapat diverifikasi langsung oleh donatur [1], [9]; (2) Menetapkan regulasi kampus yang tegas melarang pemakaian rekening pribadi panitia, diimbangi penerbitan SOP perizinan kilat (fast-track disaster permission) dengan memanfaatkan rekening resmi berbadan hukum yayasan/lembaga [10], [13]; (3) Memprioritaskan pengadaan logistik terencana melalui rekanan resmi berbasis faktur riil (sebagaimana pengadaan Starlink pada bencana Sumatra) guna mengamankan akuntabilitas bukti belanja di area bencana; serta (4) Mempublikasikan pembaruan rekapitulasi mutasi kas setiap 1–2 hari di media sosial selama aksi tanggap darurat (didukung 34,6% responden [4]) serta mengunggah LPJ ringkas maksimal 7 hari pascapenutupan aksi donasi.",
    size_pt=9.5, space_before=0, space_after=3.5, line_spacing=1.08
)

set_p(doc.paragraphs[51], "VIII. Kesimpulan", size_pt=11.0, bold=True, space_before=3.5, space_after=2.0, align=WD_ALIGN_PARAGRAPH.LEFT)
set_p(doc.paragraphs[52],
    "Pengelolaan donasi kemanusiaan oleh organisasi kemahasiswaan merupakan wujud pengamalan nilai kemanusiaan dan keadilan sosial Pancasila [3], [6]. Riset ini menyimpulkan bahwa niat filantropi mahasiswa wajib ditopang oleh kepatuhan yuridis penggalangan dana publik [8], [10] serta modernisasi sistem pencatatan keuangan yang transparan [1], [9]. Melalui integrasi etika integritas sivik dan kompetensi rekayasa sistem informasi, ormawa kampus mampu memitigasi kerentanan tata kelola dana sosial, memperkuat kepercayaan konstituen publik, serta berkontribusi nyata pada pencapaian institusi pendidikan tinggi yang akuntabel sesuai target SDGs 16 [14].",
    size_pt=9.5, space_before=0, space_after=0, line_spacing=1.08
)

# Page break after Page 4
doc.paragraphs[53].text = ""
doc.paragraphs[53].paragraph_format.space_before = Pt(0)
doc.paragraphs[53].paragraph_format.space_after = Pt(0)
doc.paragraphs[53].add_run().add_break(WD_BREAK.PAGE)

# ================= PAGE 5 =================
set_p(doc.paragraphs[54], "Daftar Pustaka", size_pt=11.0, bold=True, space_before=0, space_after=2.5, align=WD_ALIGN_PARAGRAPH.LEFT)

bib_entries = [
    "[1] Ikatan Akuntan Indonesia. (2019). Interpretasi Standar Akuntansi Keuangan 35: Penyajian Laporan Keuangan Entitas Berorientasi Nonlaba. Jakarta: Dewan Standar Akuntansi Keuangan IAI. https://www.iaiglobal.or.id",
    "[2] Indonesia Corruption Watch. (2024). Laporan Hasil Pemantauan Tren Penindakan Korupsi Tahun 2023. Jakarta: Indonesia Corruption Watch. https://antikorupsi.org",
    "[3] Kaelan, & Zubaidi, A. (2016). Pendidikan Kewarganegaraan untuk Perguruan Tinggi (Edisi Revisi). Yogyakarta: Penerbit Paradigma.",
    "[4] Kelompok 1 BS1TK-47-REG-03. (2026). Kuesioner Persepsi Akuntabilitas Donasi Ormawa Telkom University [Dataset]. Google Forms. https://docs.google.com/forms/d/19nQsQ-hoJmoLZ3SOveUISZh9KISPAstKVDzfqE3xvA0/viewform",
    "[5] Kementerian Pendidikan Tinggi, Sains, dan Teknologi. (2025). Peraturan Menteri Pendidikan Tinggi, Sains, dan Teknologi Nomor 39 Tahun 2025 tentang Penjaminan Mutu Pendidikan Tinggi. Jakarta: Kemendiktisaintek RI. https://peraturan.bpk.go.id",
    "[6] Kementerian Riset, Teknologi, dan Pendidikan Tinggi. (2016). Pendidikan Kewarganegaraan untuk Perguruan Tinggi. Jakarta: Ditjen Belmawa Kemenristekdikti RI. https://lldikti6.kemdikbud.go.id",
    "[7] Kementerian Riset, Teknologi, dan Pendidikan Tinggi, & Komisi Pemberantasan Korupsi. (2018). Pendidikan Antikorupsi untuk Perguruan Tinggi (Edisi Revisi). Jakarta: Ditjen Belmawa Kemenristekdikti RI. https://aclc.kpk.go.id",
    "[8] Kementerian Sosial Republik Indonesia. (2021). Peraturan Menteri Sosial Nomor 8 Tahun 2021 tentang Penyelenggaraan Pengumpulan Uang atau Barang. Jakarta: Kemensos RI. https://peraturan.bpk.go.id",
    "[9] Mardiasmo. (2018). Akuntansi Sektor Publik (Edisi Terbaru). Yogyakarta: Penerbit Andi.",
    "[10] Republik Indonesia. (1961). Undang-Undang Republik Indonesia Nomor 9 Tahun 1961 tentang Pengumpulan Uang atau Barang. Lembaran Negara RI Tahun 1961 Nomor 214. https://peraturan.bpk.go.id",
    "[11] Republik Indonesia. (2003). Undang-Undang Republik Indonesia Nomor 20 Tahun 2003 tentang Sistem Pendidikan Nasional. Lembaran Negara RI Tahun 2003 Nomor 78. https://peraturan.bpk.go.id",
    "[12] Republik Indonesia. (2023). Undang-Undang Republik Indonesia Nomor 1 Tahun 2023 tentang Kitab Undang-Undang Hukum Pidana. Lembaran Negara RI Tahun 2023 Nomor 1. https://peraturan.bpk.go.id",
    "[13] Telkom University. (2020). Peraturan Rektor Nomor PU.010/AKD27/WR1-BAA/2020 tentang Pedoman Umum Organisasi Mahasiswa Telkom University. Bandung: Telkom University.",
    "[14] United Nations General Assembly. (2015). Transforming our world: The 2030 Agenda for Sustainable Development (Resolution A/RES/70/1). New York: United Nations. https://sdgs.un.org"
]

for idx, entry in enumerate(bib_entries):
    p_idx = 55 + idx
    set_p(doc.paragraphs[p_idx], entry, size_pt=7.8, space_before=0, space_after=1.0, line_spacing=1.0)

set_p(doc.paragraphs[69], "Lampiran 1. Dokumentasi Wawancara Lapangan (Tersamar/Anonim)", size_pt=9.0, bold=True, space_before=3.0, space_after=1.5, align=WD_ALIGN_PARAGRAPH.LEFT)

# Remove any extra paragraphs after paragraph 69
while len(doc.paragraphs) > 70:
    p_last = doc.paragraphs[-1]
    p_last._p.getparent().remove(p_last._p)

if len(doc.paragraphs) == 71:
    p70 = doc.paragraphs[70]
    p70._p.getparent().remove(p70._p)

doc.save(out_path)
print("Saved revised docx with 29-word Ringkasan & validated Latar Belakang!")
