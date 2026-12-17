import glob
import os

files = glob.glob('converter/*/index.html')
print(f"Total converter tool pages: {len(files)}")

categories = {
    'has_hamburger': [],
    'has_overflow_nav': [],
    'has_media_no_nav': [],
    'no_media_at_all': []
}

for f in sorted(files):
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        c = fp.read()
    if 'nav-hamburger' in c or 'hamburger' in c:
        categories['has_hamburger'].append(f)
    elif '@media' in c and 'overflow-x' in c and '.nav-links' in c:
        categories['has_overflow_nav'].append(f)
    elif '@media' in c:
        categories['has_media_no_nav'].append(f)
    else:
        categories['no_media_at_all'].append(f)

for k, v in categories.items():
    print(f"\n--- {k} ({len(v)}) ---")
    for item in v:
        print(f"  {item}")
