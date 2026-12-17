import os
import re

base_dir = r"c:\Users\Ali Raza Bhatti\Desktop\AuraToolKit 360"

# 1. Update resume-ats/index.html
p_ats = os.path.join(base_dir, "resume-ats", "index.html")
if os.path.exists(p_ats):
    with open(p_ats, "r", encoding="utf-8") as f:
        c = f.read()
    c = re.sub(r'<meta\s+name=["\']robots["\'][^>]*>', '<meta name="robots" content="noindex,nofollow">', c)
    c = re.sub(r'\s*<meta\s+name=["\']google-adsense-account["\'][^>]*>', '', c)
    c = re.sub(r'\s*<script[^>]*pagead2\.googlesyndication\.com[^>]*></script>', '', c)
    c = re.sub(r'\s*<script[^>]*tracking-consent\.js[^>]*></script>', '', c)
    with open(p_ats, "w", encoding="utf-8") as f:
        f.write(c)
    print("Updated resume-ats/index.html")

# 2. Update widget.html and resume-score-checker/widget/index.html to noindex,nofollow
widget_files = [
    os.path.join(base_dir, "widget.html"),
    os.path.join(base_dir, "resume-score-checker", "widget", "index.html")
]
for wf in widget_files:
    if os.path.exists(wf):
        with open(wf, "r", encoding="utf-8") as f:
            c = f.read()
        if '<meta name="robots"' in c:
            c = re.sub(r'<meta\s+name=["\']robots["\'][^>]*>', '<meta name="robots" content="noindex,nofollow">', c)
        else:
            c = c.replace("<head>", '<head>\n  <meta name="robots" content="noindex,nofollow">', 1)
        with open(wf, "w", encoding="utf-8") as f:
            f.write(c)
        print(f"Set noindex,nofollow on {os.path.relpath(wf, base_dir)}")

# 3. Update saas pages (login, app, admin, subscribe) to noindex,nofollow
saas_private = [
    os.path.join(base_dir, "saas", "login", "index.html"),
    os.path.join(base_dir, "saas", "app", "index.html"),
    os.path.join(base_dir, "saas", "admin", "license.html"),
    os.path.join(base_dir, "saas", "subscribe", "index.html")
]
for sp in saas_private:
    if os.path.exists(sp):
        with open(sp, "r", encoding="utf-8") as f:
            c = f.read()
        if '<meta name="robots"' in c:
            c = re.sub(r'<meta\s+name=["\']robots["\'][^>]*>', '<meta name="robots" content="noindex,nofollow">', c)
        else:
            c = c.replace("<head>", '<head>\n    <meta name="robots" content="noindex,nofollow">', 1)
        with open(sp, "w", encoding="utf-8") as f:
            f.write(c)
        print(f"Set noindex,nofollow on {os.path.relpath(sp, base_dir)}")

print("Done fixing special pages.")
