import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def add_p(doc, text, size_pt=11.0, bold=False, italic=False, space_before=0, space_after=6.0, line_spacing=1.15, first_indent=0.30, align=WD_ALIGN_PARAGRAPH.JUSTIFY, keep_with_next=False):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    p.paragraph_format.first_line_indent = Inches(first_indent)
    p.paragraph_format.keep_with_next = keep_with_next
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size_pt)
    r.font.bold = bold
    r.font.italic = italic
    return p

def build_media_essay():
    doc = docx.Document()
    s = doc.sections[0]
    s.page_width = Inches(8.27)
    s.page_height = Inches(11.69)
    s.top_margin = Inches(0.80)
    s.bottom_margin = Inches(0.80)
    s.left_margin = Inches(0.95)
    s.right_margin = Inches(0.95)

    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(11)
    style.font.color.rgb = RGBColor(0, 0, 0)

    # Header Rubrik Media Massa / Artikel Ilmiah Populer
    add_p(doc, "OPINI / ESAI ILMIAH POPULER MEDIA MASSA", size_pt=10.0, bold=True, space_after=2.0, first_indent=0, align=WD_ALIGN_PARAGRAPH.CENTER, keep_with_next=True)
    add_p(doc, "Menambal Celah Rekening Pribadi: Mengapa Donasi Kemanusiaan Mahasiswa Butuh Open Ledger Digital?", size_pt=13.5, bold=True, space_after=4.0, line_spacing=1.15, first_indent=0, align=WD_ALIGN_PARAGRAPH.CENTER, keep_with_next=True)
    add_p(doc, "Oleh: Kelompok 1 — Mahasiswa S1 Teknik Komputer, Fakultas Teknik Elektro, Telkom University\n(Rahmad Hamdi Siregar, Muhammad Al Qarnie, Daffa Hermansyah, Muhammad Azhar Ismail, Ahmad Ghazali El-Faruqi Hsb, Farrel Erza Farandi)", size_pt=9.5, italic=True, space_after=10.0, line_spacing=1.1, first_indent=0, align=WD_ALIGN_PARAGRAPH.CENTER)

    # Lead / Pembuka Jurnalistik Populer
    add_p(
        doc,
        "Setiap kali bencana alam melanda pelosok negeri, solidaritas mahasiswa Indonesia selalu bergerak paling depan. Dalam hitungan jam, poster penggalangan dana darurat bertebaran di linimasa media sosial kampus lengkap dengan kode QRIS dan nomor rekening penampung. Namun, di balik niat tulus menghimpun bantuan bagi penyintas bencana, tersimpan satu titik rawan tata kelola yang kerap luput dari perhatian: kebiasaan menampung dana publik di rekening pribadi pengurus dan pencatatan mutasi kas yang masih mengandalkan lembar kerja (spreadsheet) manual yang tertutup.",
        size_pt=11.0, space_after=5.0, line_spacing=1.15, first_indent=0.30
    )
    add_p(
        doc,
        "Dalam kacamata akuntansi sektor publik sebagaimana ditegaskan Mardiasmo (2018), setiap rupiah dana yang dihimpun dari masyarakat mengemban mandat akuntabilitas publik. Ketika aliran kas masuk dan keluar hanya diketahui oleh segelintir panitia tanpa pembaruan terbuka, muncul fenomena asimetri informasi. Laporan Indonesia Corruption Watch (ICW, 2024) pun mengingatkan bahwa dana filantropi dan bantuan sosial sangat rentan terhadap penyimpangan apabila dikelola tanpa sistem pengawasan yang transparan.",
        size_pt=11.0, space_after=6.0, line_spacing=1.15, first_indent=0.30
    )

    # Subjudul 1
    add_p(doc, "Potret Kepercayaan Donatur Kampus: Antara Empati dan Keraguan (Survei N = 30)", size_pt=11.5, bold=True, space_before=4.0, space_after=3.0, first_indent=0, align=WD_ALIGN_PARAGRAPH.LEFT, keep_with_next=True)
    add_p(
        doc,
        "Seberapa besar sesungguhnya keresahan mahasiswa terhadap transparansi donasi organisasi kemahasiswaan (ormawa)? Melalui riset metode kombinasi (mixed-methods) yang kami lakukan terhadap 30 mahasiswa aktif lintas lima fakultas di Telkom University (FTE 86,7%, FEB 3,3%, FIF 3,3%, FKB 3,3%, dan FIT 3,3%) pada tahun 2026, ditemukan fakta yang patut menjadi cermin bersama. Sebanyak 93,3% responden (28 dari 30 mahasiswa, dengan skor rata-rata 4,53 dari 5,00) menuntut adanya pembaruan saldo donasi secara terbuka dan berkala tanpa harus menunggu kepanitiaan berakhir. Lebih jauh, 76,7% responden (skor 4,30/5,00) mengaku khawatir apabila uang sumbangan ditampung di rekening pribadi panitia karena rawan tercampur dengan dana personal, dan 86,7% responden (skor 4,47/5,00) menuntut panitia mengunggah bukti fisik kuitansi belanja logistik.",
        size_pt=11.0, space_after=5.0, line_spacing=1.15, first_indent=0.30
    )
    add_p(
        doc,
        "Temuan survei tersebut beresonansi kuat dengan hasil wawancara mendalam kami bersama donatur aktif (inisial AN), calon donatur kritis (inisial AR), serta masukan terbuka responden kuesioner. Sebanyak 43,3% mahasiswa menjadikan ketakutan uang donasi masuk ke rekening pribadi atau kekhawatiran terhadap modus penipuan pihak ketiga sebagai alasan utama ragu menyumbang. Di sisi lain, terdapat paradoks menarik: meskipun 93,3% responden menuntut keterbukaan mutasi kas saat donasi berjalan, sebanyak 76,7% responden mengaku tidak lagi memantau laporan pertanggungjawaban (LPJ) akhir ketika bencana telah usai. Sebagaimana ditegaskan oleh salah satu responden yang pernah menjadi pembuka open donasi, pembaruan rutin di media sosial adalah kewajiban moral pengelola saat aksi berlangsung, bukan sekadar dokumen LPJ tebal yang diunggah berbulan-bulan kemudian.",
        size_pt=11.0, space_after=6.0, line_spacing=1.15, first_indent=0.30
    )

    if os.path.exists("work/diagram_survei_ormawa.png"):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(2)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.paragraph_format.keep_with_next = True
        p_img.add_run().add_picture("work/diagram_survei_ormawa.png", width=Inches(5.9))
        add_p(doc, "Ilustrasi Data: Persepsi Akuntabilitas dan Prioritas Solusi Transparansi Donasi Mahasiswa Telkom University (Survei Kelompok 1, 2026, N=30).", size_pt=9.0, italic=True, space_after=6.0, first_indent=0, align=WD_ALIGN_PARAGRAPH.CENTER)

    # Subjudul 2
    add_p(doc, "Realitas Komando SAR di Lapangan dan Praktik Baik Pengadaan Starlink", size_pt=11.5, bold=True, space_before=4.0, space_after=3.0, first_indent=0, align=WD_ALIGN_PARAGRAPH.LEFT, keep_with_next=True)
    add_p(
        doc,
        "Apakah keterlambatan laporan donasi mahasiswa selalu berarti ada niat korupsi? Wawancara triangulasi kami bersama Bendahara dan Sekretaris salah satu organisasi mahasiswa pecinta alam (Ormawa X) di Telkom University menyingkap kendala struktural yang jarang dipahami publik. Dalam operasi tanggap darurat bencana, personel lapangan bekerja di bawah sistem komando Search and Rescue (SAR)—mulai dari Search Mission Coordinator (SMC), On-Scene Commander (OSC), hingga Search and Rescue Unit (SRU). Ketika fokus seluruh anggota tersedot pada evakuasi korban di medan krisis, verifikasi bukti transfer donatur (di mana 46,7% donatur memakai QRIS, 36,7% mengonfirmasi via Google Form, 10,0% via WhatsApp, dan 10,0% tanpa konfirmasi) melalui rekening koran manual dan pencatatan pada file Excel lokal menjadi terhambat.",
        size_pt=11.0, space_after=5.0, line_spacing=1.15, first_indent=0.30
    )
    add_p(
        doc,
        "Kendati demikian, studi kasus pada Ormawa X juga memperlihatkan praktik integritas yang patut dicontoh oleh ormawa lain. Pertama, alih-alih memakai rekening pribadi mahasiswa, Ormawa X menghimpun dana melalui rekening resmi yayasan kelembagaan mitra yang berbadan hukum dan patuh pada UU No. 9 Tahun 1961 jo. Permensos No. 8 Tahun 2021. Kedua, untuk mengatasi sulitnya memperoleh kuitansi resmi saat berbelanja di pasar darurat bencana, pengurus memprioritaskan pengadaan bantuan berteknologi tinggi dari kota asal yang memiliki faktur resmi dan terverifikasi—seperti pengadaan perangkat internet satelit Starlink guna memulihkan akses komunikasi darurat di wilayah bencana Sumatra.",
        size_pt=11.0, space_after=6.0, line_spacing=1.15, first_indent=0.30
    )

    # Subjudul 3
    add_p(doc, "Kompas Etika Pancasila, Jerat Hukum KUHP Baru, dan Solusi Open Ledger", size_pt=11.5, bold=True, space_before=4.0, space_after=3.0, first_indent=0, align=WD_ALIGN_PARAGRAPH.LEFT, keep_with_next=True)
    add_p(
        doc,
        "Dalam perspektif Pendidikan Kewarganegaraan (Kaelan & Zubaidi, 2016; Kemenristekdikti & KPK, 2018), pengelolaan dana kemanusiaan adalah ujian nyata atas integritas sivik (civic integrity) mahasiswa. Sila Kedua Pancasila (Kemanusiaan yang Adil dan Beradab) menuntut agar empati kepada korban bencana tidak dinodai oleh percampuran dana publik dengan kas pribadi pengurus. Sementara itu, Sila Kelima (Keadilan Sosial bagi Seluruh Rakyat Indonesia) mengamanatkan keadilan informasi bagi donatur sesuai standar pelaporan entitas nonlaba ISAK 35 (Ikatan Akuntan Indonesia, 2019). Secara yuridis, mahasiswa juga perlu menyadari bahwa penyimpangan dana organisasi dapat dijerat delik penggelapan dalam jabatan berdasarkan Pasal 486–488 KUHP Baru (UU No. 1 Tahun 2023) serta sanksi akademik Peraturan Rektor Telkom University No. PU.010/AKD27/WR1-BAA/2020.",
        size_pt=11.0, space_after=5.0, line_spacing=1.15, first_indent=0.30
    )
    add_p(
        doc,
        "Agar semangat kemanusiaan mahasiswa tidak tersandera oleh kerumitan administrasi manual, kami merekomendasikan empat langkah transformasi digital dan kelembagaan di kampus: (1) membangun papan kas digital terbuka (open ledger publik berbasis web mandiri atau spreadsheet daring, yang didukung 70,0% responden bersama pembaruan berkala) agar mutasi saldo dapat diaudit publik setiap saat; (2) menerbitkan SOP perizinan kilat (fast-track disaster permission) 1×24 jam di tingkat kampus yang melarang tegas penggunaan rekening pribadi panitia (didukung 16,7% responden); (3) mewajibkan publikasi ringkasan mutasi saldo setiap 1–2 hari di media sosial disertai bukti nota berpenanda waktu (pilihan utama 40,0% responden); serta (4) mengunggah LPJ ringkas maksimal tujuh hari pascapenutupan donasi (13,3% responden). Melalui perpaduan etika Pancasila dan inovasi teknologi informasi, gerakan mahasiswa tidak hanya sigap membasuh luka bencana, tetapi juga menjadi teladan tata kelola kelembagaan yang bersih dan akuntabel selaras dengan cita-cita SDGs 16.",
        size_pt=11.0, space_after=8.0, line_spacing=1.15, first_indent=0.30
    )

    add_p(doc, "Bahan Bacaan Utama:", size_pt=9.5, bold=True, space_before=4.0, space_after=2.0, first_indent=0, align=WD_ALIGN_PARAGRAPH.LEFT, keep_with_next=True)
    refs = (
        "• Ikatan Akuntan Indonesia. (2019). ISAK 35: Penyajian Laporan Keuangan Entitas Berorientasi Nonlaba.\n"
        "• Indonesia Corruption Watch. (2024). Laporan Hasil Pemantauan Tren Penindakan Korupsi Tahun 2023.\n"
        "• Kelompok 1. (2026). Kuesioner Persepsi Akuntabilitas Donasi Ormawa Telkom University (N = 30) [Dataset]. Google Forms.\n"
        "• Kemenristekdikti, & Komisi Pemberantasan Korupsi. (2018). Pendidikan Antikorupsi untuk Perguruan Tinggi.\n"
        "• Mardiasmo. (2018). Akuntansi Sektor Publik. Yogyakarta: Penerbit Andi.\n"
        "• Republik Indonesia. (1961). UU No. 9 Tahun 1961 tentang Pengumpulan Uang atau Barang & UU No. 1 Tahun 2023 tentang KUHP (Pasal 486–488)."
    )
    add_p(doc, refs, size_pt=9.0, space_after=0, line_spacing=1.15, first_indent=0, align=WD_ALIGN_PARAGRAPH.LEFT)

    out_docx = r"dokumen fix\Esai_Media_Massa_Transparansi_Donasi_Ormawa_Kelompok 1.docx"
    doc.save(out_docx)
    print("Saved updated N=30 media essay DOCX:", out_docx)

if __name__ == "__main__":
    build_media_essay()
