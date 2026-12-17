import re

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

for m in re.finditer(r'style=["\'][^"\']*width:\s*680px[^"\']*["\']', c):
    print("Found in index.html:", m.group(0))

with open('resume-cv-maker.html', 'r', encoding='utf-8') as f:
    c2 = f.read()

for m in re.finditer(r'style=["\'][^"\']*width:\s*(?:780|820|760|750)px[^"\']*["\']', c2):
    print("Found in resume-cv-maker.html:", m.group(0))
