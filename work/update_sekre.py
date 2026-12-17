import docx

doc_path = 'dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx'
doc = docx.Document(doc_path)

# Update P11: Latar Belakang
p11 = doc.paragraphs[11]
old_text = "merupakan pengurus bagian keuangan di salah satu ormawa kegiatan alam terbuka dan relawan kampus Telkom University"
new_text = "merupakan pengurus bidang kesekretariatan dan administrasi pelaporan di salah satu ormawa kegiatan alam terbuka dan relawan kampus Telkom University"
if old_text in p11.text:
    for run in p11.runs:
        if old_text in run.text:
            run.text = run.text.replace(old_text, new_text)
            print("P11 updated successfully!")
            break
    else:
        # Fallback if text is split across runs
        full_text = p11.text.replace(old_text, new_text)
        p11.text = full_text
        for r in p11.runs:
            r.font.name = "Times New Roman"
            r.font.size = docx.shared.Pt(12)
        print("P11 fallback updated!")

# Update P18: Wawancara
p18 = doc.paragraphs[18]
old_w = "Narasumber: pengurus logistik/keuangan ormawa relawan kampus dan mahasiswa donatur."
new_w = "Narasumber: pengurus kesekretariatan dan logistik ormawa kampus serta mahasiswa donatur."
for run in p18.runs:
    if "pengurus logistik/keuangan" in run.text:
        run.text = run.text.replace("pengurus logistik/keuangan ormawa relawan kampus dan mahasiswa donatur.", "pengurus kesekretariatan dan logistik ormawa kampus serta mahasiswa donatur.")
        print("P18 updated successfully!")
        break
else:
    if "pengurus logistik/keuangan" in p18.text:
        full_text = p18.text.replace("pengurus logistik/keuangan ormawa relawan kampus dan mahasiswa donatur.", "pengurus kesekretariatan dan logistik ormawa kampus serta mahasiswa donatur.")
        # preserve bold prefix
        p18.clear()
        r1 = p18.add_run("4. Wawancara: ")
        r1.font.name = "Times New Roman"
        r1.font.size = docx.shared.Pt(11)
        r1.font.bold = True
        r2 = p18.add_run(new_w + " Etika: meminta izin, menjaga kerahasiaan identitas, dan tanpa paksaan. Panduan pertanyaan:")
        r2.font.name = "Times New Roman"
        r2.font.size = docx.shared.Pt(11)
        print("P18 reconstructed cleanly!")

doc.save(doc_path)
print("Saved docx!")

