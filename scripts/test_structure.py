import os

base_dir = r"c:\Users\Ali Raza Bhatti\Desktop\AuraToolKit 360\converter"
slugs = [
    'rotate-pdf', 'lock-pdf', 'unlock-pdf', 'add-watermark', 'delete-pages', 'extract-pages',
    'add-page-numbers', 'pdf-to-image', 'pdf-to-txt', 'rtf-to-docx', 'txt-to-pdf', 'docx-to-txt',
    'excel-to-csv', 'word-to-html', 'csv-to-json', 'json-to-csv', 'json-formatter', 'flip-image',
    'jpg-to-png', 'png-to-jpg', 'webp-to-png', 'svg-to-png', 'image-to-pdf', 'emi-calculator',
    'watermark-image', 'bmi-calculator', 'percentage-calculator', 'merge-photo-signature',
    'resize-image', 'zakat-calculator'
]

for s in slugs:
    p = os.path.join(base_dir, s, "index.html")
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            c = f.read()
        has_info_sec = '<section class="info-section">' in c
        has_info_card = '<div class="info-card">' in c
        print(f"{s:25s} -> info_sec: {has_info_sec}, info_card: {has_info_card}")
    else:
        print(f"{s:25s} -> NOT FOUND")
