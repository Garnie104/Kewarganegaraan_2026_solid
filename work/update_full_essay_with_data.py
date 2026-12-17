import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc_path = 'dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx'
doc = docx.Document(doc_path)

# Margins: 0.80 top/bottom, 0.95 left/right
s = doc.sections[0]
s.top_margin = Inches(0.80)
s.bottom_margin = Inches(0.80)
s.left_margin = Inches(0.95)
s.right_margin = Inches(0.95)

# Page 1 (Cover):
doc.paragraphs[0].paragraph_format.space_before = Pt(6)
doc.paragraphs[0].paragraph_format.space_after = Pt(14)
doc.paragraphs[1].paragraph_format.space_before = Pt(0)
doc.paragraphs[1].paragraph_format.space_after = Pt(24)
doc.paragraphs[1].paragraph_format.line_spacing = 1.15
doc.paragraphs[3].paragraph_format.space_after = Pt(18)
doc.paragraphs[3].paragraph_format.line_spacing = 1.15
doc.paragraphs[4].paragraph_format.space_after = Pt(26)
doc.paragraphs[4].paragraph_format.line_spacing = 1.15
doc.paragraphs[5].paragraph_format.space_after = Pt(0)
doc.paragraphs[5].paragraph_format.line_spacing = 1.15

# ==========================================
# PAGE 2: Ringkasan, Latar Belakang, Cara Pengambilan Data
# ==========================================
# P07: I. Ringkasan
doc.paragraphs[7].paragraph_format.space_before = Pt(0)
doc.paragraphs[7].paragraph_format.space_after = Pt(3)

# P08: Ringkasan text dengan data riil 26 responden (menjawab komentar dosen #1)
doc.paragraphs[8].text = "Pengelolaan donasi ormawa rawan sengketa akibat pencatatan manual dan rekening pribadi. Survei terhadap 26 mahasiswa Telkom University mengungkap 92.3% responden menuntut keterbukaan saldo real-time dan 76.9% khawatir kas bercampur di rekening pribadi panitia. Berlandaskan etika Pancasila dan wawancara donatur, tulisan ini merumuskan sistem pencatatan digital terbuka demi mewujudkan akuntabilitas ormawa kampus yang bersih."
doc.paragraphs[8].paragraph_format.space_after = Pt(4.5)
doc.paragraphs[8].paragraph_format.line_spacing = 1.12

# P09: II. Latar Belakang Masalah
doc.paragraphs[9].paragraph_format.space_before = Pt(5)
doc.paragraphs[9].paragraph_format.space_after = Pt(3)

# P10, P11, P12: Latar Belakang text
doc.paragraphs[10].text = "Dalam aksi tanggap darurat bencana, organisasi mahasiswa (ormawa) kampus seperti himpunan dan unit pecinta alam kerap menghimpun dana sosial masyarakat melalui perbankan, dompet digital, maupun posko terbuka. Namun, penggalangan dana sukarela ini rentan mengalami kendala akuntabilitas apabila pencatatan mutasi kas masih manual sehingga publikasi laporan berlangsung lambat. Terkait hal tersebut, Mardiasmo (2018) menegaskan bahwa prinsip pertanggungjawaban dana publik mewajibkan adanya keterbukaan informasi keuangan agar donatur mengetahui aliran kas secara jelas dan terhindar dari prasangka."
doc.paragraphs[10].paragraph_format.space_before = Pt(0)
doc.paragraphs[10].paragraph_format.space_after = Pt(4)
doc.paragraphs[10].paragraph_format.line_spacing = 1.12

doc.paragraphs[11].text = "Topik ini kami pilih karena rekan kelompok kami aktif di bidang administrasi ormawa kegiatan alam terbuka Telkom University, sehingga kami memahami alur praktis di lapangan. Saat bencana, uang donasi sering ditampung di rekening pribadi bendahara demi kecepatan belanja darurat. Kebiasaan ini berisiko mencampurkan kas bantuan dengan saldo pribadi, pencatatan mutasi lambat, dan verifikasi transfer hanya mengandalkan tangkapan layar WhatsApp. Kajian tren korupsi ICW (2024) menunjukkan bahwa bantuan sosial sangat rawan diselewengkan apabila sistem pembukuannya tertutup."
doc.paragraphs[11].paragraph_format.space_before = Pt(0)
doc.paragraphs[11].paragraph_format.space_after = Pt(4)
doc.paragraphs[11].paragraph_format.line_spacing = 1.12

