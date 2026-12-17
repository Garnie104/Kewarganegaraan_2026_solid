import re
import os

with open('contoh publikasi/Bukti Publish Artikel.pdf', 'rb') as f:
    content = f.read().decode('latin1', errors='ignore')

urls = re.findall(r'https?://[a-zA-Z0-9./_\-]+', content)
print('URLs in raw PDF bytes:', set(urls))

# Also check text in annotations or metadata
import pypdf
r = pypdf.PdfReader('contoh publikasi/Bukti Publish Artikel.pdf')
print('Metadata:', r.metadata)
if r.pages[0].get('/Annots'):
    print('Annots:', r.pages[0]['/Annots'])

