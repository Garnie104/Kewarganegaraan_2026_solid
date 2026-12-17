import os
import glob
from datetime import datetime, date

search_paths = [
    r'C:\Users\LENOVO\Documents\Kewarganegaraan',
    r'C:\Users\LENOVO\Desktop',
    r'C:\Users\LENOVO\Downloads',
    r'C:\Users\LENOVO\Documents'
]

today = date.today()
print(f"Searching for .md files modified on or near {today}...")

for base in search_paths:
    if not os.path.exists(base):
        continue
    for root, dirs, files in os.walk(base):
        # Skip node_modules, .git, .pio, etc.
        dirs[:] = [d for d in dirs if d not in ['.git', 'node_modules', '.pio', '.venv', 'AppData']]
        for f in files:
            if f.endswith('.md'):
                full_path = os.path.join(root, f)
                try:
                    mtime = datetime.fromtimestamp(os.path.getmtime(full_path))
                    if mtime.date() == today or 'cross' in f.lower() or 'donasi' in f.lower() or 'pkn' in f.lower():
                        print(f"Found: {full_path} (mtime: {mtime})")
                except Exception:
                    pass