doc.paragraphs[12].text = "Tujuan penulisan ini ada tiga: (1) memetakan titik rawan tata kelola donasi pada ormawa kampus, (2) menganalisis akuntabilitas kas berlandaskan etika Sila Kedua dan Sila Kelima Pancasila, dan (3) merumuskan alternatif media pencatatan donasi digital yang terbuka bagi publik. Langkah ini mendukung gerakan integritas kampus serta target institusi yang transparan pada SDGs 16 (United Nations General Assembly [UNGA], 2015)."
doc.paragraphs[12].paragraph_format.space_before = Pt(0)
doc.paragraphs[12].paragraph_format.space_after = Pt(4.5)
doc.paragraphs[12].paragraph_format.line_spacing = 1.12

# P13: III. Cara Pengambilan Data
doc.paragraphs[13].paragraph_format.space_before = Pt(5)
doc.paragraphs[13].paragraph_format.space_after = Pt(3)

# P14: Pengantar
doc.paragraphs[14].text = "Kami memakai empat cara dalam pengambilan data penelitian yaitu:"
doc.paragraphs[14].paragraph_format.space_after = Pt(2.5)
doc.paragraphs[14].paragraph_format.line_spacing = 1.10

# P15 - P18: 4 Metode (dengan jumlah responden & narasumber riil - menjawab komentar dosen #3)
methods = [
    "1. Dokumentasi: Mengumpulkan poster donasi, arsip catatan kas, format LPJ ormawa, dan Peraturan Rektor No. PU.010/AKD27/WR1-BAA/2020 tentang Pedoman Ormawa (Telkom University, 2020).",
    "2. Kajian Pustaka: Mempelajari UU No. 9 Tahun 1961 (Republik Indonesia, 1961) jo. Permensos No. 8/2021, delik penggelapan KUHP (Republik Indonesia, 2023), standar ISAK 35 (IAI, 2019), serta etika antikorupsi (Kemenristekdikti & KPK, 2018).",
    "3. Kuesioner Daring (Google Form): Menjaring persepsi 26 responden mahasiswa aktif Telkom University (lintas FTE, FIF, FEB, FKB, FIT) guna memetakan perilaku dan harapan transparansi donasi.",
    "4. Wawancara Mendalam: Melakukan wawancara bersama mahasiswa donatur yang pernah menyumbang donasi bencana (Adjie Nursali, anggota ormawa Tel-U) dengan fokus pertanyaan:"
]
for p_idx, text in zip([15, 16, 17, 18], methods):
    p = doc.paragraphs[p_idx]
    p.text = text
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.10

# P19 - P23: 5 Pertanyaan Wawancara (1 baris tiap pertanyaan)
questions = [
    "a. Bagaimana alur teknis penerimaan donasi dan pemisahan rekening di ormawa?",
    "b. Apa kendala panitia menyusun laporan keuangan cepat saat bertugas di posko?",
    "c. Mengapa keterbukaan mutasi rutin penting bagi tingkat kepercayaan donatur?",
    "d. Bagaimana pengawasan internal ormawa agar kas terhindar dari selisih hitung?",
    "e. Sistem digital apa yang paling dibutuhkan agar pembukuan mudah diperiksa?"
]
for p_idx, q in zip([19, 20, 21, 22, 23], questions):
    p = doc.paragraphs[p_idx]
    p.text = q
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.10

# ==========================================
# PAGE 3: IV. Analisa, Tabel 1, Pancasila
# ==========================================
# P25: IV. Analisa
doc.paragraphs[25].paragraph_format.space_before = Pt(0)
doc.paragraphs[25].paragraph_format.space_after = Pt(2.5)

# P26: A. Identifikasi Masalah Awal & Kerangka Data Lapangan
doc.paragraphs[26].paragraph_format.space_before = Pt(1.5)
doc.paragraphs[26].paragraph_format.space_after = Pt(2)

