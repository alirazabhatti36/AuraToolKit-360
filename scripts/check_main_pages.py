import re

main_pages = [
    'index.html',
    'converter/index.html',
    'resume-cv-maker/index.html',
    'cover-letter-maker/index.html',
    'resume-score-checker/index.html',
    'hr-helper/index.html',
    'blogs/index.html',
    'about/index.html',
    'contact/index.html',
    'privacy/index.html',
    'terms/index.html',
    'disclaimer/index.html'
]

for p in main_pages:
    try:
        with open(p, 'r', encoding='utf-8') as f:
            c = f.read()
        media_queries = re.findall(r'@media[^{]+', c)
        has_nav_drawer = 'mobile-nav' in c or 'nav-drawer' in c or 'drawer' in c or 'hamburger' in c or 'sidebar' in c
        print(f"=== {p} ===")
        print(f"  Media queries count: {len(media_queries)}")
        print(f"  Sample breakpoints: {[m.strip() for m in media_queries[:3]]}")
        print(f"  Has mobile drawer/hamburger: {has_nav_drawer}")
    except Exception as e:
        print(f"Error reading {p}: {e}")
