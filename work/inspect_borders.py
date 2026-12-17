import zipfile
import xml.etree.ElementTree as ET

with zipfile.ZipFile('dokumen blum fix/Artikel_Riset_PKn_Transparansi_Donasi_Ormawa_Civic_Integrity.docx', 'r') as z:
    doc_xml = z.read('word/document.xml')

root = ET.fromstring(doc_xml)
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}

tblBorders = root.find('.//w:tblBorders', ns)
if tblBorders is not None:
    for child in tblBorders:
        print('tblBorder child:', child.tag.split('}')[-1], child.attrib)
else:
    print('No tblBorders')

