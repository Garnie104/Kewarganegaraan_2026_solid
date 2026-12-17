import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def apply_revisions():
    doc_path = 'dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx'
    doc = docx.Document(doc_path)

    # 1. Page 2: Latar Belakang Paragraf 2 (P11)
    # Update citations to ICW (2024) and kasus penyelewengan dana bencana
    p11 = doc.paragraphs[11]
    old_p11 = "Menurut temuan ICW (2023) dan KPK (2022), penyimpangan dana bantuan sosial merupakan pelanggaran integritas berat yang mencederai rasa keadilan masyarakat."
    new_p11 = "Menurut laporan tren pemantauan ICW (2024) serta fakta penindakan hukum pada kasus penyalahgunaan dana bencana, penyimpangan dana sosial merupakan pelanggaran integritas berat yang mencederai rasa keadilan masyarakat."
    if old_p11 in p11.text:
        p11.text = p11.text.replace(old_p11, new_p11)
        for r in p11.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)
        print("Updated P11 text!")

    # 2. Page 2: Cara Pengambilan Data - Kajian Pustaka (P16)
    p16 = doc.paragraphs[16]
    p16.clear()
    p16.paragraph_format.first_line_indent = Inches(0.4)
    p16.paragraph_format.space_before = Pt(1)
    p16.paragraph_format.space_after = Pt(1)
    p16.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r1 = p16.add_run("2. Kajian Pustaka: ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(11)
    r1.font.bold = True
    r2 = p16.add_run(
        "UU No. 9 Tahun 1961 tentang PUB jo. Permensos No. 8 Tahun 2021/2024, Pasal 486–488 KUHP (UU No. 1 Tahun 2023), standar pelaporan nirlaba ISAK 35 (IAI, 2019), panduan antikorupsi (KPK, 2018), dan etika Pancasila (Kaelan & Zubaidi, 2016)."
    )
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(11)
    print("Updated P16 Kajian Pustaka!")

    # 3. Page 3: Pancasila citations (P34 & P35)
    p34 = doc.paragraphs[34]
    if "Kaelan, 2018" in p34.text:
        p34.text = p34.text.replace("Kaelan, 2018", "Kaelan & Zubaidi, 2016")
        for r in p34.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
        print("Updated P34 citation!")

    p35 = doc.paragraphs[35]
    if "KPK, 2020" in p35.text:
        p35.text = p35.text.replace("KPK, 2020", "Kemenristekdikti & KPK, 2018")
        for r in p35.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
        print("Updated P35 citation!")

    # 4. Page 4: Dasar Hukum (P46)
    p46 = doc.paragraphs[46]
    p46.clear()
    p46.paragraph_format.space_before = Pt(0)
    p46.paragraph_format.space_after = Pt(2.5)
    p46.paragraph_format.first_line_indent = Inches(0.4)
    r = p46.add_run(
        "Undang-Undang No. 9 Tahun 1961 tentang Pengumpulan Uang atau Barang (PUB) jo. Permensos No. 8 Tahun 2021/2024 mengatur kewajiban perizinan dan pertanggungjawaban donasi publik. Terhadap pengelolaan dana sumbangan oleh entitas ormawa, delik penggelapan dalam jabatan diancam pidana melalui Pasal 486–488 KUHP (UU No. 1 Tahun 2023). Peraturan Rektor Telkom University PU.010 tentang Pedoman Umum Ormawa mewajibkan asas akuntabilitas dan audit LPJ kegiatan. UUD 1945 Pasal 31 ayat (3) dan UU Sisdiknas No. 20 Tahun 2003 mewajibkan pendidikan berakhlak mulia, diperkuat Permendiktisaintek No. 39 Tahun 2025 tentang penjaminan mutu tata kelola kampus berintegritas."
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    print("Updated P46 Dasar Hukum!")

    # 5. Page 5: Daftar Pustaka (13 fully verified authentic references)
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

    # Replace the 13 reference paragraphs following "Daftar Pustaka"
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
    print("Daftar Pustaka and citations revised successfully!")

if __name__ == "__main__":
    apply_revisions()

