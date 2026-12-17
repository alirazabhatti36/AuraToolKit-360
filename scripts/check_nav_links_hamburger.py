import glob

files = glob.glob('**/*.html', recursive=True)
uses_nav_links_with_hamburger = []

for f in files:
    if 'node_modules' in f or '.git' in f or 'aura_hrm_saas' in f or 'scratch' in f:
        continue
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        c = fp.read()
    if 'nav-hamburger' in c:
        has_nav_center = 'class="nav-center"' in c or "class='nav-center'" in c
        has_nav_links = '<div class="nav-links"' in c or "<div class='nav-links'" in c
        if has_nav_links and not has_nav_center:
            uses_nav_links_with_hamburger.append(f)

print(f"Pages with hamburger using nav-links: {len(uses_nav_links_with_hamburger)}")
for p in uses_nav_links_with_hamburger:
    print(" ", p)
