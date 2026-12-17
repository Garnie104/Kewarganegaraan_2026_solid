import csv, glob, os
from collections import Counter

file_path = [f for f in glob.glob('work/**/*.csv', recursive=True) if os.path.isfile(f)][0]

with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
    reader = csv.reader(f)
    rows = list(reader)

headers = rows[0]
data = rows[1:]
n = len(data)

print(f"==================================================")
print(f"ANALISIS SURVEI PKN: TRANSPARANSI DONASI ORMAWA")
print(f"Total Responden: {n}")
print(f"==================================================\n")

for col_idx, col_name in enumerate(headers):
    vals = [r[col_idx].strip() for r in data if len(r) > col_idx and r[col_idx].strip()]
    counts = Counter(vals)
    print(f"--- [Kolom {col_idx}] {col_name} ---")
    
    # Check if numerical (Likert 1-5)
    is_numeric = all(v.isdigit() for v in vals if v)
    if is_numeric and vals:
        nums = [int(v) for v in vals]
        avg = sum(nums) / len(nums)
        # Likert agree (4 & 5)
        agree_count = sum(1 for v in nums if v in [4, 5])
        agree_pct = (agree_count / len(nums)) * 100
        print(f"  Rata-rata Skala (1-5): {avg:.2f}")
        print(f"  Responden Setuju/Sangat Setuju (Skala 4-5): {agree_count}/{len(nums)} ({agree_pct:.1f}%)")
        for k in sorted(counts.keys(), key=lambda x: int(x)):
            pct = (counts[k] / len(vals)) * 100
            print(f"    Skala {k}: {counts[k]} ({pct:.1f}%)")
    else:
        for k, cnt in counts.most_common():
            pct = (cnt / len(vals)) * 100 if len(vals) > 0 else 0
            if col_idx == 12: # Saran
                print(f"    - \"{k}\"")
            else:
                print(f"    - {k}: {cnt} ({pct:.1f}%)")
    print()

