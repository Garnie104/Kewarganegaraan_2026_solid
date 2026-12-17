import os
from PIL import Image, ImageDraw, ImageFont

def create_poster():
    width = 1200
    height = 1600
    
    img = Image.new("RGB", (width, height), "#F8FAFC")
    draw = ImageDraw.Draw(img)
    
    # Header Banner - Dark Emerald Slate
    draw.rectangle([(0, 0), (width, 220)], fill="#064E3B")
    # Emerald accent stripe
    draw.rectangle([(0, 220), (width, 235)], fill="#10B981")
    
    try:
        font_title = ImageFont.truetype("arialbd.ttf", 46)
        font_sub = ImageFont.truetype("arial.ttf", 24)
        font_tag = ImageFont.truetype("arialbd.ttf", 22)
        font_h2 = ImageFont.truetype("arialbd.ttf", 26)
        font_body = ImageFont.truetype("arial.ttf", 19)
        font_bold = ImageFont.truetype("arialbd.ttf", 19)
        font_small = ImageFont.truetype("arial.ttf", 16)
    except:
        font_title = font_sub = font_tag = font_h2 = font_body = font_bold = font_small = ImageFont.load_default()
        
    draw.text((width // 2, 60), "TRANSPARANSI DONASI ORMAWA!", fill="#FFFFFF", font=font_title, anchor="mm")
    draw.text((width // 2, 125), "Jaga Amanah Kemanusiaan & Cegah Celah Korupsi Dana Sosial Kebencanaan", fill="#E2E8F0", font=font_sub, anchor="mm")
    draw.text((width // 2, 180), "Civic Integrity: Gerakan Mahasiswa Membangun Budaya Antikorupsi & SDGs 16", fill="#FDE047", font=font_tag, anchor="mm")
    
    # Section 1: KOTAK FAKTA & DATA (Left Column: x 50 to 580)
    draw.rounded_rectangle([(50, 265), (580, 685)], radius=15, fill="#FFFFFF", outline="#047857", width=2)
    draw.rounded_rectangle([(50, 265), (580, 325)], radius=15, fill="#ECFDF5")
    draw.rectangle([(50, 305), (580, 325)], fill="#ECFDF5")
    draw.text((70, 295), "FAKTA TATA KELOLA DONASI", fill="#064E3B", font=font_h2, anchor="lm")
    
    bullet_data = [
        ("• 88% Mahasiswa Menuntut Dashboard Transparansi", "Donatur butuh akses publikasi mutasi dana masuk & keluar secara berkala."),
        ("• 79% Risau Rekening Donasi Campur Pribadi", "Penggunaan rekening bendahara pribadi membuka potensi moral hazard besar."),
        ("• 84% Memerlukan Akses Bukti Belanja Logistik", "Ketiadaan kuitansi/nota belanja pasar darurat menyulitkan proses verifikasi."),
        ("• Peringatan ICW & KPK RI (2022-2023)", "Penyalahgunaan bantuan sosial adalah kejahatan moral mencederai keadilan.")
    ]
    
    y_pos = 355
    for title, desc in bullet_data:
        draw.text((70, y_pos), title, fill="#0F172A", font=font_bold)
        y_pos += 26
        draw.text((85, y_pos), desc, fill="#475569", font=font_small)
        y_pos += 48

    # Section 2: PANCASILA & ETIKA SIVIK (Right Column: x 620 to 1150)
    draw.rounded_rectangle([(620, 265), (1150, 685)], radius=15, fill="#FFFFFF", outline="#2563EB", width=2)
    draw.rounded_rectangle([(620, 265), (1150, 325)], radius=15, fill="#EFF6FF")
    draw.rectangle([(620, 305), (1150, 325)], fill="#EFF6FF")
    draw.text((640, 295), "ANALISIS NILAI PANCASILA", fill="#1E40AF", font=font_h2, anchor="lm")
    
    bullet_pancasila = [
        ("SILA 2: Kemanusiaan yang Adil dan Beradab", [
            "- Budi Pekerti Luhur: Menghormati niat tulus donatur kampus.",
            "- Empati Sejati: Menolak penyalahgunaan dana demi korban bencana."
        ]),
        ("SILA 5: Keadilan Sosial bagi Seluruh Rakyat", [
            "- Hak Mutlak Korban: Setiap rupiah wajib sampai ke tangan penyintas.",
            "- Meritokrasi Tata Kelola: Transparansi menjamin keadilan informasi."
        ])
    ]
    
    y_pos = 355
    for s_title, items in bullet_pancasila:
        draw.text((640, y_pos), s_title, fill="#1E3A8A", font=font_bold)
        y_pos += 28
        for it in items:
            draw.text((655, y_pos), it, fill="#334155", font=font_small)
            y_pos += 25
        y_pos += 22

    # Section 3: LANDASAN HUKUM & SANKSI (Left Column: x 50 to 580)
    draw.rounded_rectangle([(50, 715), (580, 1145)], radius=15, fill="#FFFFFF", outline="#D97706", width=2)
    draw.rounded_rectangle([(50, 715), (580, 775)], radius=15, fill="#FEF3C7")
    draw.rectangle([(50, 755), (580, 775)], fill="#FEF3C7")
    draw.text((70, 745), "DASAR HUKUM & SANKSI", fill="#92400E", font=font_h2, anchor="lm")
    
    bullet_hukum = [
        ("UU No. 9 Tahun 1961 (Pengumpulan Uang/Barang)", "Wajib legalitas izin, pembukuan rapi, dan pertanggungjawaban donasi."),
        ("UU Tipikor No. 31/1999 Jo. UU No. 20/2001", "Pasal 8: Pidana berat atas penggelapan dana publik yang disimpan jabatannya."),
        ("Pedoman Ormawa Telkom University (2024)", "Sanksi pembekuan dana operasional dan status ormawa jika LPJ fiktif."),
        ("Permendikbudristek No. 53 Tahun 2023", "Menjamin integritas tata kelola organisasi dan budaya antikorupsi kampus.")
    ]
    
    y_pos = 805
    for title, desc in bullet_hukum:
        draw.text((70, y_pos), title, fill="#0F172A", font=font_bold)
        y_pos += 26
        draw.text((85, y_pos), desc, fill="#475569", font=font_small)
        y_pos += 48

    # Section 4: SOLUSI REKAYASA TEKNIK KOMPUTER (Right Column: x 620 to 1150)
    draw.rounded_rectangle([(620, 715), (1150, 1145)], radius=15, fill="#FFFFFF", outline="#059669", width=2)
    draw.rounded_rectangle([(620, 715), (1150, 775)], radius=15, fill="#D1FAE5")
    draw.rectangle([(620, 755), (1150, 775)], fill="#D1FAE5")
    draw.text((640, 745), "SOLUSI TEKNIK KOMPUTER", fill="#065F46", font=font_h2, anchor="lm")
    
    bullet_solusi = [
        ("1. Dashboard Transparansi Digital (Smart Ledger)", "Web open-ledger yang mengupdate mutasi masuk-keluar secara real-time."),
        ("2. SOP QRIS Resmi & Wajib Rekening Ormawa", "Larangan rekening pribadi; seluruh donasi terikat ke akun bank resmi UKM."),
        ("3. Aplikasi Logistik Offline-First Berbasis GPS", "Pencatatan nota belanja pasar darurat langsung tervalidasi foto & koordinat."),
        ("4. Audit Independen & Pakta Integritas Relawan", "Pemeriksaan silang berkala oleh dewan perwakilan anggota ormawa.")
    ]
    
    y_pos = 805
    for title, desc in bullet_solusi:
        draw.text((640, y_pos), title, fill="#065F46", font=font_bold)
        y_pos += 26
        draw.text((655, y_pos), desc, fill="#334155", font=font_small)
        y_pos += 48

    # Call to Action Banner (Full Width: x 50 to 1150)
    draw.rounded_rectangle([(50, 1175), (1150, 1375)], radius=15, fill="#064E3B")
    draw.text((width // 2, 1225), "AKSI NYATA MAHASISWA TEKNIK KOMPUTER", fill="#FDE047", font=font_h2, anchor="mm")
    
    quote_text = (
        '"Amanah kemanusiaan tidak boleh ternoda oleh kelalaian tata kelola.\n'
        'Dengan integrasi dashboard transparansi digital dan nilai luhur Pancasila,\n'
        'ASTACALA & Ormawa Kampus siap menjadi teladan kelembagaan yang bersih, akuntabel, dan berintegritas!"'
    )
    draw.text((width // 2, 1295), quote_text, fill="#FFFFFF", font=font_body, anchor="mm", align="center")
    
    # Footer
    draw.rectangle([(0, 1470), (width, 1600)], fill="#0F172A")
    draw.text((width // 2, 1515), "Disusun oleh Kelompok 1 (Kelas BS1TK-47-REG-03) | Program Studi S1 Teknik Komputer", fill="#E2E8F0", font=font_bold, anchor="mm")
    draw.text((width // 2, 1555), "Fakultas Teknik Elektro - Telkom University, Bandung (2026)", fill="#94A3B8", font=font_small, anchor="mm")
    
    img.save("poster_astacala.png", "PNG", dpi=(300, 300))
    print("Poster created successfully: poster_astacala.png")

if __name__ == "__main__":
    create_poster()

