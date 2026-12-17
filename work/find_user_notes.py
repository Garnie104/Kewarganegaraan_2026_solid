import os
from datetime import datetime, date

search_paths = [
    r'C:\Users\LENOVO\Documents\Kewarganegaraan',
    r'C:\Users\LENOVO\Desktop',
    r'C:\Users\LENOVO\Downloads',
    r'C:\Users\LENOVO\.gemini\antigravity'
]

today = date.today()

for base in search_paths:
    if not os.path.exists(base):
        continue
    for root, dirs, files in os.walk(base):
        dirs[:] = [d for d in dirs if d not in ['.git', 'node_modules', '.venv']]
        for f in files:
            full = os.path.join(root, f)
            try:
                mtime = datetime.fromtimestamp(os.path.getmtime(full))
                if mtime.date() == today:
                    if f.endswith('.md') or f.endswith('.txt') or 'cross' in f.lower() or 'catatan' in f.lower():
                        print(f"{full} | mtime: {mtime}")
            except:
                pass

