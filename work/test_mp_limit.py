import os
from PIL import Image

src = 'dokumen fix/Poster_Transparansi_Pengelolaan_Donasi.png'
img = Image.open(src)
w, h = img.size

# Let's test widths: 3000, 2800, 2500
# Target: MegaPixels < 18 MP and File size < 4 MB
for target_w in [3000, 2800, 2400]:
    target_h = int(h * (target_w / w))
    mp = (target_w * target_h) / 1_000_000
    resized = img.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    # JPG at Quality 92 and 90
    for q in [92, 90]:
        out_jpg = f"work/poster_{target_w}_q{q}.jpg"
        resized.save(out_jpg, format="JPEG", quality=q, optimize=True)
        size_mb = os.path.getsize(out_jpg) / (1024 * 1024)
        print(f"JPG {target_w}x{target_h} ({mp:.1f} MP) Q={q}: {size_mb:.2f} MB")
        
    # PNG
    out_png = f"work/poster_{target_w}.png"
    # only test PNG for target_w <= 2000
    if target_w <= 2000:
        resized.save(out_png, format="PNG", optimize=True)
        size_mb = os.path.getsize(out_png) / (1024 * 1024)
        print(f"PNG {target_w}x{target_h} ({mp:.1f} MP): {size_mb:.2f} MB")

