import docx, sys

doc = docx.Document('dokumen blum fix/Artikel_Riset_PKn_Normalisasi_Titip_Absen_Civic_Integrity.docx')
out = []
for i, p in enumerate(doc.paragraphs):
    if i >= 30 and i <= 55:
        p_info = f'P{i}: [{p.alignment}] style={p.style.name} left={p.paragraph_format.left_indent} fl={p.paragraph_format.first_line_indent} sa={p.paragraph_format.space_after} sb={p.paragraph_format.space_before}'
        out.append(p_info)
        for r in p.runs:
            out.append(f'   run: text="{r.text}" bold={r.bold} size={r.font.size.pt if r.font.size else None}')

sys.stdout.buffer.write('\n'.join(out).encode('utf-8'))

