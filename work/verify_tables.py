import docx, xml.etree.ElementTree as ET

doc = docx.Document('work/test_revised.docx')
print('Total tables:', len(doc.tables))

t0 = doc.tables[0]
print(f'Table 0 rows: {len(t0.rows)}, cols: {len(t0.columns)}')
for r_idx, row in enumerate(t0.rows):
    cells = [c.text.strip().replace('\n', ' ') for c in row.cells]
    print(f'Row {r_idx}: {cells}')

tblBorders = t0._tbl.tblPr.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}tblBorders')
print('Table 0 tblBorders:', ET.tostring(tblBorders).decode() if tblBorders is not None else 'None')

t1 = doc.tables[1]
print(f'Table 1 rows: {len(t1.rows)}, cols: {len(t1.columns)}')
for r_idx, row in enumerate(t1.rows):
    cells = [c.text.strip().replace('\n', ' ') for c in row.cells]
    print(f'Row {r_idx}: {cells}')

# Check images in Table 1
xml = t1._tbl.xml
print('Number of images (drawing elements) in Table 1:', xml.count('<w:drawing>') + xml.count('drawing'))

