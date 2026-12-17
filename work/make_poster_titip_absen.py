import os
from PIL import Image, ImageDraw, ImageFont

def create_poster():
    width = 1200
    height = 1600
    
    img = Image.new("RGB", (width, height), "#F8FAFC")
    draw = ImageDraw.Draw(img)
    
    # Header Banner - Dark Blue
    draw.rectangle([(0, 0), (width, 220)], fill="#0F172A")
    # Crimson accent stripe
    draw.rectangle([(0, 220), (width, 235)], fill="#DC2626")
    
    try:
        font_title = ImageFont.truetype("arialbd.ttf", 48)
        font_sub = ImageFont.truetype("arial.ttf", 25)
        font_tag = ImageFont.truetype("arialbd.ttf", 22)
        font_h2 = ImageFont.truetype("arialbd.ttf", 26)
        font_body = ImageFont.truetype("arial.ttf", 19)
        font_bold = ImageFont.truetype("arialbd.ttf", 19)
        font_small = ImageFont.truetype("arial.ttf", 16)
    except:
        font_title = font_sub = font_tag = font_h2 = font_body = font_bold = font_small = ImageFont.load_default()
        
    draw.text((width // 2, 60), "STOP NORMALISASI TITIP ABSEN!", fill="#FFFFFF", font=font_title, anchor="mm")
    draw.text((width // 2, 125), "Titip Absen Adalah Korupsi Waktu & Manipulasi Data Presensi Mahasiswa", fill="#E2E8F0", font=font_sub, anchor="mm")
    draw.text((width // 2, 180), "Civic Integrity: Gerakan Mahasiswa Membangun Budaya Antikorupsi & SDGs 16", fill="#FBBF24", font=font_tag, anchor="mm")
    
    # Section 1: KOTAK FAKTA & DATA (Left Column: x 50 to 580)
    draw.rounded_rectangle([(50, 265), (580, 685)], radius=15, fill="#FFFFFF", outline="#E2E8F0", width=2)
    draw.rounded_rectangle([(50, 265), (580, 330)], radius=15, fill="#DC2626")
    draw.rectangle([(50, 305), (580, 330)], fill="#DC2626")
    draw.text((315, 297), "FAKTA PERILAKU DI KAMPUS", fill="#FFFFFF", font=font_h2, anchor="mm")
    
    fakta_texts = [
        "Normalisasi Korupsi Skala Mikro (KPK):",
        "• Titip absen sering dibungkus 'solidaritas kawan',",
        "  padahal murni penipuan data kehadiran formal.",
        "• Modus beralih: dari titip tanda tangan manual,",
        "  kini titip kirim foto QR Code presensi via WA.",
        "Akar Masalah dan Pemicu Utama:",
        "• Menghindari batas 25% alfa agar bisa ikut UAS.",
        "• Manajemen waktu buruk & kebiasaan bangun telat.",
        "• Celah sistem presensi tanpa validasi lokasi riil.",
        "Dampak Bahaya Jangka Panjang:",
        "• Membentuk mentalitas korupsi waktu dan absensi",
        "  fiktif saat kelak menjadi birokrat dan pegawai!"
    ]
    y_pos = 350
    for line in fakta_texts:
        if "Normalisasi" in line or "Akar Masalah" in line or "Dampak Bahaya" in line:
            draw.text((75, y_pos), line, fill="#0F172A", font=font_bold)
            y_pos += 26
        else:
            draw.text((75, y_pos), line, fill="#334155", font=font_body)
            y_pos += 24

    # Section 2: MENGAPA INI SALAH? PANCASILA (Right Column: x 620 to 1150)
    draw.rounded_rectangle([(620, 265), (1150, 685)], radius=15, fill="#FFFFFF", outline="#E2E8F0", width=2)
    draw.rounded_rectangle([(620, 265), (1150, 330)], radius=15, fill="#1E3A8A")
    draw.rectangle([(620, 305), (1150, 330)], fill="#1E3A8A")
    draw.text((885, 297), "PELANGGARAN ETIKA PANCASILA", fill="#FFFFFF", font=font_h2, anchor="mm")
    
    pancasila_texts = [
        "Sila Ke-2: Kemanusiaan yang Adil & Beradab",
        "• Menodai budi pekerti dan adab kejujuran intelektual.",
        "• Membohongi dosen pengampu dan institusi kampus.",
        "• Mengorbankan integritas diri demi selembar presensi.",
        "",
        "Sila Ke-5: Keadilan Sosial bagi Seluruh Rakyat",
        "• Sangat mencederai keadilan mahasiswa jujur yang",
        "  berjuang bangun subuh menembus hujan & macet.",
        "• Menghasilkan skor kehadiran setara tanpa usaha.",
        "• Merusak meritokrasi evaluasi perkuliahan.",
        "",
        "Pancasila sebagai Sistem Etika:",
        "• Menuntut keselarasan antara kejujuran proses & hasil."
    ]
    y_pos = 350
    for line in pancasila_texts:
        if "Sila" in line or "Pancasila sebagai" in line:
            draw.text((645, y_pos), line, fill="#1E3A8A", font=font_bold)
            y_pos += 25
        elif line == "":
            y_pos += 6
        else:
            draw.text((645, y_pos), line, fill="#334155", font=font_body)
            y_pos += 23

    # Section 3: ATURAN DAN DASAR HUKUM
    draw.rounded_rectangle([(50, 710), (1150, 970)], radius=15, fill="#FFFFFF", outline="#E2E8F0", width=2)
    draw.rounded_rectangle([(50, 710), (1150, 770)], radius=15, fill="#B91C1C")
    draw.rectangle([(50, 745), (1150, 770)], fill="#B91C1C")
    draw.text((600, 740), "DASAR REGULASI & SANKSI AKADEMIK", fill="#FFFFFF", font=font_h2, anchor="mm")
    
    hukum_texts = [
        "1. Peraturan Akademik Telkom University: Kehadiran kuliah minimal 75% adalah syarat mutlak mengikuti UAS.",
        "   Manipulasi presensi tergolong pelanggaran berat Kode Etik Mahasiswa dengan sanksi pembatalan nilai hingga skorsing.",
        "2. UU No. 20 Tahun 2003 (Sisdiknas) & UUD 1945 Pasal 31: Mengamanatkan pendidikan berakhlak mulia dan berintegritas.",
        "3. Permendikbudristek No. 53 Tahun 2023: Mewajibkan penjaminan integritas dan tata kelola pembelajaran yang akuntabel.",
        "4. KPK RI: Titip absen merupakan bibit awal korupsi manipulasi data dan SPPD fiktif di birokrasi pemerintahan."
    ]
    y_pos = 785
    for line in hukum_texts:
        draw.text((75, y_pos), line, fill="#1E293B", font=font_body)
        y_pos += 34

    # Section 4: SOLUSI AKSI NYATA BERKELANJUTAN
    draw.rounded_rectangle([(50, 1000), (1150, 1470)], radius=15, fill="#FFFFFF", outline="#E2E8F0", width=2)
    draw.rounded_rectangle([(50, 1000), (1150, 1060)], radius=15, fill="#047857")
    draw.rectangle([(50, 1035), (1150, 1060)], fill="#047857")
    draw.text((600, 1030), "REKOMENDASI AKSI NYATA & SOLUSI TEKNOLOGI (SDGs 16)", fill="#FFFFFF", font=font_h2, anchor="mm")
    
    solusi_boxes = [
        ("1. Dynamic QR Code & Geofencing (Inovasi Teknik Komputer)", 
         "Mengevaluasi celah sistem presensi MyTelU: menerapkan QR Code yang refresh tiap 15 detik di layar dosen serta validasi radius Wi-Fi/GPS kelas agar barcode tidak bisa difoto dan dikirim ke luar kelas."),
        ("2. Gerakan 'Solidaritas yang Benar' di Kelas BS1TK-47-REG-03", 
         "Membangun kesadaran teman sekelas: kawan sejati adalah yang membangunkan dan mengajak kuliah, bukan yang membantu menitipkan absen dan meracuni mental rekannya."),
        ("3. Pakta Integritas Kehadiran pada Kontrak Kuliah", 
         "Pemberlakuan kesepakatan tertulis di awal semester antara dosen dan mahasiswa dengan sanksi tegas nol toleransi bagi penitip maupun pembantu presensi palsu."),
        ("4. Sistem Verifikasi Dua Arah & Kuis Kilat Partisipatif", 
         "Mendorong evaluasi kehadiran berbasis keaktifan diskusi dan kuis singkat di awal/akhir sesi yang membuktikan kehadiran fisik dan olah pikir mahasiswa secara riil.")
    ]
    y_pos = 1080
    for title, desc in solusi_boxes:
        draw.text((75, y_pos), title, fill="#065F46", font=font_bold)
        y_pos += 26
        # Auto wrap desc
        words = desc.split()
        line = ""
        for w in words:
            if len(line + " " + w) < 95:
                line += " " + w if line else w
            else:
                draw.text((75, y_pos), line, fill="#334155", font=font_body)
                y_pos += 22
                line = w
        if line:
            draw.text((75, y_pos), line, fill="#334155", font=font_body)
            y_pos += 30

    # Footer
    draw.rectangle([(0, 1500), (width, height)], fill="#0F172A")
    draw.text((width // 2, 1530), "DISUSUN OLEH KELOMPOK 1 | KELAS BS1TK-47-REG-03", fill="#FFFFFF", font=font_bold, anchor="mm")
    draw.text((width // 2, 1565), "S1 Teknik Komputer | Fakultas Teknik Elektro | Telkom University Bandung 2026", fill="#94A3B8", font=font_small, anchor="mm")
    
    output_path = "poster_titip_absen.png"
    img.save(output_path, "PNG")
    print(f"Poster successfully saved at: {output_path}")

if __name__ == "__main__":
    create_poster()

