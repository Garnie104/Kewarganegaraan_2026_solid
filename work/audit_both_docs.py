import docx
import pypdf
import os

def audit_doc(docx_path, pdf_path):
    print("=" * 60)
    print(f"AUDITING: {os.path.basename(docx_path)}")
    print("=" * 60)
    
    # Audit DOCX
    d = docx.Document(docx_path)
    full_text = [p.text.strip() for p in d.paragraphs if p.text.strip()]
    
    print(f"Total non-empty paragraphs: {len(full_text)}")
    print(f"Total tables: {len(d.tables)}")
    for t_idx, t in enumerate(d.tables):
        print(f"  Table {t_idx+1}: {len(t.rows)} rows x {len(t.columns)} cols")
        # Print header
        headers = [c.text.strip().replace('\n', ' ') for c in t.rows[0].cells]
        print(f"    Headers: {headers}")

    joined = "\n".join(full_text)
    words = joined.split()
    print(f"DOCX total word count: {len(words)}")
    print(f"Astacala detected: {'astacala' in joined.lower()}")
    print(f"N=30 detected: {'30' in joined}")
    print(f"Ormawa X detected: {'ormawa x' in joined.lower()}")
    
    for i, p in enumerate(full_text):
        if "Ringkasan" in p and i + 1 < len(full_text):
            r_text = full_text[i+1]
            r_words = r_text.split()
            print(f"Ringkasan: \"{r_text}\" ({len(r_words)} words)")
            break
            
    # Audit PDF
    if os.path.exists(pdf_path):
        reader = pypdf.PdfReader(pdf_path)
        print(f"PDF Page count: {len(reader.pages)}")
        for idx, page in enumerate(reader.pages):
            p_text = page.extract_text() or ""
            p_lines = [l.strip() for l in p_text.split("\n") if l.strip()]
            start_l = p_lines[0] if p_lines else "EMPTY"
            end_l = p_lines[-1] if p_lines else "EMPTY"
            print(f"  Page {idx+1}: {len(p_text)} chars | {len(p_lines)} lines | Starts: [{start_l[:45]}] | Ends: [{end_l[-45:]}]")

audit_doc(
    "dokumen fix/Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.docx",
    "dokumen fix/Transparansi Pengelolaan Donasi Kemanusiaan pada Organisasi Mahasiswa_Kelompok 1.pdf"
)

audit_doc(
    "dokumen fix/Esai_Media_Massa_Transparansi_Donasi_Ormawa_Kelompok 1.docx",
    "dokumen fix/Esai_Media_Massa_Transparansi_Donasi_Ormawa_Kelompok 1.pdf"
)

