import docx
from docx.shared import Inches, Pt

doc_path = 'dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx'
doc = docx.Document(doc_path)

# Margins
s = doc.sections[0]
s.top_margin = Inches(0.80)
s.bottom_margin = Inches(0.80)
s.left_margin = Inches(0.95)
s.right_margin = Inches(0.95)

# Page 2: Keep current clean layout
# Page break before P25 (IV. Analisa)
doc.paragraphs[25].paragraph_format.page_break_before = True

# ==========================================
# PAGE 3: Tighten slightly so Sila 5 finishes on Page 3
# ==========================================
doc.paragraphs[25].paragraph_format.space_before = Pt(0)
doc.paragraphs[25].paragraph_format.space_after = Pt(2)

doc.paragraphs[26].paragraph_format.space_before = Pt(1)
doc.paragraphs[26].paragraph_format.space_after = Pt(1.5)

crisp_p27_31 = [
    "1. Analisis Saluran & Rekening: Survei mencatat 50% donatur memakai QRIS/e-wallet dan 38.5% ragu karena takut kas masuk ke rekening pribadi panitia. Donatur (Adjie Nursali) mengonfirmasi rekening pribadi sempat memicu keraguan awal, meski transfer tetap dilakukan atas dasar empati menolong.",
    "2. Analisis Verifikasi Kas: Sebanyak 42.3% donatur mengonfirmasi via form dan 11.5% via WhatsApp. Wawancara mengungkap bukti transfer sering diabaikan tanpa wadah rekapitulasi terpusat, sehingga rentan memicu selisih kas dan salah hitung.",
    "3. Analisis Belanja Lapangan: Sebanyak 84.6% responden menegaskan panitia wajib mengunggah nota belanja. Ketiadaan foto nota di media sosial membuat donatur tidak mengetahui realisasi riil penggunaan dana bantuan.",
    "4. Analisis Persepsi Publik: Sebanyak 92.3% donatur menuntut pembaruan saldo terbuka berkala. Sebanyak 73.1% mahasiswa tidak memantau rilis LPJ, menandakan publikasi ormawa selama ini belum menjangkau publik secara transparan.",
    "5. Kajian Regulasi: Mengacu standar ISAK 35 (IAI, 2019) dan laporan ICW (2024), ketiadaan catatan terbuka memudahkan terjadinya kerancuan kas dan potensi penyalahgunaan dana bantuan publik."
]

for idx, new_text in zip(range(27, 32), crisp_p27_31):
    p = doc.paragraphs[idx]
    p.text = new_text
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1.2)
    p.paragraph_format.line_spacing = 1.04

# P32: Tabel 1 Caption
doc.paragraphs[32].text = "Tabel 1. Data Survei Persepsi Akuntabilitas Donasi Ormawa Telkom University (2026, N=26)"
doc.paragraphs[32].paragraph_format.space_before = Pt(2)
doc.paragraphs[32].paragraph_format.space_after = Pt(1)

# Table 1 content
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
            p.paragraph_format.space_after = Pt(0.5)
            p.paragraph_format.line_spacing = 1.0
            for run in p.runs:
                run.font.size = Pt(8.5)

# P33: B. Analisis dengan Nilai Pancasila
doc.paragraphs[33].paragraph_format.space_before = Pt(2)
doc.paragraphs[33].paragraph_format.space_after = Pt(1)

# P34: Pengantar Pancasila
doc.paragraphs[34].text = "Pancasila adalah kompas moral bangsa yang menuntun integritas berorganisasi (Kaelan & Zubaidi, 2016; Kemenristekdikti, 2016). Setiap rupiah donasi memuat amanah kemanusiaan yang wajib dipertanggungjawabkan secara jujur di hadapan Tuhan dan sesama."
doc.paragraphs[34].paragraph_format.space_after = Pt(1.5)
doc.paragraphs[34].paragraph_format.line_spacing = 1.04

# P35: Sila kedua intro
doc.paragraphs[35].text = "Sila kedua. Sila “Kemanusiaan yang Adil dan Beradab” menuntut kita menjunjung integritas moral (Kemenristekdikti, 2016) serta menjaga amanah publik (Kemenristekdikti & KPK, 2018). Dalam pengelolaan donasi, sila ini diterapkan lewat empat sikap:"
doc.paragraphs[35].paragraph_format.space_before = Pt(1)
doc.paragraphs[35].paragraph_format.space_after = Pt(1)

crisp_sila2 = [
    "1. Menjaga niat tulus: Donatur menyumbang didasari empati menolong korban, sehingga panitia pantang memakai kas bantuan demi urusan pribadi.",
    "2. Menghargai donatur: Keterbukaan nota belanja dan mutasi kas adalah wujud adab menghormati kebaikan para penyumbang.",
    "3. Menolak percampuran dana: Pengurus ormawa wajib menahan diri dari godaan menampung kas bantuan di rekening pribadi.",
    "4. Tanggung jawab penuh: Menyalurkan bantuan tepat sasaran membuktikan kejujuran ormawa memegang amanah kemanusiaan."
]
for idx, new_text in zip(range(36, 40), crisp_sila2):
    p = doc.paragraphs[idx]
    p.text = new_text
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.04

# P40: Sila kelima intro
doc.paragraphs[40].text = "Sila kelima. Sila “Keadilan Sosial bagi Seluruh Rakyat Indonesia” menuntut keadilan, kepatutan, dan transparansi dalam tiga hal:"
doc.paragraphs[40].paragraph_format.space_before = Pt(1)
doc.paragraphs[40].paragraph_format.space_after = Pt(1)

crisp_sila5 = [
    "1. Hak korban bencana: Bantuan wajib sampai utuh kepada korban bencana di lapangan tanpa potongan liar atau manipulasi.",
    "2. Keadilan informasi: Donatur berhak mengetahui secara pasti dan transparan alur penyaluran dana yang telah mereka titipkan.",
    "3. Marwah ormawa: Tata kelola kas yang tertib membuktikan komitmen integritas generasi muda kampus memegang amanah."
]
for idx, new_text in zip(range(41, 44), crisp_sila5):
    p = doc.paragraphs[idx]
    p.text = new_text
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.04

# ==========================================
# PAGE 4: V. Dasar Hukum, VI, VII, VIII
# ==========================================
doc.paragraphs[44].paragraph_format.page_break_before = True
for h_idx in [44, 46, 48, 50]:
    doc.paragraphs[h_idx].paragraph_format.space_before = Pt(7)
    doc.paragraphs[h_idx].paragraph_format.space_after = Pt(3.5)

for p_idx in [45, 47, 49, 51]:
    doc.paragraphs[p_idx].paragraph_format.space_after = Pt(6)
    doc.paragraphs[p_idx].paragraph_format.line_spacing = 1.14

# ==========================================
# PAGE 5: DAFTAR PUSTAKA
# ==========================================
doc.paragraphs[53].paragraph_format.page_break_before = True
doc.paragraphs[53].paragraph_format.space_after = Pt(7)
for i in range(54, 67):
    doc.paragraphs[i].paragraph_format.space_after = Pt(5)
    doc.paragraphs[i].paragraph_format.line_spacing = 1.12

# ==========================================
# PAGE 6: POSTER (P67 has internal page break, so page_break_before = False)
# ==========================================
doc.paragraphs[67].paragraph_format.page_break_before = False

doc.save(doc_path)
print("Saved perfect 6 pages layout!")

