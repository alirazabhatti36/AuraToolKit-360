import glob
import os
import re

def comprehensive_responsiveness_audit():
    html_files = glob.glob('**/*.html', recursive=True)
    
    issues = {
        'missing_viewport': [],
        'unwrapped_tables': [],
        'fixed_large_width_inline': [],
        'missing_img_responsive': []
    }
    
    table_regex = re.compile(r'<table[^>]*>(.*?)</table>', re.DOTALL | re.IGNORECASE)
    img_regex = re.compile(r'<img[^>]*>', re.IGNORECASE)
    
    for f in html_files:
        if 'node_modules' in f or '.git' in f or 'aura_hrm_saas' in f or 'scratch' in f:
            continue
            
        with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
            content = fp.read()
            
        # 1. Viewport check
        if 'name="viewport"' not in content and "name='viewport'" not in content:
            issues['missing_viewport'].append(f)
            
        # 2. Check unwrapped tables
        # Find all <table> occurrences and see if they are wrapped in an overflow container
        for m in table_regex.finditer(content):
            start = m.start()
            # check the 250 characters before <table>
            prefix = content[max(0, start - 250):start]
            if 'overflow-x' not in prefix and 'table-responsive' not in prefix and 'overflow' not in prefix:
                issues['unwrapped_tables'].append(f)
                break
                
        # 3. Check inline fixed width > 380px without max-width
        inline_widths = re.findall(r'style="[^"]*width:\s*([4-9]\d{2}|1\d{3})px[^"]*"', content)
        for w in inline_widths:
            # Check if max-width: 100% is also present in that style attribute
            issues['fixed_large_width_inline'].append((f, w))

    print(f"=== COMPREHENSIVE RESPONSIVENESS AUDIT ===")
    print(f"Total HTML files analyzed: {len(html_files)}")
    print(f"Missing viewport meta tag: {len(issues['missing_viewport'])}")
    for f in issues['missing_viewport']:
        print(f"  - {f}")
        
    print(f"Potentially unwrapped tables: {len(issues['unwrapped_tables'])}")
    for f in issues['unwrapped_tables']:
        print(f"  - {f}")
        
    print(f"Inline fixed large widths (>380px): {len(issues['fixed_large_width_inline'])}")
    for f, w in issues['fixed_large_width_inline'][:10]:
        print(f"  - {f}: {w}px")

if __name__ == '__main__':
    comprehensive_responsiveness_audit()