# P27 - P31: Crisp points terintegrasi data survei 26 responden & wawancara Adjie Nursali
crisp_p27_31 = [
    "1. Analisis Saluran & Rekening: Survei mencatat 50% donatur memakai QRIS/e-wallet dan 38.5% ragu menyumbang karena takut dana masuk ke rekening pribadi panitia. Wawancara bersama donatur (Adjie Nursali) mengonfirmasi bahwa rekening pribadi panitia sempat memicu keraguan awal, meski transfer tetap dilakukan atas dasar empati kemanusiaan.",
    "2. Analisis Verifikasi Kas: Sebanyak 42.3% responden mengonfirmasi via form dan 11.5% via WhatsApp. Wawancara mengungkap alur verifikasi masih sangat longgar karena bukti transfer sering dibiarkan tanpa wadah rekapitulasi terpusat, sehingga rentan memicu selisih kas dan salah hitung.",
    "3. Analisis Belanja Lapangan: Sebanyak 84.6% responden menegaskan panitia wajib mengunggah foto nota belanja logistik. Berdasarkan penuturan donatur, ketiadaan foto nota di media sosial membuat penyumbang tidak dapat memastikan apakah dana benar-benar dibelanjakan sesuai peruntukan.",
    "4. Analisis Persepsi Publik: Sebanyak 92.3% donatur menuntut pembaruan mutasi saldo berkala secara terbuka tanpa menunggu kepanitiaan berakhir. Sebanyak 73.1% mahasiswa tidak mengikuti rilis LPJ, membuktikan publikasi laporan akhir ormawa selama ini belum menjangkau publik secara transparan.",
    "5. Kajian Regulasi: Mengacu standar pembukuan nonlaba ISAK 35 (IAI, 2019) dan laporan ICW (2024), ketiadaan sistem catatan terbuka memudahkan timbulnya kerancuan kas dan potensi penyalahgunaan dana bantuan publik."
]
for idx, new_text in zip(range(27, 32), crisp_p27_31):
    p = doc.paragraphs[idx]
    p.text = new_text
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.08

# P32: Tabel 1 Caption
doc.paragraphs[32].text = "Tabel 1. Data Survei Persepsi Akuntabilitas Donasi Ormawa Telkom University (2026, N=26)"
doc.paragraphs[32].paragraph_format.space_before = Pt(3)
doc.paragraphs[32].paragraph_format.space_after = Pt(2)

# Table 1 content: Masukkan data riil 26 responden
table = doc.tables[0]
table_data = [
    ["Pernyataan Survei Donatur", "% Responden Setuju", "Keterangan & Analisis"],
    ["Donatur butuh update saldo terbuka (real-time)", "92.3%", "24 dari 26 responden (skor 4.54/5.00) menuntut mutasi saldo terbuka berkala."],
    ["Khawatir donasi masuk ke rekening pribadi panitia", "76.9%", "20 dari 26 responden (skor 4.31/5.00) resah atas risiko percampuran kas."],
    ["Panitia wajib unggah foto nota belanja logistik", "84.6%", "22 dari 26 responden (skor 4.42/5.00) menuntut bukti kuitansi fisik belanja."],
    ["Pengamatan terhadap rilis LPJ donasi ormawa", "73.1% / 11.5%", "73.1% tidak memantau info LPJ; 11.5% mendapati rilis LPJ sangat terlambat."]
]

for r_idx, row in enumerate(table.rows):
    for c_idx, cell in enumerate(row.cells):
        cell.text = table_data[r_idx][c_idx]
        for p in cell.paragraphs:
            p.paragraph_format.space_before = Pt(0.5)
            p.paragraph_format.space_after = Pt(1.0)
            p.paragraph_format.line_spacing = 1.02
            for run in p.runs:
                run.font.size = Pt(9.0)

# P33: B. Analisis dengan Nilai Pancasila
doc.paragraphs[33].paragraph_format.space_before = Pt(3.5)
doc.paragraphs[33].paragraph_format.space_after = Pt(2)

# P34: Pengantar Pancasila
doc.paragraphs[34].text = "Pancasila adalah pedoman moral dan ideologi bangsa yang menuntun integritas berorganisasi (Kaelan & Zubaidi, 2016; Kemenristekdikti, 2016). Setiap rupiah donasi memuat amanah kemanusiaan yang wajib dipertanggungjawabkan secara jujur di hadapan Tuhan dan sesama."
doc.paragraphs[34].paragraph_format.space_after = Pt(2.5)
doc.paragraphs[34].paragraph_format.line_spacing = 1.08

# P35: Sila kedua intro
doc.paragraphs[35].text = "Sila kedua. Sila “Kemanusiaan yang Adil dan Beradab” menuntut kita menjunjung integritas moral (Kemenristekdikti, 2016) serta menjaga amanah publik (Kemenristekdikti & KPK, 2018). Dalam pengelolaan donasi, sila ini diterapkan lewat empat sikap:"
doc.paragraphs[35].paragraph_format.space_before = Pt(1.5)
doc.paragraphs[35].paragraph_format.space_after = Pt(1.5)

