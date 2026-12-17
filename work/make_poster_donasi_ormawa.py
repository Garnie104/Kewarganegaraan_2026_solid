import os
import textwrap
from PIL import Image, ImageDraw, ImageFont

def draw_wrapped(draw, text, x, y, font, fill, max_chars=52, line_height=22):
    lines = textwrap.wrap(text, width=max_chars)
    for line in lines:
        draw.text((x, y), line, fill=fill, font=font)
        y += line_height
    return y

def create_poster():
    width = 1200
    height = 1650

    img = Image.new("RGB", (width, height), "#F8FAFC")
    draw = ImageDraw.Draw(img)

    # Header Banner - Dark Emerald Slate
    draw.rectangle([(0, 0), (width, 215)], fill="#064E3B")
    draw.rectangle([(0, 215), (width, 228)], fill="#10B981")

    try:
        font_title = ImageFont.truetype("arialbd.ttf", 42)
        font_sub = ImageFont.truetype("arial.ttf", 22)
        font_tag = ImageFont.truetype("arialbd.ttf", 20)
        font_h2 = ImageFont.truetype("arialbd.ttf", 22)
        font_body = ImageFont.truetype("arial.ttf", 18)
        font_bold = ImageFont.truetype("arialbd.ttf", 17)
        font_small = ImageFont.truetype("arial.ttf", 15)
        font_bar = ImageFont.truetype("arialbd.ttf", 14)
    except:
        font_title = font_sub = font_tag = font_h2 = font_body = font_bold = font_small = font_bar = ImageFont.load_default()

    draw.text((width // 2, 55), "TRANSPARANSI DONASI KEMANUSIAAN ORMAWA", fill="#FFFFFF", font=font_title, anchor="mm")
    draw.text((width // 2, 115), "Pencegahan Celah Korupsi Dana Publik di Lingkungan Kampus Berbasis Open Ledger", fill="#E2E8F0", font=font_sub, anchor="mm")
    draw.text((width // 2, 170), "Tema: Civic Integrity - Gerakan Mahasiswa Membangun Budaya Antikorupsi & SDGs 16", fill="#FDE047", font=font_tag, anchor="mm")

    # Card 1: LATAR BELAKANG MASALAH & METODE RISET (Left Top: x 45 to 580, y 250 to 700)
    draw.rounded_rectangle([(45, 250), (580, 700)], radius=14, fill="#FFFFFF", outline="#047857", width=2)
    draw.rounded_rectangle([(45, 250), (580, 305)], radius=14, fill="#ECFDF5")
    draw.rectangle([(45, 290), (580, 305)], fill="#ECFDF5")
    draw.text((65, 278), "1. MASALAH & METODE RISET", fill="#064E3B", font=font_h2, anchor="lm")

    c1_items = [
        ("• Latar Belakang Masalah:", "Penggalangan donasi darurat bencana oleh ormawa kampus rawan asimetri informasi apabila masih memakai rekening pribadi panitia dan pembukuan spreadsheet lokal yang tertutup (Mardiasmo, 2018; ICW, 2024)."),
        ("• Desain Mixed-Methods Sequential Explanatory:", "Menggabungkan dokumentasi, kajian pustaka, survei kuantitatif, dan wawancara mendalam pada studi kasus Ormawa X di Telkom University."),
        ("• Sampel Survei (N = 26) & Triangulasi (4 Informan):", "Survei 26 mahasiswa lintas 5 fakultas (FTE, FEB, FIF, FKB, FIT) diperdalam wawancara 4 informan kunci: Bendahara, Sekretaris, Donatur Aktif (AN), & Calon Donatur (AR).")
    ]
    y = 322
    for title, desc in c1_items:
        draw.text((65, y), title, fill="#0F172A", font=font_bold)
        y += 23
        y = draw_wrapped(draw, desc, 78, y, font_small, "#334155", max_chars=54, line_height=20)
        y += 10

    # Card 2: HASIL TEMUAN DI LAPANGAN (Right Top: x 620 to 1155, y 250 to 700)
    draw.rounded_rectangle([(620, 250), (1155, 700)], radius=14, fill="#FFFFFF", outline="#0284C7", width=2)
    draw.rounded_rectangle([(620, 250), (1155, 305)], radius=14, fill="#E0F2FE")
    draw.rectangle([(620, 290), (1155, 305)], fill="#E0F2FE")
    draw.text((640, 278), "2. HASIL TEMUAN LAPANGAN (N = 26)", fill="#0369A1", font=font_h2, anchor="lm")

    bars = [
        ("Donatur Butuh Update Saldo Terbuka (Skor 4,54/5)", 92.3, "92,3% (24/26)", "#0F766E"),
        ("Wajib Unggah Bukti Nota Belanja Fisik (Skor 4,42/5)", 84.6, "84,6% (22/26)", "#0284C7"),
        ("Khawatir Risiko Rekening Pribadi Panitia (Skor 4,31/5)", 76.9, "76,9% (20/26)", "#D97706"),
        ("Responden Tidak Memantau Rilis LPJ Akhir", 73.1, "73,1% (19/26)", "#64748B")
    ]
    y = 322
    for label, pct, pct_str, col in bars:
        draw.text((640, y), label, fill="#0F172A", font=font_small)
        y += 20
        bar_max_w = 370
        bar_w = int(bar_max_w * (pct / 100.0))
        draw.rounded_rectangle([(640, y), (640 + bar_max_w, y + 18)], radius=6, fill="#E2E8F0")
        draw.rounded_rectangle([(640, y), (640 + bar_w, y + 18)], radius=6, fill=col)
        draw.text((640 + bar_max_w + 10, y + 9), pct_str, fill="#0F172A", font=font_bar, anchor="lm")
        y += 28

    draw.text((640, y + 2), "• Temuan Wawancara Triangulasi (SAR & Starlink):", fill="#0F172A", font=font_bold)
    y += 25
    draw_wrapped(
        draw,
        "Ormawa X telah memakai rekening resmi yayasan (patuh UU 9/1961) dan pengadaan berfaktur resmi (unit internet satelit Starlink di Sumatra), namun rekonsiliasi terhambat komando SAR (SMC/SRU) & Excel manual.",
        652, y, font_small, "#334155", max_chars=54, line_height=20
    )

    # Card 3: ANALISIS PANCASILA & DASAR HUKUM (Left Bottom: x 45 to 580, y 725 to 1175)
    draw.rounded_rectangle([(45, 725), (580, 1175)], radius=14, fill="#FFFFFF", outline="#D97706", width=2)
    draw.rounded_rectangle([(45, 725), (580, 780)], radius=14, fill="#FEF3C7")
    draw.rectangle([(45, 765), (580, 780)], fill="#FEF3C7")
    draw.text((65, 752), "3. ETIKA PANCASILA & DASAR HUKUM", fill="#92400E", font=font_h2, anchor="lm")

    c3_items = [
        ("• Sila ke-2 (Kemanusiaan yang Adil & Beradab):", "Menuntut integritas kas murni bagi penyintas bencana, pemisahan rekening resmi yayasan, dan penghormatan hak informasi donatur."),
        ("• Sila ke-5 (Keadilan Sosial bagi Seluruh Rakyat):", "Menjamin keadilan distributif logistik darurat dan keterbukaan laporan keuangan sesuai standar entitas nonlaba ISAK 35 (IAI, 2019)."),
        ("• UU No. 9/1961 jo. Permensos No. 8 Tahun 2021:", "Kewajiban keabsahan izin pengumpulan sumbangan, pemisahan rekening lembaga, dan penyerahan laporan pertanggungjawaban berkala."),
        ("• Pasal 486–488 KUHP Baru (UU No. 1/2023) & PR Tel-U:", "Pidana penggelapan dalam jabatan bagi penyimpangan dana organisasi (bukan UU Tipikor ASN) & kewajiban audit LPJ ormawa.")
    ]
    y = 795
    for title, desc in c3_items:
        draw.text((65, y), title, fill="#0F172A", font=font_bold)
        y += 22
        y = draw_wrapped(draw, desc, 78, y, font_small, "#334155", max_chars=54, line_height=19)
        y += 8

    # Card 4: RANCANGAN INOVASI & PROGRAM SELANJUTNYA (Right Bottom: x 620 to 1155, y 725 to 1175)
    draw.rounded_rectangle([(620, 725), (1155, 1175)], radius=14, fill="#FFFFFF", outline="#2563EB", width=2)
    draw.rounded_rectangle([(620, 725), (1155, 780)], radius=14, fill="#EFF6FF")
    draw.rectangle([(620, 765), (1155, 780)], fill="#EFF6FF")
    draw.text((640, 752), "4. RANCANGAN INOVASI & PROGRAM", fill="#1E40AF", font=font_h2, anchor="lm")

    c4_items = [
        ("1. Tahap Pra-Aksi (SOP Fast-Track & Rekening Resmi):", "Penerbitan izin darurat kilat 1×24 jam, larangan rekening pribadi (didukung 19,2% responden), & penandatanganan Pakta Integritas."),
        ("2. Tahap Tanggap Darurat (Open Ledger & Timestamp):", "Pembaruan saldo & foto nota ber-timestamp setiap 1–2 hari di medsos (pilihan 34,6% responden) disertai kode transfer unik."),
        ("3. Tahap Pasca-Aksi (Portal Web & Audit LPJ H+7):", "Rekonsiliasi kas otomatis via portal web/spreadsheet publik (pilihan 30,8% responden) & rilis LPJ standar ISAK 35 maksimal 7 hari."),
        ("4. Keberlanjutan (Institusionalisasi Kampus - SDGs 16):", "Integrasi modul Open Ledger Donasi ke sistem informasi kemahasiswaan untuk menurunkan keraguan donatur dari 38,5% ke <10%.")
    ]
    y = 795
    for title, desc in c4_items:
        draw.text((640, y), title, fill="#1E3A8A", font=font_bold)
        y += 22
        y = draw_wrapped(draw, desc, 653, y, font_small, "#334155", max_chars=54, line_height=19)
        y += 8

    # Bottom Callout Banner: AKSI NYATA
    draw.rounded_rectangle([(45, 1200), (width - 45, 1410)], radius=14, fill="#064E3B")
    draw.text((width // 2, 1242), "5. AKSI NYATA & KOMITMEN INTEGRITAS SIVIK MAHASISWA", fill="#FDE047", font=font_h2, anchor="mm")
    callout_lines = [
        '"Memadukan etika Pancasila (Sila ke-2 & ke-5), kepatuhan hukum penggalangan dana publik,',
        'serta rekayasa sistem Open Ledger Teknik Komputer agar setiap rupiah donasi bencana',
        'terverifikasi secara real-time, bebas celah penggelapan, dan memperkuat akuntabilitas SDGs 16!"'
    ]
    cy = 1288
    for line in callout_lines:
        draw.text((width // 2, cy), line, fill="#FFFFFF", font=font_body, anchor="mm")
        cy += 28

    # Footer Metadata
    draw.rectangle([(0, 1440), (width, height)], fill="#0F172A")
    draw.text((width // 2, 1478), "Disusun oleh Kelompok 1: Rahmad Hamdi S. (101032330026) • M. Al Qarnie (101032330043) • Daffa Hermansyah (101032330090)", fill="#E2E8F0", font=font_small, anchor="mm")
    draw.text((width // 2, 1506), "M. Azhar Ismail (101032300061) • Ahmad Ghazali El-Faruqi Hsb (101032330080) • Farrel Erza Farandi (101032330169)", fill="#E2E8F0", font=font_small, anchor="mm")
    draw.text((width // 2, 1545), "Mata Kuliah Pendidikan Kewarganegaraan (Dosen Pengampu: Dr. Epin Saepudin, M.Pd.)", fill="#FDE047", font=font_bold, anchor="mm")
    draw.text((width // 2, 1580), "Program Studi S1 Teknik Komputer — Fakultas Teknik Elektro — Telkom University Bandung (2026)", fill="#38BDF8", font=font_bold, anchor="mm")

    out_work = "work/poster_donasi_ormawa.png"
    out_fix = r"dokumen fix\Poster_Infografis_Transparansi_Donasi_Ormawa_Kelompok 1.png"
    img.save(out_work, dpi=(300, 300))
    img.save(out_fix, dpi=(300, 300))
    print("Saved perfected poster to:", out_fix)

if __name__ == "__main__":
    create_poster()
