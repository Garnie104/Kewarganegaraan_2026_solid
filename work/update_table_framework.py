import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def update_document():
    doc_path = 'dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx'
    doc = docx.Document(doc_path)

    # 1. Update Heading A
    for p in doc.paragraphs:
        if p.text.strip() == "A. Hasil Data":
            p.text = "A. Identifikasi Masalah Awal & Kerangka Data Lapangan"
            p.runs[0].font.name = "Times New Roman"
            p.runs[0].font.size = Pt(12)
            p.runs[0].font.bold = True
            print("Updated Heading A!")
            break

    # 2. Update Num Data 1-5 (Paragraphs 27 to 31)
    new_points = [
        ("1. Saluran dan instrumen: ", "identifikasi awal menunjukkan penghimpunan donasi didominasi transfer bank dan QRIS, dengan titik rawan penggunaan rekening pribadi pengurus demi kepraktisan penarikan tunai di posko darurat."),
        ("2. Alur pencatatan manual: ", "verifikasi saldo masuk masih mengandalkan tangkapan layar WhatsApp, menjadi fokus pengujian potensi selisih hitung, keterlambatan rekap, serta risiko bukti transfer ganda."),
        ("3. Kecepatan vs akuntabilitas: ", "tuntutan respon cepat belanja sembako di pasar tradisional darurat sering kali tanpa kuitansi resmi, menjadi sasaran telaah kendala penyusunan nota pengeluaran yang valid."),
        ("4. Kebutuhan transparansi publik: ", "instrumen survei dirancang untuk menguji ekspektasi sivitas akademika terhadap pembaruan saldo berkala tanpa harus menunggu LPJ akhir kepengurusan organisasi."),
        ("5. Kajian pembanding (KPK & ICW): ", "telaah literatur membuktikan ketiadaan pembukuan terintegrasi pada dana kemanusiaan membuka celah moral hazard, pengaburan sisa kas (silpa), dan erosi kepercayaan publik.")
    ]

    p_idx = 0
    for p in doc.paragraphs:
        for prefix, body in new_points:
            if p.text.startswith(prefix[:15]):
                p.clear()
                p.paragraph_format.left_indent = Inches(0.2)
                p.paragraph_format.first_line_indent = Inches(-0.2)
                p.paragraph_format.space_after = Pt(1.5)
                r1 = p.add_run(prefix)
                r1.font.name = "Times New Roman"
                r1.font.size = Pt(11)
                r1.font.bold = True
                r2 = p.add_run(body)
                r2.font.name = "Times New Roman"
                r2.font.size = Pt(11)
                print(f"Updated point: {prefix[:20]}")
                break

    # 3. Update Table 1 Title
    for p in doc.paragraphs:
        if "Tabel 1." in p.text:
            p.clear()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(1.5)
            r = p.add_run("Tabel 1. Kerangka Indikator dan Instrumen Pengambilan Data Lapangan (2026)")
            r.font.name = "Times New Roman"
            r.font.size = Pt(10.5)
            r.font.bold = True
            print("Updated Table 1 Title!")
            break

    # 4. Update Table Content (Kerangka Instrumen, No Fake Percentages!)
    t = doc.tables[0]
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    headers = ["Indikator Tata Kelola Donasi", "Metode & Instrumen Data", "Sasaran Verifikasi Lapangan"]
    framework_data = [
        ("Transparansi Arus Kas Real-Time", "Kuesioner Daring (Google Form)", "Mengukur urgensi kebutuhan donatur terhadap sistem open-ledger digital"),
        ("Pemisahan Rekening Khusus Donasi", "Wawancara Sekretaris Ormawa", "Memetakan titik rawan pemakaian rekening pribadi & celah moral hazard"),
        ("Validasi Bukti Belanja Lapangan", "Studi Dokumentasi Kas & Nota", "Mengidentifikasi kendala belanja pasar darurat tanpa kuitansi formal"),
        ("Kepatuhan Pelaporan LPJ Publik", "Audit Arsip Medsos & Kampus", "Mengevaluasi batas waktu rilis LPJ bantuan pasca-penyaluran logistik")
    ]

    # Set Header
    for c_idx, h_text in enumerate(headers):
        cell = t.rows[0].cells[c_idx]
        cell.text = h_text
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = "Times New Roman"
            r.font.size = Pt(9.5)
            r.font.bold = True

    # Set Rows
    col_widths = [Inches(2.3), Inches(1.75), Inches(2.22)]
    for r_idx, row_data in enumerate(framework_data):
        row = t.rows[r_idx + 1]
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.width = col_widths[c_idx]
            cell.text = val
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 1 else WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.name = "Times New Roman"
                r.font.size = Pt(9)

    doc.save(doc_path)
    print("Document successfully updated and saved!")

if __name__ == "__main__":
    update_document()

