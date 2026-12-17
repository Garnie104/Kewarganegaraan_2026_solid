with open('make_poster_donasi_ormawa.py', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace(
    '("1. Dashboard Transparansi Digital (Smart Ledger)", "Web open-ledger yang mengupdate mutasi masuk-keluar secara real-time.")',
    '("1. Media Open-Ledger Transparansi Digital", "Sistem kas terbuka (spreadsheet/portal) yang mengupdate mutasi transparan.")'
)
text = text.replace(
    'Dengan integrasi dashboard transparansi digital dan nilai luhur Pancasila,',
    'Dengan integrasi sistem transparansi digital dan nilai luhur Pancasila,'
)

with open('make_poster_donasi_ormawa.py', 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated make_poster_donasi_ormawa.py successfully!')

