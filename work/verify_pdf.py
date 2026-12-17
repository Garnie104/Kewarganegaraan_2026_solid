import pypdf

reader = pypdf.PdfReader('work/test_revised.pdf')
print('Total pages:', len(reader.pages))

for i, page in enumerate(reader.pages):
    text = page.extract_text()
    lines = [l for l in text.split('\n') if l.strip()]
    print(f'=== PAGE {i+1} === ({len(lines)} lines)')
    if lines:
        print('First line:', lines[0][:90])
        print('Last line: ', lines[-1][:90])
    else:
        print('EMPTY')

