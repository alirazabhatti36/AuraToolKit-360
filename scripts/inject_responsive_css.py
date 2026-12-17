import os

RESPONSIVE_CSS = """
        /* ==========================================================================
           RESPONSIVE DESIGN (Mobile, Tablet, Laptop, Desktop)
           ========================================================================== */
        @media (max-width: 1024px) {
            .container {
                max-width: 95%;
                padding: 2rem 1.25rem;
            }
        }
        @media (max-width: 860px) {
            .navbar {
                padding: 0.65rem 1rem !important;
            }
            .nav-container {
                flex-direction: column !important;
                align-items: stretch !important;
                gap: 0.6rem !important;
            }
            .nav-links {
                display: flex !important;
                overflow-x: auto !important;
                -webkit-overflow-scrolling: touch !important;
                padding-bottom: 4px !important;
                scrollbar-width: none !important;
                width: 100% !important;
                justify-content: flex-start !important;
                gap: 0.35rem !important;
            }
            .nav-links::-webkit-scrollbar {
                display: none !important;
            }
            .nav-links a {
                white-space: nowrap !important;
                font-size: 0.82rem !important;
                padding: 0.4rem 0.65rem !important;
                flex-shrink: 0 !important;
            }
            .container {
                padding: 1.5rem 1rem !important;
            }
            .page-header h1 {
                font-size: 1.85rem !important;
            }
            .page-header p {
                font-size: 0.95rem !important;
            }
            .tool-card {
                padding: 1.6rem 1rem !important;
                border-radius: 18px !important;
                margin-bottom: 2rem !important;
            }
            .info-card {
                padding: 1.5rem 1.1rem !important;
                border-radius: 16px !important;
            }
            .footer-inner {
                flex-direction: column !important;
                text-align: center !important;
                gap: 1.2rem !important;
            }
            .footer-links {
                justify-content: center !important;
                flex-wrap: wrap !important;
                gap: 0.8rem 1.2rem !important;
            }
            .specs-table, table {
                font-size: 0.85rem !important;
            }
        }
        @media (max-width: 480px) {
            .page-header h1 {
                font-size: 1.5rem !important;
                letter-spacing: -0.5px !important;
            }
            .page-header p {
                font-size: 0.88rem !important;
            }
            .file-upload-box {
                padding: 1.8rem 1rem !important;
            }
            .file-upload-box .title {
                font-size: 1.05rem !important;
            }
            .btn-convert {
                font-size: 0.95rem !important;
                padding: 0.85rem 1.2rem !important;
                width: 100% !important;
                max-width: 100% !important;
            }
            .steps-grid {
                grid-template-columns: 1fr !important;
            }
            .related-grid {
                grid-template-columns: 1fr !important;
            }
            .logo {
                font-size: 1.2rem !important;
            }
            .logo-symbol {
                width: 32px !important;
                height: 32px !important;
            }
        }
"""

TARGET_FILES = [
    'converter/add-page-numbers/index.html',
    'converter/add-watermark/index.html',
    'converter/csv-to-json/index.html',
    'converter/delete-pages/index.html',
    'converter/docx-to-txt/index.html',
    'converter/excel-to-csv/index.html',
    'converter/extract-pages/index.html',
    'converter/flip-image/index.html',
    'converter/image-to-pdf/index.html',
    'converter/jpg-to-png/index.html',
    'converter/json-formatter/index.html',
    'converter/json-to-csv/index.html',
    'converter/lock-pdf/index.html',
    'converter/pdf-to-image/index.html',
    'converter/pdf-to-txt/index.html',
    'converter/png-to-jpg/index.html',
    'converter/rotate-pdf/index.html',
    'converter/rtf-to-docx/index.html',
    'converter/svg-to-png/index.html',
    'converter/txt-to-pdf/index.html',
    'converter/unlock-pdf/index.html',
    'converter/webp-to-png/index.html',
    'converter/word-to-html/index.html'
]

def apply_responsive_css():
    updated = 0
    for path in TARGET_FILES:
        if not os.path.exists(path):
            print(f"Warning: {path} not found")
            continue
            
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        if 'RESPONSIVE DESIGN (Mobile, Tablet, Laptop, Desktop)' in content:
            print(f"Already applied: {path}")
            continue
            
        # Find </style>
        style_close_idx = content.find('</style>')
        if style_close_idx == -1:
            print(f"No </style> tag in {path}")
            continue
            
        new_content = content[:style_close_idx] + RESPONSIVE_CSS + "\n    " + content[style_close_idx:]
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        updated += 1
        print(f"Updated: {path}")
        
    print(f"\nDone! Updated {updated} files.")

if __name__ == '__main__':
    apply_responsive_css()
