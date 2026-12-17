import glob
import re

def audit_small_screen_overflow():
    html_files = glob.glob('**/*.html', recursive=True)
    potential_overflows = []
    
    # We look for styles or CSS classes having min-width > 360px without max-width
    min_width_regex = re.compile(r'min-width\s*:\s*([4-9]\d{2}|1\d{3})px', re.IGNORECASE)
    
    for f in html_files:
        if 'node_modules' in f or '.git' in f or 'aura_hrm_saas' in f or 'scratch' in f:
            continue
        with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
            content = fp.read()
            
        matches = min_width_regex.findall(content)
        if matches:
            # Check context of matches
            for m in min_width_regex.finditer(content):
                val = m.group(1)
                start = max(0, m.start() - 60)
                end = min(len(content), m.end() + 60)
                snippet = content[start:end].replace('\n', ' ')
                # If it's inside a media query min-width (like @media (min-width: 768px)), that's NOT an element width!
                if '@media' in snippet:
                    continue
                potential_overflows.append((f, val, snippet))
                
    print(f"Total potential overflow snippets found: {len(potential_overflows)}")
    for f, val, snip in potential_overflows[:15]:
        print(f"\n[{f}] min-width: {val}px -> {snip}")

if __name__ == '__main__':
    audit_small_screen_overflow()
