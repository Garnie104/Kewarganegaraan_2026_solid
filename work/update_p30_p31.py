import docx
from docx.shared import Inches, Pt

doc_path = 'dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx'
doc = docx.Document(doc_path)

# P30
p30 = doc.paragraphs[30]
p30.clear()
p30.paragraph_format.left_indent = Inches(0.2)
p30.paragraph_format.first_line_indent = Inches(-0.2)
p30.paragraph_format.space_after = Pt(1.5)
r1 = p30.add_run("4. Kebutuhan transparansi publik: ")
r1.font.name = "Times New Roman"
r1.font.size = Pt(11)
r1.font.bold = True
r2 = p30.add_run("instrumen kuesioner dirancang untuk memotret ekspektasi mahasiswa terhadap pembaruan saldo berkala tanpa harus menunggu rilis LPJ akhir kepengurusan ormawa.")
r2.font.name = "Times New Roman"
r2.font.size = Pt(11)

# P31
p31 = doc.paragraphs[31]
p31.clear()
p31.paragraph_format.left_indent = Inches(0.2)
p31.paragraph_format.first_line_indent = Inches(-0.2)
p31.paragraph_format.space_after = Pt(1.5)
r1 = p31.add_run("5. Kajian pembanding (KPK & ICW): ")
r1.font.name = "Times New Roman"
r1.font.size = Pt(11)
r1.font.bold = True
r2 = p31.add_run("telaah literatur resmi membuktikan ketiadaan sistem pembukuan terintegrasi membuka celah moral hazard, pengaburan sisa kas (silpa), dan erosi kepercayaan publik.")
r2.font.name = "Times New Roman"
r2.font.size = Pt(11)

doc.save(doc_path)
print("P30 and P31 updated successfully!")

