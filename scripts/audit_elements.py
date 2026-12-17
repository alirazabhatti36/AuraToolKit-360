import os
import re
import glob
import sys

sys.stdout.reconfigure(encoding='utf-8')

html_files = [f for f in glob.glob('**/*.html', recursive=True) if not f.startswith('.') and 'node_modules' not in f]

print(f"Total HTML files found: {len(html_files)}")

# 1. FAQ Question Marks
faq_qm_files = []
for f in html_files:
    try:
        content = open(f, 'r', encoding='utf-8').read()
        if '❓' in content:
            faq_qm_files.append(f)
    except Exception as e:
        pass

print(f"Files containing emoji ❓: {len(faq_qm_files)}")
if faq_qm_files:
    print("Files with ❓:", faq_qm_files[:10])

# 2. Header logo
has_new_header_logo = []
missing_header_logo = []
for f in html_files:
    try:
        content = open(f, 'r', encoding='utf-8').read()
        if '<header' in content or '<nav class="navbar"' in content:
            if 'auratoolkit-logo.png' in content:
                has_new_header_logo.append(f)
            else:
                missing_header_logo.append(f)
    except Exception as e:
        pass

print(f"Header with new logo: {len(has_new_header_logo)}, Missing new header logo: {len(missing_header_logo)}")
if missing_header_logo:
    print("Files missing new header logo:", missing_header_logo)

# 3. Footer logo
has_new_footer_logo = []
missing_footer_logo = []
for f in html_files:
    try:
        content = open(f, 'r', encoding='utf-8').read()
        if '<footer' in content:
            if 'auratoolkit-logo-white-text.png' in content:
                has_new_footer_logo.append(f)
            else:
                missing_footer_logo.append(f)
    except Exception as e:
        pass

print(f"Footer with new white-text logo: {len(has_new_footer_logo)}, Missing new footer logo: {len(missing_footer_logo)}")
if missing_footer_logo:
    print("Files missing new footer logo:", missing_footer_logo)

# 4. Check dropdowns in navbar
has_dropdowns = []
missing_dropdowns = []
for f in html_files:
    try:
        content = open(f, 'r', encoding='utf-8').read()
        if '<nav class="navbar"' in content:
            if 'nav-item-dropdown' in content:
                has_dropdowns.append(f)
            else:
                missing_dropdowns.append(f)
    except Exception as e:
        pass

print(f"Navbars with dropdowns: {len(has_dropdowns)}, Missing dropdowns: {len(missing_dropdowns)}")
if missing_dropdowns:
    print("Files missing navbar dropdowns:", missing_dropdowns[:10])

# 5. Check aura-fx.js & aura-fx.css presence
has_aura_fx = []
missing_aura_fx = []
for f in html_files:
    try:
        content = open(f, 'r', encoding='utf-8').read()
        if 'aura-fx.css' in content and 'aura-fx.js' in content:
            has_aura_fx.append(f)
        else:
            missing_aura_fx.append(f)
    except Exception as e:
        pass

print(f"Files with aura-fx CSS/JS: {len(has_aura_fx)}, Missing aura-fx: {len(missing_aura_fx)}")
if missing_aura_fx:
    print("Sample files missing aura-fx:", missing_aura_fx[:10])
