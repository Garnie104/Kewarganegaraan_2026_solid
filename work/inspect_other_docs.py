import docx

for filename in [
    'dokumen blum fix/Artikel_Riset_PKn_Normalisasi_Titip_Absen_Civic_Integrity.docx',
    'dokumen blum fix/Artikel_Riset_PKn_Normalisasi_Joki_Tugas_Civic_Integrity.docx'
]:
    doc = docx.Document(filename)
    print(f"=== {filename} ===")
    s = doc.sections[0]
    print(f"Margins: top={s.top_margin.inches:.2f} bottom={s.bottom_margin.inches:.2f} left={s.left_margin.inches:.2f} right={s.right_margin.inches:.2f}")
    for i, p in enumerate(doc.paragraphs[:25]):
        if p.text.strip():
            sb = p.paragraph_format.space_before.pt if p.paragraph_format.space_before else 0
            sa = p.paragraph_format.space_after.pt if p.paragraph_format.space_after else 0
            ls = p.paragraph_format.line_spacing
            print(f"  P{i:02d} | sb={sb:.1f} sa={sa:.1f} ls={ls} | {p.text.strip()[:40]}")

