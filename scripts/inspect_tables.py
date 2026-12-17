import re

files_to_check = [
    'blogs/canva-vs-ats-resume-builder-guide/index.html',
    'blogs/how-to-build-objective-candidate-scorecard/index.html',
    'blogs/passport-photo-size-guidelines-digital-maker/index.html',
    'blogs/resume-length-rules-one-page-vs-two-pages-2026/index.html',
    'blogs/top-ats-friendly-fonts-and-margins-guide/index.html',
    'blogs/why-client-side-file-conversion-matters-for-privacy/index.html',
    'converter/passport-photo-maker/index.html',
    'converter/resize-signature/index.html',
    'converter/word-to-pdf/index.html'
]

for f in files_to_check:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    print(f"=== {f} ===")
    for m in re.finditer(r'<table[^>]*>', c):
        start = m.start()
        print("  BEFORE TABLE:", repr(c[max(0, start-120):start]))
        print("  TABLE TAG:", repr(m.group(0)))
