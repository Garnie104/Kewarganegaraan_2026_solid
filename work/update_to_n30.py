with open('work/build_perfected_fix.py', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Ringkasan
text = text.replace(
    "Riset mixed-methods pada 26 mahasiswa Telkom University membuktikan 92,3% responden menuntut saldo terbuka dan 76,9% resah rekening pribadi.",
    "Riset mixed-methods pada 30 mahasiswa Telkom University membuktikan 93,3% responden menuntut saldo terbuka dan 76,7% resah rekening pribadi."
)

# 2. Latar Belakang
text = text.replace(
    "bahwa 76,9% mahasiswa Telkom University mengkhawatirkan risiko percampuran kas bantuan pada rekening pribadi panitia dan 38,5% ragu berdonasi karena ketidakjelasan status rekening (Kelompok 1, 2026)",
    "bahwa 76,7% mahasiswa Telkom University mengkhawatirkan risiko percampuran kas bantuan pada rekening pribadi panitia dan 43,3% ragu berdonasi karena ketidakjelasan status rekening (Kelompok 1, 2026)"
)

# 3. Cara Pengambilan Data
text = text.replace(
    'bold_prefix="3. Kuesioner Daring (N = 26): "',
    'bold_prefix="3. Kuesioner Daring (N = 30): "'
)
text = text.replace(
    "Menjaring data primer dari 26 mahasiswa aktif Telkom University lintas lima fakultas (FTE 84,6%, FEB 3,8%, FIF 3,8%, FKB 3,8%, dan FIT 3,8%) via Google Forms (https://docs.google.com/forms/d/19nQsQ-hoJmoLZ3SOveUISZh9KISPAstKVDzfqE3xvA0/viewform) (Kelompok 1, 2026). Alasan pemilihan sampel: Sebanyak 26 responden dipilih secara purposive random sampling dengan kriteria mahasiswa aktif yang pernah berdonasi (26,9%) maupun calon donatur potensial (73,1%)",
    "Menjaring data primer dari 30 mahasiswa aktif Telkom University lintas lima fakultas (FTE 86,7%, FEB 3,3%, FIF 3,3%, FKB 3,3%, dan FIT 3,3%) via Google Forms (https://docs.google.com/forms/d/19nQsQ-hoJmoLZ3SOveUISZh9KISPAstKVDzfqE3xvA0/viewform) (Kelompok 1, 2026). Alasan pemilihan sampel: Sebanyak 30 responden dipilih secara purposive random sampling dengan kriteria mahasiswa aktif yang pernah berdonasi (26,7%) maupun calon donatur potensial (73,3%)"
)

# 4. Analisa Items
text = text.replace(
    "Survei membuktikan 50,0% responden berdonasi via QRIS dan 38,5% ragu menyumbang karena khawatir dana masuk ke rekening pribadi",
    "Survei membuktikan 46,7% responden berdonasi via QRIS dan 43,3% ragu menyumbang karena khawatir dana masuk ke rekening pribadi"
)
text = text.replace(
    "Sebanyak 42,3% responden mengonfirmasi transfer via Google Form, 11,5% via WhatsApp, dan 7,7% tanpa konfirmasi",
    "Sebanyak 36,7% responden mengonfirmasi transfer via Google Form, 10,0% via WhatsApp, dan 10,0% tanpa konfirmasi"
)
text = text.replace(
    "Sebanyak 84,6% responden menuntut unggahan bukti nota fisik (skor 4,42/5,00)",
    "Sebanyak 86,7% responden menuntut unggahan bukti nota fisik (skor 4,47/5,00)"
)
text = text.replace(
    "Sebanyak 92,3% responden menuntut pembaruan saldo berkala (skor 4,54/5,00), namun 73,1% tidak memantau LPJ akhir dan 11,5% mendapati LPJ terlambat",
    "Sebanyak 93,3% responden menuntut pembaruan saldo berkala (skor 4,53/5,00), namun 76,7% tidak memantau LPJ akhir dan 10,0% mendapati LPJ terlambat"
)
text = text.replace(
    "Survei mencatat 65,4% responden memprioritaskan pembaruan mutasi berkala (34,6%) dan portal spreadsheet/web publik (30,8%)",
    "Survei mencatat 70,0% responden memprioritaskan pembaruan mutasi berkala (40,0%) dan portal spreadsheet/web publik (30,0%)"
)

# 5. Gambar 1 & Tabel 1 Captions
text = text.replace(
    'Gambar 1. Diagram Persepsi Akuntabilitas dan Prioritas Solusi Transparansi Donasi Ormawa (Kelompok 1, 2026, N=26)',
    'Gambar 1. Diagram Persepsi Akuntabilitas dan Prioritas Solusi Transparansi Donasi Ormawa (Kelompok 1, 2026, N=30)'
)
text = text.replace(
    'Tabel 1. Matriks Data Survei Kuesioner & Triangulasi Wawancara Lapangan (2026, N=26)',
    'Tabel 1. Matriks Data Survei Kuesioner & Triangulasi Wawancara Lapangan (2026, N=30)'
)

# 6. Tabel 1 Data rows
text = text.replace(
    '["Kebutuhan update saldo berkala (real-time)", "92,3% (24/26)\\nSkor 4,54/5,00", "Publik menuntut keterbukaan mutasi kas rutin setiap 1–2 hari (34,6%) guna mencegah asimetri informasi (Mardiasmo, 2018)."]',
    '["Kebutuhan update saldo berkala (real-time)", "93,3% (28/30)\\nSkor 4,53/5,00", "Publik menuntut keterbukaan mutasi kas rutin setiap 1–2 hari (40,0%) guna mencegah asimetri informasi (Mardiasmo, 2018)."]'
)
text = text.replace(
    '["Kekhawatiran pemakaian rekening pribadi", "76,9% (20/26)\\nSkor 4,31/5,00", "38,5% ragu menyumbang karena risiko rekening pribadi (AR); Ormawa X memitigasinya melalui rekening resmi yayasan (UU No. 9/1961)."]',
    '["Kekhawatiran pemakaian rekening pribadi", "76,7% (23/30)\\nSkor 4,30/5,00", "43,3% ragu menyumbang karena risiko rekening pribadi (AR); Ormawa X memitigasinya melalui rekening resmi yayasan (UU No. 9/1961)."]'
)
text = text.replace(
    '["Kewajiban unggah bukti nota belanja fisik", "84,6% (22/26)\\nSkor 4,42/5,00", "Mengatasi ketiadaan nota pasar darurat, pengurus memprioritaskan pengadaan berfaktur resmi seperti unit internet satelit Starlink."]',
    '["Kewajiban unggah bukti nota belanja fisik", "86,7% (26/30)\\nSkor 4,47/5,00", "Mengatasi ketiadaan nota pasar darurat, pengurus memprioritaskan pengadaan berfaktur resmi seperti unit internet satelit Starlink."]'
)
text = text.replace(
    '["Pemantauan publikasi LPJ akhir ormawa", "73,1% abai /\\n11,5% terlambat", "Penurunan atensi pascabencana (AN) dan pembukuan Excel lokal menuntut transformasi ke portal open ledger sesuai standar ISAK 35 (IAI, 2019)."]',
    '["Pemantauan publikasi LPJ akhir ormawa", "76,7% abai /\\n10,0% terlambat", "Penurunan atensi pascabencana (AN) dan pembukuan Excel lokal menuntut transformasi ke portal open ledger sesuai standar ISAK 35 (IAI, 2019)."]'
)

# 7. Penilaian Kami & Rekomendasi
text = text.replace(
    "Berdasarkan sintesis survei kuesioner (N = 26) dan wawancara triangulasi",
    "Berdasarkan sintesis survei kuesioner (N = 30) dan wawancara triangulasi"
)
text = text.replace(
    "didukung 65,4% responden",
    "didukung 70,0% responden"
)
text = text.replace(
    "pilihan utama 34,6% responden",
    "pilihan utama 40,0% responden"
)
text = text.replace(
    "Keraguan donatur turun dari 38,5% menjadi <10%.",
    "Keraguan donatur turun dari 43,3% menjadi <10%."
)

with open('work/build_perfected_fix.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated build_perfected_fix.py successfully!")
# Append to update_to_n30.py
with open('work/build_media_essay.py', 'r', encoding='utf-8') as f:
    m_text = f.read()

m_text = m_text.replace(
    "terhadap 26 mahasiswa aktif lintas lima fakultas di Telkom University pada tahun 2026, ditemukan fakta yang patut menjadi cermin bersama. Sebanyak 92,3% responden (skor 4,54 dari 5,00) menuntut adanya pembaruan saldo donasi secara terbuka dan berkala tanpa harus menunggu kepanitiaan berakhir. Lebih jauh, 76,9% responden mengaku khawatir apabila uang sumbangan ditampung di rekening pribadi panitia karena rawan tercampur dengan dana personal, dan 84,6% menuntut panitia mengunggah bukti fisik kuitansi belanja logistik.",
    "terhadap 30 mahasiswa aktif lintas lima fakultas di Telkom University pada tahun 2026, ditemukan fakta yang patut menjadi cermin bersama. Sebanyak 93,3% responden (skor 4,53 dari 5,00) menuntut adanya pembaruan saldo donasi secara terbuka dan berkala tanpa harus menunggu kepanitiaan berakhir. Lebih jauh, 76,7% responden mengaku khawatir apabila uang sumbangan ditampung di rekening pribadi panitia karena rawan tercampur dengan dana personal, dan 86,7% menuntut panitia mengunggah bukti fisik kuitansi belanja logistik."
)

m_text = m_text.replace(
    "Sebanyak 38,5% mahasiswa yang ragu menyumbang menjadikan ketidakjelasan status rekening dan absennya laporan penggunaan dana sebagai alasan utama. Di sisi lain, terdapat paradoks menarik: meskipun 92,3% responden menuntut keterbukaan mutasi kas saat donasi berjalan, sebanyak 73,1% responden mengaku tidak lagi memantau laporan pertanggungjawaban (LPJ) akhir ketika bencana telah usai.",
    "Sebanyak 43,3% mahasiswa yang ragu menyumbang menjadikan ketidakjelasan status rekening dan absennya laporan penggunaan dana sebagai alasan utama. Di sisi lain, terdapat paradoks menarik: meskipun 93,3% responden menuntut keterbukaan mutasi kas saat donasi berjalan, sebanyak 76,7% responden mengaku tidak lagi memantau laporan pertanggungjawaban (LPJ) akhir ketika bencana telah usai."
)

m_text = m_text.replace(
    "(Survei Kelompok 1, 2026, N=26).",
    "(Survei Kelompok 1, 2026, N=30)."
)

m_text = m_text.replace(
    "didukung 65,4% responden",
    "didukung 70,0% responden"
)

m_text = m_text.replace(
    "pilihan utama 34,6% responden",
    "pilihan utama 40,0% responden"
)

with open('work/build_media_essay.py', 'w', encoding='utf-8') as f:
    f.write(m_text)

print("Updated build_media_essay.py successfully!")
