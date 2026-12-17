import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image, ImageDraw, ImageFont
import numpy as np

def create_poster():
    # Dimensions for an infographic poster (vertical A4 ratio: 1200 x 1700 px)
    width = 1200
    height = 1600
    
    # Create image with white/clean background
    img = Image.new("RGB", (width, height), "#F8FAFC")
    draw = ImageDraw.Draw(img)
    
    # Header Banner - Navy Blue
    draw.rectangle([(0, 0), (width, 220)], fill="#0F172A")
    # Red accent stripe
    draw.rectangle([(0, 220), (width, 235)], fill="#DC2626")
    
    # Header Texts
    # Title
    try:
        font_title = ImageFont.truetype("arialbd.ttf", 52)
        font_sub = ImageFont.truetype("arial.ttf", 26)
        font_tag = ImageFont.truetype("arialbd.ttf", 22)
        font_h2 = ImageFont.truetype("arialbd.ttf", 28)
        font_body = ImageFont.truetype("arial.ttf", 20)
        font_bold = ImageFont.truetype("arialbd.ttf", 20)
        font_small = ImageFont.truetype("arial.ttf", 17)
    except:
        font_title = font_sub = font_tag = font_h2 = font_body = font_bold = font_small = ImageFont.load_default()
        
    draw.text((width // 2, 60), "STOP NORMALISASI JOKI TUGAS!", fill="#FFFFFF", font=font_title, anchor="mm")
    draw.text((width // 2, 125), "Joki Tugas Adalah Korupsi Akademik Skala Mikro di Lingkungan Kampus", fill="#E2E8F0", font=font_sub, anchor="mm")
    draw.text((width // 2, 180), "Civic Integrity: Gerakan Mahasiswa Membangun Budaya Antikorupsi & SDGs 16", fill="#FBBF24", font=font_tag, anchor="mm")
    
    # Section 1: KOTAK FAKTA & DATA (Left Column: x 50 to 580)
    # Box Background
    draw.rounded_rectangle([(50, 270), (580, 680)], radius=15, fill="#FFFFFF", outline="#E2E8F0", width=2)
    # Header box
    draw.rounded_rectangle([(50, 270), (580, 335)], radius=15, fill="#DC2626")
    draw.rectangle([(50, 310), (580, 335)], fill="#DC2626") # flatten bottom corners
    draw.text((315, 302), "FAKTA KRISIS INTEGRITAS", fill="#FFFFFF", font=font_h2, anchor="mm")
    
    fakta_texts = [
        "Temuan Survei Penilaian Integritas (SPI) KPK 2023:",
        "• 43% Responden melaporkan praktik joki skripsi & tugas",
        "  terjadi di perguruan tinggi Indonesia.",
        "• 91% Kampus terdeteksi menjadi sarang transaksi joki.",
        "• 50% Responden mencatat menyontek di 94% kampus.",
        "• 48% Responden melaporkan plagiarisme di 93% kampus.",
        "Komersialisasi Terbuka di Media Sosial:",
        "• Jasa joki diiklankan terang-terangan di X & Telegram.",
        "• Dianggap 'biasa' dan 'simbiosis saling menolong'.",
        "• Menjadi bibit suap & mentalitas korupsi masa depan!"
    ]
    y_pos = 360
    for line in fakta_texts:
        if "Temuan" in line or "Komersialisasi" in line:
            draw.text((75, y_pos), line, fill="#0F172A", font=font_bold)
            y_pos += 28
        else:
            draw.text((75, y_pos), line, fill="#334155", font=font_body)
            y_pos += 26

    # Section 2: MENGAPA INI SALAH? PANCASILA (Right Column: x 620 to 1150)
    draw.rounded_rectangle([(620, 270), (1150, 680)], radius=15, fill="#FFFFFF", outline="#E2E8F0", width=2)
    draw.rounded_rectangle([(620, 270), (1150, 335)], radius=15, fill="#1E3A8A")
    draw.rectangle([(620, 310), (1150, 335)], fill="#1E3A8A")
    draw.text((885, 302), "MENGAPA JOKI BERTENTANGAN?", fill="#FFFFFF", font=font_h2, anchor="mm")
    
    pancasila_texts = [
        "Sila Ke-2: Kemanusiaan yang Adil & Beradab",
        "• Merendahkan martabat budi pekerti pembelajar.",
        "• Membeli karya orang lain adalah penipuan intelektual.",
        "• Menghilangkan adab kejujuran dan kemandirian budi.",
        "",
        "Sila Ke-5: Keadilan Sosial bagi Seluruh Rakyat",
        "• Tidak adil bagi mahasiswa yang belajar mandiri & jujur.",
        "• Mahasiswa bermodal uang membeli nilai A tanpa usaha.",
        "• Merusak meritokrasi dan kesetaraan peluang beasiswa.",
        "",
        "Pancasila sebagai Sistem Etika:",
        "• Menolak prinsip 'tujuan menghalalkan segala cara'.",
        "• Menuntut keselarasan antara proses dan hasil belajar."
    ]
    y_pos = 355
    for line in pancasila_texts:
        if "Sila" in line or "Pancasila sebagai" in line:
            draw.text((645, y_pos), line, fill="#1E3A8A", font=font_bold)
            y_pos += 25
        elif line == "":
            y_pos += 8
        else:
            draw.text((645, y_pos), line, fill="#334155", font=font_body)
            y_pos += 24

    # Section 3: SANKSI DAN DASAR HUKUM (Full Width Box: 50 to 1150, y: 710 to 980)
    draw.rounded_rectangle([(50, 710), (1150, 990)], radius=15, fill="#FFFFFF", outline="#E2E8F0", width=2)
    draw.rounded_rectangle([(50, 710), (1150, 775)], radius=15, fill="#B91C1C")
    draw.rectangle([(50, 750), (1150, 775)], fill="#B91C1C")
    draw.text((600, 742), "DASAR HUKUM & SANKSI TEGAS AKADEMIK", fill="#FFFFFF", font=font_h2, anchor="mm")
    
    hukum_left = [
        "Undang-Undang No. 20 Tahun 2003 (Sisdiknas):",
        "• Pasal 25 ayat (2): Karya ilmiah untuk gelar tidak boleh",
        "  merupakan jiplakan atau hasil karya pihak lain.",
        "• Pasal 70: Pelanggaran terancam pidana penjara 2 tahun",
        "  dan/atau denda hingga Rp 200.000.000,-"
    ]
    hukum_right = [
        "Permendikbudristek No. 53 Tahun 2023 & Kode Etik Kampus:",
        "• Pembatalan nilai mata kuliah secara menyeluruh.",
        "• Sanksi skorsing akademik (1-2 semester).",
        "• Pemberhentian tetap (Drop Out) bagi joki dan pengguna.",
        "• Pencabutan gelar kesarjanaan secara tidak terhormat."
    ]
    y_pos = 805
    for line in hukum_left:
        if "Undang-Undang" in line:
            draw.text((80, y_pos), line, fill="#B91C1C", font=font_bold)
            y_pos += 28
        else:
            draw.text((80, y_pos), line, fill="#334155", font=font_body)
            y_pos += 25
            
    y_pos = 805
    for line in hukum_right:
        if "Permendikbudristek" in line:
            draw.text((640, y_pos), line, fill="#B91C1C", font=font_bold)
            y_pos += 28
        else:
            draw.text((640, y_pos), line, fill="#334155", font=font_body)
            y_pos += 25

    # Section 4: AKSI NYATA KITA (3 Pillars) (y: 1020 to 1420)
    draw.rounded_rectangle([(50, 1020), (1150, 1440)], radius=15, fill="#FFFFFF", outline="#E2E8F0", width=2)
    draw.rounded_rectangle([(50, 1020), (1150, 1085)], radius=15, fill="#047857")
    draw.rectangle([(50, 1060), (1150, 1085)], fill="#047857")
    draw.text((600, 1052), "SOLUSI BERKELANJUTAN: GERAKAN CIVIC INTEGRITY", fill="#FFFFFF", font=font_h2, anchor="mm")
    
    # 3 mini cards inside
    cards = [
        (80, "1. Pakta Integritas Kelas", [
            "Tanda tangan pakta anti-joki",
            "pada awal kontrak perkuliahan.",
            "Dosen menerapkan asesmen proses",
            "& uji pemahaman lisan acak",
            "yang mustahil dikerjakan joki."
        ], "#065F46"),
        (440, "2. Klinik Belajar Mandiri", [
            "Inisiasi program Peer-Tutoring",
            "oleh Himpunan Mahasiswa (HMJ).",
            "Bimbingan sebaya gratis & legal",
            "membantu mahasiswa kesulitan",
            "memutus permintaan joki."
        ], "#0369A1"),
        (800, "3. Whistleblowing Anonim", [
            "Kanal aduan terenkripsi aman",
            "di tingkat program studi.",
            "Jaminan perlindungan pelapor",
            "tanpa takut intimidasi untuk",
            "membongkar sindikat joki."
        ], "#7C3AED")
    ]
    for x_c, title_c, desc_c, col_c in cards:
        draw.rounded_rectangle([(x_c, 1115), (x_c + 320, 1410)], radius=10, fill="#F8FAFC", outline=col_c, width=2)
        draw.rounded_rectangle([(x_c, 1115), (x_c + 320, 1165)], radius=10, fill=col_c)
        draw.rectangle([(x_c, 1145), (x_c + 320, 1165)], fill=col_c)
        draw.text((x_c + 160, 1140), title_c, fill="#FFFFFF", font=font_bold, anchor="mm")
        y_c = 1190
        for l in desc_c:
            draw.text((x_c + 20, y_c), l, fill="#1E293B", font=font_small)
            y_c += 28

    # Footer Banner
    draw.rectangle([(0, 1470), (width, height)], fill="#0F172A")
    draw.rectangle([(0, 1470), (width, 1480)], fill="#DC2626")
    draw.text((width // 2, 1520), "KAMPUS HEBAT LAHIR DARI INTEGRITAS DAN USAHA JUJUR, BUKAN NILAI INSTAN!", fill="#FFFFFF", font=font_h2, anchor="mm")
    draw.text((width // 2, 1565), "Hentikan Joki Tugas • Junjung Kejujuran Akademik • Tegakkan Etika Pancasila", fill="#FBBF24", font=font_sub, anchor="mm")

    img.save("poster_joki.png", "PNG")
    print("Poster created successfully: poster_joki.png")

create_poster()

