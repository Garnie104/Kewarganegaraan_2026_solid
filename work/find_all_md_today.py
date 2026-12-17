import os
from datetime import datetime, date

target_date = date(2026, 10, 29)
print(f"Scanning for any .md file modified on {target_date}...")

# Check common user folders first
roots = [
    r'C:\Users\LENOVO\Documents',
    r'C:\Users\LENOVO\Desktop',
    r'C:\Users\LENOVO\Downloads',
    r'C:\Users\LENOVO',
    r'D:' if os.path.exists('D:') else None
]

found = []
for r_path in roots:
    if not r_path or not os.path.exists(r_path):
        continue
    for root, dirs, files in os.walk(r_path):
        # Exclude massive system dirs
        dirs[:] = [d for d in dirs if d not in ['.git', 'node_modules', '.venv', 'AppData', 'Windows', 'Program Files', 'Program Files (x86)', '$Recycle.Bin']]
        for f in files:
            if f.endswith('.md'):
                p = os.path.join(root, f)
                try:
                    m = datetime.fromtimestamp(os.path.getmtime(p))
                    if m.date() == target_date:
                        found.append((p, m))
                except:
                    pass

print(f"Found {len(found)} markdown files modified today:")
for p, m in found:
    print(f"{p} ({m})")

