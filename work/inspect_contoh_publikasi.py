import pypdf
import os
import glob
import re

files = glob.glob("contoh publikasi/*")

print(f"Total files found: {len(files)}")

for fpath in files:
    fname = os.path.basename(fpath)
    print("=" * 60)
    print(f"FILE: {fname}")
    if fpath.endswith(".pdf"):
        try:
            reader = pypdf.PdfReader(fpath)
            print(f"Pages: {len(reader.pages)}")
            full_text = ""
            for idx, page in enumerate(reader.pages):
                txt = page.extract_text() or ""
                full_text += f"\n--- Page {idx+1} ---\n" + txt
            
            # Find URLs
            urls = re.findall(r'https?://[^\s<>"]+|www\.[^\s<>"]+', full_text)
            # Find common platforms
            platforms = []
            lower_txt = full_text.lower()
            for p in ['kompasiana', 'kumparan', 'medium', 'republika', 'retizen', 'researchgate', 'zenodo', 'osf', 'scribd', 'issuu', 'detik', 'tribun', 'times indonesia', 'geotimes', 'qureta', 'kaskus', 'idntimes']:
                if p in lower_txt:
                    platforms.append(p)
            
            print(f"Detected platforms: {platforms}")
            print(f"Detected URLs: {urls[:5]}")
            # Print sample text (first 300 chars)
            lines = [l.strip() for l in full_text.split("\n") if l.strip()]
            print("Snippet (first 5 lines):")
            for l in lines[:5]:
                print("  ", l[:100])
        except Exception as e:
            print("Error reading PDF:", e)
    else:
        print("Image file:", fname)

