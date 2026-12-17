import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
base_dir = r"c:\Users\Ali Raza Bhatti\Desktop\AuraToolKit 360"

# Target pattern: Any atk-ad-container block including preceding comment if present
pattern = re.compile(
    r'(?:[ \t]*<!--\s*AuraToolkit360\s*-\s*Compliant\s*AdSense[^\n]*-->\s*)?'
    r'[ \t]*<div\s+class=["\']atk-ad-container["\'][^>]*>.*?'
    r'<ins\s+class=["\']adsbygoogle["\'][^>]*>.*?</ins>.*?'
    r'<script>.*?</script>\s*</div>\s*',
    re.DOTALL | re.IGNORECASE
)

updated = []
for root, dirs, files in os.walk(base_dir):
    if any(ex in root for ex in [".git", "node_modules", "aura_hrm_saas", ".gemini", "scratch"]):
        continue
    for f in files:
        if f.endswith(".html"):
            p = os.path.join(root, f)
            with open(p, "r", encoding="utf-8", errors="ignore") as fp:
                c = fp.read()
            if "atk-ad-container" in c:
                new_c = pattern.sub("", c)
                if new_c != c:
                    with open(p, "w", encoding="utf-8") as fp:
                        fp.write(new_c)
                    rel = os.path.relpath(p, base_dir).replace("\\", "/")
                    updated.append(rel)

print(f"Successfully cleaned dummy ad containers from {len(updated)} files:")
for u in updated:
    print("  -", u)