# P36 - P39: Poin Sila kedua
crisp_sila2 = [
    "1. Menjaga niat tulus: Donatur menyumbang didasari empati menolong korban, sehingga panitia pantang memakai uang bantuan demi kebutuhan pribadi sekecil apa pun.",
    "2. Menghargai donatur: Sebagaimana ditegaskan narasumber donatur, keterbukaan nota dan mutasi kas adalah wujud adab menghormati kebaikan para donatur.",
    "3. Menolak percampuran dana: Pengurus ormawa wajib menahan diri dari godaan menampung kas donasi di rekening pribadi demi menjaga kesucian amanah.",
    "4. Tanggung jawab penuh: Menyalurkan bantuan tepat sasaran membuktikan kejujuran ormawa dalam memegang amanah kemanusiaan di hadapan masyarakat."
]
for idx, new_text in zip(range(36, 40), crisp_sila2):
    p = doc.paragraphs[idx]
    p.text = new_text
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1.5)
    p.paragraph_format.line_spacing = 1.06

# P40: Sila kelima intro
doc.paragraphs[40].text = "Sila kelima. Sila “Keadilan Sosial bagi Seluruh Rakyat Indonesia” menuntut keadilan, kepatutan, dan transparansi dalam tiga hal:"
doc.paragraphs[40].paragraph_format.space_before = Pt(2)
doc.paragraphs[40].paragraph_format.space_after = Pt(1.5)

# P41 - P43: Poin Sila kelima
crisp_sila5 = [
    "1. Memastikan hak korban bencana: Bantuan wajib sampai utuh kepada korban bencana di lapangan tanpa potongan liar atau manipulasi kas.",
    "2. Keadilan informasi donatur: Donatur berhak mengetahui secara pasti dan transparan alur penyaluran dana yang telah mereka titipkan.",
    "3. Menjaga marwah ormawa: Tata kelola kas yang tertib membuktikan komitmen integritas generasi muda kampus memegang amanah."
]
for idx, new_text in zip(range(41, 44), crisp_sila5):
    p = doc.paragraphs[idx]
    p.text = new_text
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1.5)
    p.paragraph_format.line_spacing = 1.06

# Ensure P44 has page_break_before = True
doc.paragraphs[44].paragraph_format.page_break_before = True

# ==========================================
# PAGE 4: Dasar Hukum, Penilaian, Rekomendasi, Kesimpulan
# ==========================================
for h_idx in [44, 46, 48, 50]:
    doc.paragraphs[h_idx].paragraph_format.space_before = Pt(7)
    doc.paragraphs[h_idx].paragraph_format.space_after = Pt(3.5)

for p_idx in [45, 47, 49, 51]:
    doc.paragraphs[p_idx].paragraph_format.space_after = Pt(6)
    doc.paragraphs[p_idx].paragraph_format.line_spacing = 1.14

# Update P49 (Rekomendasi) dengan persentase solusi survei riil
doc.paragraphs[49].text = "(1) Menyediakan media pencatatan kas donasi terbuka (open ledger publik berbasis digital, seperti Google Sheets terintegrasi atau portal informasi ringkas yang dipilih oleh 30.8% responden) agar mutasi saldo dan bukti nota dapat dipantau donatur kapan saja secara transparan. (2) Menerapkan aturan wajib rekening khusus donasi atas nama lembaga (didukung 19.2% responden) serta standar laporan nirlaba ISAK 35 (IAI, 2019) guna melarang pemakaian rekening pribadi panitia. (3) Menjalankan publikasi berkala rekap saldo dan foto nota belanja setiap 1–2 hari sekali di media sosial (solusi yang paling diharapkan oleh 34.6% responden). (4) Merilis LPJ ringkas maksimal 7 hari setelah penyaluran donasi selesai sebagai wujud pertanggungjawaban publik yang nyata."

# ==========================================
# PAGE 5: DAFTAR PUSTAKA
# ==========================================
doc.paragraphs[53].paragraph_format.space_after = Pt(7)
for i in range(54, 67):
    doc.paragraphs[i].paragraph_format.space_after = Pt(5)
    doc.paragraphs[i].paragraph_format.line_spacing = 1.12

doc.save(doc_path)
print("Updated doc with real survey (N=26) & interview data!")

