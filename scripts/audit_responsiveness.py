import glob
import os
import re

def audit():
    html_files = glob.glob('**/*.html', recursive=True)
    print(f"Total HTML files found: {len(html_files)}")
    
    missing_viewport = []
    converter_missing_media = []
    fixed_width_suspects = []
    
    for f in html_files:
        if 'node_modules' in f or '.git' in f:
            continue
        with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
            content = fp.read()
            
        if 'viewport' not in content:
            missing_viewport.append(f)
            
        if f.startswith('converter') and f.count(os.sep) >= 2:
            if '@media' not in content:
                converter_missing_media.append(f)
                
        # Look for suspicious fixed widths like width: 900px, width: 1200px without max-width
        # or min-width > 400px
        matches = re.findall(r'(?:min-width|width)\s*:\s*([4-9]\d{2}|1\d{3})px', content)
        if matches:
            fixed_width_suspects.append((f, set(matches)))
            
    print(f"Files missing viewport: {len(missing_viewport)}")
    for f in missing_viewport:
        print(f"  - {f}")
        
    print(f"Converter subpages missing @media: {len(converter_missing_media)}")
    for f in converter_missing_media[:10]:
        print(f"  - {f}")
        
    print(f"Files with hardcoded large pixel widths: {len(fixed_width_suspects)}")

if __name__ == '__main__':
    audit()
