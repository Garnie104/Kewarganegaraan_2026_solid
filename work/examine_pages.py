import pypdf

def examine_pages(pdf_path):
    print("*" * 70)
    print(f"EXAMINING: {pdf_path}")
    print("*" * 70)
    reader = pypdf.PdfReader(pdf_path)
    for idx, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        lines = [l.strip() for l in text.split("\n") if l.strip()]
        print(f"\n--- PAGE {idx+1} ({len(lines)} lines, {len(text)} chars) ---")
        print("First 3 lines:")
        for l in lines[:3]:
            print("  ", l)
        print("Last 3 lines:")
        for l in lines[-3:]:
            print("  ", l)

examine_pages("dokumen fix/Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.pdf")
examine_pages("dokumen fix/Esai_Media_Massa_Transparansi_Donasi_Ormawa_Kelompok 1.pdf")

