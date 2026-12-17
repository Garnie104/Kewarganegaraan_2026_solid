import os
from PIL import Image

src = 'dokumen fix/Poster_Transparansi_Pengelolaan_Donasi.png'
img = Image.open(src)
w, h = img.size

# Target strictly under 4 MB (under 4,194,304 bytes, ideal ~3.8 MB - 3.9 MB)
# 1. JPEG version at full original resolution (4420 x 6250)
for q in [94, 93]:
    out_jpg = f"work/poster_compressed_fullres_q{q}.jpg"
    img.save(out_jpg, format="JPEG", quality=q, optimize=True, subsampling=0)
    size_mb = os.path.getsize(out_jpg) / (1024 * 1024)
    print(f"JPEG full-res Q={q} subsampling=0: {size_mb:.2f} MB ({os.path.getsize(out_jpg)} bytes)")

# 2. PNG version (crisp text, lossless, target ~3.8 MB)
# Let's test widths: 1800, 1750, 1700
for target_w in [1800, 1750, 1700]:
    target_h = int(h * (target_w / w))
    resized = img.resize((target_w, target_h), Image.Resampling.LANCZOS)
    out_png = f"work/poster_compressed_{target_w}.png"
    resized.save(out_png, format="PNG", optimize=True)
    size_mb = os.path.getsize(out_png) / (1024 * 1024)
    print(f"PNG {target_w}x{target_h}: {size_mb:.2f} MB ({os.path.getsize(out_png)} bytes)")

