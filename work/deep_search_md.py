import os

search_roots = [
    r'C:\Users\LENOVO\Documents',
    r'C:\Users\LENOVO\Desktop',
    r'C:\Users\LENOVO\Downloads',
    r'C:\Users\LENOVO\OneDrive' if os.path.exists(r'C:\Users\LENOVO\OneDrive') else r'C:\Users\LENOVO'
]

keywords = ['cross', 'check', 'donasi', 'riset', 'esai', 'essay', 'pkn', 'astacala', 'ormawa', 'kwn', 'tubes', 'hasil', 'catatan']

found = []
for root_dir in search_roots:
    if not os.path.exists(root_dir):
        continue
    for root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in dirs if d not in ['.git', 'node_modules', '.venv', 'AppData', 'libraries']]
        for f in files:
            if f.endswith('.md'):
                f_lower = f.lower()
                full_path = os.path.join(root, f)
                if any(k in f_lower for k in keywords) or 'kewarganegaraan' in full_path.lower():
                    found.append(full_path)

print(f"Total found: {len(found)}")
for p in found:
    print(p)

