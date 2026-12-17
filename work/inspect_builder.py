import os

with open('work/create_essay_donasi_ormawa.py', 'r', encoding='utf-8') as f:
    text = f.read()

print('Length of create_essay_donasi_ormawa.py:', len(text))
for line in text.splitlines():
    if line.startswith('def ') or 'Section' in line or 'add_page_break' in line:
        print(' ', line)

