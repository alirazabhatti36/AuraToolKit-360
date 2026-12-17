import glob
import re

files = glob.glob('converter/*/index.html')
print(f"Total converter pages: {len(files)}")

report = []
for f in files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        c = fp.read()
    mq = re.findall(r'@media[^{]+', c)
    has_hamburger_html = 'nav-hamburger' in c or 'hamburger' in c
    has_hamburger_css = '@media' in c and ('.nav-hamburger' in c[c.find('@media'):] or 'nav-links' in c[c.find('@media'):])
    report.append({
        'file': f,
        'mq_count': len(mq),
        'mq_list': [m.strip() for m in mq],
        'has_hamburger_html': has_hamburger_html,
        'has_hamburger_css': has_hamburger_css
    })

print("\n--- Pages with ZERO media queries ---")
for r in report:
    if r['mq_count'] == 0:
        print(f"  {r['file']} (hamburger_html={r['has_hamburger_html']})")

print("\n--- Pages with hamburger HTML but NO hamburger CSS in @media ---")
for r in report:
    if r['has_hamburger_html'] and not r['has_hamburger_css']:
        print(f"  {r['file']} (mq_count={r['mq_count']})")
