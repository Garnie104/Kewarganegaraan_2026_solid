import zipfile
import xml.etree.ElementTree as ET

with zipfile.ZipFile('dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx', 'r') as z:
    doc_xml = z.read('word/document.xml')

root = ET.fromstring(doc_xml)
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}

tables = root.findall('.//w:tbl', ns)
print(f'Found {len(tables)} tables')
for i, tbl in enumerate(tables):
    tblPr = tbl.find('w:tblPr', ns)
    print(f'Table {i} tblPr children:')
    for child in tblPr:
        print('  ', child.tag.split('}')[-1], child.attrib)
    
    rows = tbl.findall('w:tr', ns)
    print(f'Rows count: {len(rows)}')
    for r_i, r in enumerate(rows):
        cells = r.findall('w:tc', ns)
        print(f'Row {r_i} cells count: {len(cells)}')
        for c_i, c in enumerate(cells):
            tcPr = c.find('w:tcPr', ns)
            tags = [child.tag.split('}')[-1] for child in tcPr] if tcPr is not None else []
            texts = [t.text for t in c.findall('.//w:t', ns)]
            print(f'  Cell ({r_i},{c_i}) tags: {tags}, text: {"".join(texts)}')

