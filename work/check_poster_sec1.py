with open('work/make_poster_donasi_ormawa.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines[30:52]):
    print(f'{i+31}: {l.strip()}')

