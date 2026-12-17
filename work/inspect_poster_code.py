with open('work/create_essay_donasi_ormawa.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines[610:]):
    print(f'{i+611}: {l.strip()}')

