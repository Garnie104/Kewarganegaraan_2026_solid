import os
from PIL import Image

src = 'dokumen fix/Poster_Transparansi_Pengelolaan_Donasi.png'
img = Image.open(src)
w, h = img.size
print(f"Original: {w}x{h}, {os.path.getsize(src)/(1024*1024):.2f} MB")

# Test 1: Keep high res PNG with optimization
# Let's find target width that results in ~3.7 - 3.9 MB PNG
for target_w in [3200, 2800, 2500, 2200]:
    target_h = int(h * (target_w / w))
    resized = img.resize((target_w, target_h), Image.Resampling.LANCZOS)
    out_path = f"work/test_poster_{target_w}.png"
    resized.save(out_path, format="PNG", optimize=True)
    size_mb = os.path.getsize(out_path) / (1024 * 1024)
    print(f"PNG {target_w}x{target_h}: {size_mb:.2f} MB")

# Test 2: High quality JPG (quality 92, 95, 98) at original or near original res
for q in [98, 95, 92]:
    out_path = f"work/test_poster_q{q}.jpg"
    img.save(out_path, format="JPEG", quality=q, optimize=True)
    size_mb = os.path.getsize(out_path) / (1024 * 1024)
    print(f"JPEG original res Q={q}: {size_mb:.2f} MB")

