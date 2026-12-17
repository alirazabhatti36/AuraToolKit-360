import glob
import re

all_html = glob.glob('**/*.html', recursive=True)
nav_classes = set()

for f in all_html:
    if 'node_modules' in f or '.git' in f or 'aura_hrm_saas' in f or 'scratch' in f:
        continue
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        c = fp.read()
    if 'nav-hamburger' in c:
        matches = re.findall(r'<div\s+class=["\']([^"\']*nav[^"\']*)["\']', c)
        for m in matches:
            for cls in m.split():
                if 'nav' in cls:
                    nav_classes.add(cls)

print('Nav classes in pages with hamburger:')
for nc in sorted(nav_classes):
    print(' ', nc)
