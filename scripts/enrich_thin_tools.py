# -*- coding: utf-8 -*-
"""
AuraToolkit360 - Deep Content & Value Enrichment Engine
Replaces repetitive programmatic boilerplate with rich, high-value,
format-specific educational guides, technical architectures, and in-depth FAQs.
Preserves 100% of tool functionality, forms, and client-side processing scripts.
"""

import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
base_dir = r"c:\Users\Ali Raza Bhatti\Desktop\AuraToolKit 360\converter"

# Dictionary of tailored content for the 23 catalog tools
TOOL_CONTENT_23 = {
    "rotate-pdf": {
        "title": "Permanent In-Browser PDF Page Rotation & Orientation Guide",
        "intro": "Rotating PDF pages online often frustrates users when changes appear temporary or when document quality is degraded through raster recompression. AuraToolkit360 executes non-destructive rotation directly on the PDF Object Model via PDF-Lib in your browser memory.",
        "p1": "Every PDF page contains an internal dictionary entry named <code>/Rotate</code> that specifies its visual display angle in degrees (0, 90, 180, or 270) relative to the default coordinate space. When you rotate a PDF using AuraToolkit360, our engine adjusts this rotation matrix directly without converting vector text, embedded TrueType/OpenType fonts, or high-resolution images into raster pixels.",
        "steps": [
            ("1. Upload PDF", "Select your PDF file from your device. Documents of any page count are handled locally within your browser sandbox."),
            ("2. Select Angle", "Choose between 90° Clockwise, 180° Half-Turn (ideal for inverted document feeds), or 270° Counter-Clockwise."),
            ("3. Instant Save", "The modified coordinate matrix is written into a clean PDF stream and saved directly to your local downloads.")
        ],
        "table_title": "PDF Orientation Technical Comparison",
        "table": [
            ("Transformation Method", "PDF-Lib /Rotate Matrix Manipulation", "Canvas Rasterization (Low-Quality Converters)"),
            ("Text Selectability", "100% Preserved (Searchable vector text)", "Lost (Flattened into static bitmap images)"),
            ("File Size Impact", "Negligible (Only dictionary metadata updated)", "Inflated (Up to 5x larger due to raster tiles)"),
            ("Permanent Fix", "Yes across all Adobe, Apple, Chrome viewers", "Varies by viewer implementation")
        ],
        "faqs": [
            ("Does rotating the PDF reduce text sharpness or image quality?", "No. Rotating alters only the internal orientation metadata matrix in the PDF stream. Zero loss of vector text sharpness, font hinting, or bitmap fidelity occurs."),
            ("Will the rotation stay permanent when emailed or printed?", "Yes. The updated /Rotate property is permanently baked into the PDF document dictionary according to ISO 32000-1 specifications, ensuring identical orientation in Adobe Acrobat, Apple Preview, Google Chrome, and print drivers."),
            ("Can I fix documents scanned upside-down from automatic sheet feeders?", "Yes. Select the 180° Half-Turn option to flip inverted multi-page documents right-side up instantly."),
            ("Are my confidential documents uploaded to any remote server?", "Never. AuraToolkit360 operates on an absolute zero-knowledge security model. Your document bytes never leave your device.")
        ]
    },

    "lock-pdf": {
        "title": "Client-Side PDF Password Protection & Encryption Guide",
        "intro": "Protecting confidential financial statements, legal contracts, or HR employee records requires robust encryption that prevents unauthorized viewing while keeping the encryption process private.",
        "p1": "AuraToolkit360 applies industry-standard document encryption directly inside your browser sandbox. When you set a password, our engine initializes a standard PDF security handler that generates cryptographic cipher keys. All document streams, embedded attachments, and cross-reference tables are encrypted before the file is assembled.",
        "steps": [
            ("1. Select Document", "Choose the PDF file you wish to secure. The file is read strictly within your local browser memory."),
            ("2. Set Secure Password", "Enter a strong password comprising uppercase letters, numbers, and symbols for maximum entropy."),
            ("3. Instant Encryption", "The cryptographic engine encrypts object streams client-side and outputs your protected PDF immediately.")
        ],
        "table_title": "Encryption Security Standards",
        "table": [
            ("Security Handler", "Standard PDF Security (ISO 32000)", "Proprietary Cloud Encoders"),
            ("Server Exposure", "Zero (Keys generated in local memory)", "High (Password & file sent over network)"),
            ("Viewer Compatibility", "100% (Acrobat, macOS Preview, Foxit, Mobile)", "May require proprietary reader apps"),
            ("Protection Scope", "Full document binary encryption", "Often just superficial JavaScript gates")
        ],
        "faqs": [
            ("Can anyone open the encrypted PDF without the password?", "No. Standard PDF readers adhere to cryptographic validation. Without the exact password, the encrypted object streams cannot be decrypted."),
            ("Can AuraToolkit360 recover my password if I forget it?", "No. Because our tools operate with zero server tracking and zero-knowledge privacy, we never store or transmit your password. Be sure to record your password securely."),
            ("Does encrypting my PDF affect the layout or hyperlinks?", "No. Encryption affects only the binary storage layer. Once the correct password is provided in any reader, all formatting, hyperlinks, bookmarks, and vector typography appear exactly as originally designed."),
            ("Is there any limit on document size or page count?", "There are no arbitrary limits. Your computer's available RAM governs processing capacity, comfortably handling documents with hundreds of pages.")
        ]
    },

    "unlock-pdf": {
        "title": "Decrypting & Removing Passwords from Authorized PDF Documents",
        "intro": "When you have the authorized password for an encrypted PDF, repeatedly entering it every time you open, merge, or print the document becomes inconvenient. AuraToolkit360 unlocks the file permanently in your browser.",
        "p1": "When you supply the authorized password, our in-browser decryption engine verifies the file's hash against the PDF encryption dictionary. Once authenticated, the cryptographic cipher streams are decrypted, the security handler dictionary is cleanly detached, and a standard unencrypted PDF stream is written to your downloads.",
        "steps": [
            ("1. Select Locked PDF", "Upload your password-protected PDF. The file stays completely private inside your browser memory."),
            ("2. Enter Known Password", "Type the authorized password needed to decrypt the document's security handler."),
            ("3. Download Unlocked PDF", "Download a clean, unencrypted version that opens instantly without password prompts.")
        ],
        "table_title": "Authorized PDF Decryption Mechanics",
        "table": [
            ("Decryption Architecture", "Client-Side Cryptographic Validation", "Cloud Decryption Services"),
            ("Credential Transmission", "Zero (Password evaluated in local JS)", "Password transmitted over public internet"),
            ("Post-Unlock Access", "Direct viewing, printing, merging permitted", "Unrestricted access enabled"),
            ("Document Integrity", "Identical to original decrypted state", "Risk of re-compression artifacts")
        ],
        "faqs": [
            ("Can this tool bypass or crack unknown passwords?", "No. This tool is designed for legitimate document owners who have the password and need to remove the prompt for workflow convenience. You must provide the correct password."),
            ("Will removing the password degrade the PDF's quality?", "Not at all. Decryption merely removes the encryption wrapper around the existing streams. Images, fonts, and vector elements remain byte-for-byte identical."),
            ("Can I now print and edit the unlocked document?", "Yes. Decrypting removes both open-passwords and operational permissions restrictions, enabling free printing, copying, and page extraction in any standard viewer."),
            ("Are my passwords or files logged anywhere?", "Never. AuraToolkit360 does not operate backend database logging. Everything executes purely inside your device's memory.")
        ]
    },

    "add-watermark": {
        "title": "In-Browser PDF Watermarking & Brand Protection Guide",
        "intro": "Whether protecting intellectual property, marking proprietary proposals as 'CONFIDENTIAL', or stamping sample proofs as 'DRAFT', adding visible watermarks is essential for document governance.",
        "p1": "AuraToolkit360 injects customizable vector text watermark layers directly into each page's content stream. By rendering text at a standardized 45-degree diagonal angle with calibrated alpha transparency, your watermark remains clearly legible while ensuring underlying text and graphics remain readable.",
        "steps": [
            ("1. Select PDF File", "Choose the document you want to stamp. Multi-page documents of any size are supported."),
            ("2. Enter Watermark Text", "Specify custom text such as 'CONFIDENTIAL', 'SAMPLE', 'DO NOT COPY', or your company name."),
            ("3. Apply & Download", "The watermark is applied across all pages simultaneously and exported directly to your device.")
        ],
        "table_title": "Watermarking Comparison",
        "table": [
            ("Watermark Type", "Vector Stream Layer (AuraToolkit360)", "Flattened Bitmap Stamp"),
            ("Text Clarity", "Crisp at all zoom levels (Vector)", "Pixelated or blurry when zoomed"),
            ("Transparency Support", "Precise alpha channel blending", "Often creates harsh opaque white borders"),
            ("Document Safety", "100% Private in-browser processing", "Files uploaded to third-party servers")
        ],
        "faqs": [
            ("Can recipients easily erase the watermark?", "The watermark is embedded directly into the page content stream. While sophisticated PDF editors can modify streams, casual viewers and print outputs cannot remove or conceal the watermark."),
            ("Does watermarking increase file size significantly?", "No. Because vector text instructions are appended as lightweight font metrics and coordinates, the total file size increases by merely a few kilobytes."),
            ("Will the watermark cover up my document's text?", "Our default watermark uses semi-transparent alpha opacity (approx. 25-30%), allowing the underlying text and charts to remain readable through the stamp."),
            ("Can I apply watermarks to specific pages only?", "Our standard tool uniformly applies the watermark across all pages to ensure complete document governance and audit protection.")
        ]
    },

    "delete-pages": {
        "title": "Streamlined PDF Page Pruning & Pruning Architecture",
        "intro": "Scanners frequently inject unwanted blank pages, and draft reports often contain obsolete addendums that must be removed before client distribution. Prune unwanted pages cleanly without third-party software.",
        "p1": "AuraToolkit360 manipulates the PDF Page Tree hierarchy (<code>/Pages</code> and <code>/Kids</code> dictionaries). When you indicate pages to delete, our client-side engine prunes the corresponding page references and dereferences unused resources, writing a streamlined PDF file.",
        "steps": [
            ("1. Upload Document", "Select your multi-page PDF. The file is analyzed locally within your web browser."),
            ("2. Specify Pages to Remove", "Enter single page numbers or comma-separated lists (e.g., 2, 5, 8) corresponding to pages you want deleted."),
            ("3. Prune & Save", "Our engine prunes the specified nodes and delivers your condensed PDF in seconds.")
        ],
        "table_title": "Page Deletion Performance",
        "table": [
            ("Method", "PDF Tree Node Pruning (AuraToolkit360)", "Screen Capture / Print to PDF"),
            ("Bookmark Integrity", "Maintained for remaining pages", "Completely stripped"),
            ("Vector Text", "100% Preserved with original font tables", "Frequently downgraded or rasterized"),
            ("File Size Result", "Reduced proportionally to deleted pages", "May unpredictably inflate")
        ],
        "faqs": [
            ("Does deleting pages reduce the overall PDF file size?", "Yes. Pruning unreferenced page dictionaries and their associated raster graphics typically reduces the resulting document size substantially."),
            ("Can deleted pages be recovered from the exported PDF?", "No. The deleted page streams are omitted during re-serialization. The exported document contains only the retained pages."),
            ("What format should I use to specify pages?", "You can input single page numbers or comma-separated values (for example, '1, 3, 5'). Page numbering follows natural 1-based indexing."),
            ("Is there a limit on how many pages I can delete?", "No. You can remove as many pages as needed as long as at least one page remains in the final document.")
        ]
    },

    "extract-pages": {
        "title": "Precision PDF Page Extraction & Range Splitting Guide",
        "intro": "When dealing with extensive 100-page manuals, financial audits, or contracts, you often need only an isolated section or signature page. Extract precise ranges instantly into a standalone PDF document.",
        "p1": "Extracting pages with AuraToolkit360 copies the requested page object dictionaries, font subroutines, and media streams into an entirely fresh PDF container. The source file remains completely untouched on your device.",
        "steps": [
            ("1. Choose Source File", "Select the master PDF document from which you need to extract specific content."),
            ("2. Enter Target Range", "Specify page numbers or contiguous ranges such as '1-3' or '4, 7, 9'."),
            ("3. Generate Excerpt", "A newly synthesized PDF containing only your chosen pages is generated and downloaded.")
        ],
        "table_title": "Extraction Technical Highlights",
        "table": [
            ("Feature", "AuraToolkit360 In-Browser Extraction", "Generic Cloud Extractors"),
            ("Privacy", "Zero server uploads; 100% confidential", "Files uploaded and retained in cloud queues"),
            ("Font Preservation", "Embedded subset font tables copied intact", "Risk of missing glyphs or font substitution"),
            ("Speed", "Instantaneous client-side execution", "Slow upload and download latency")
        ],
        "faqs": [
            ("Will extracted pages keep their original quality?", "Yes. All vector typography, high-resolution photographs, form fields, and line art are transferred without re-compression or quality loss."),
            ("Can I extract non-contiguous pages like 2, 5, and 8 into one file?", "Yes. You can supply comma-separated page numbers or ranges, and all selected pages will be compiled seamlessly into your new PDF."),
            ("What happens to the original source file?", "Your original document is never modified or deleted. It remains safely on your computer while a new excerpt document is generated."),
            ("Can I extract pages from locked or encrypted PDFs?", "You must unlock the PDF first using our free Unlock PDF tool before extracting pages.")
        ]
    },

    "add-page-numbers": {
        "title": "Comprehensive PDF Document Pagination & Numbering Guide",
        "intro": "Formal legal briefs, academic dissertations, and executive corporate reports require standardized pagination. Add clean, professional page numbering to any PDF document in seconds.",
        "p1": "AuraToolkit360 uses precise typography coordinates via PDF-Lib to append dynamic page numbers across your document. You can position numbers at the bottom right, bottom center, or top right using industry-standard sans-serif typography with calibrated margins.",
        "steps": [
            ("1. Select PDF File", "Upload the document requiring pagination from your phone, tablet, or desktop."),
            ("2. Configure Placement", "Select your preferred position (Bottom-Right, Bottom-Center, or Top-Right) and numbering style."),
            ("3. Download Paged Document", "Our client-side engine calculates page counts, stamps every page, and provides an instant download.")
        ],
        "table_title": "Pagination Features & Specifications",
        "table": [
            ("Capability", "AuraToolkit360 Pagination", "Standard PDF Editors"),
            ("Numbering Format", "'Page X of Y' or single 'X' numbering", "Basic integer counters"),
            ("Font Hinting", "Clean, modern sans-serif typography", "Often limited to standard Courier"),
            ("Coordinate Safety", "Padded margins prevent content overlap", "Frequently clips or overlays text margins"),
            ("Privacy Protection", "100% Browser-based zero-knowledge", "Requires cloud account logins")
        ],
        "faqs": [
            ("Will the page numbers overlap existing headers or footers?", "Our engine positions page numbers with standard 20pt margin padding. For best results, ensure your source document has standard top or bottom margins."),
            ("Does it support 'Page X of Y' numbering format?", "Yes! You can choose between clean numeric digits or dynamic 'Page X of Y' format so readers know the total document length."),
            ("Can I paginate large eBooks or 200+ page contracts?", "Yes. In-browser WebAssembly processing handles hundreds of pages effortlessly within a matter of seconds."),
            ("Are fonts embedded permanently in the output PDF?", "Yes. The numbers are rendered using embedded vector fonts, guaranteeing identical appearance across all operating systems.")
        ]
    },

    "pdf-to-image": {
        "title": "High-Fidelity PDF to PNG & JPG Image Conversion",
        "intro": "Converting PDF pages into individual high-resolution image files is crucial for website embeds, social media presentations, and graphic design portfolios.",
        "p1": "AuraToolkit360 leverages PDF.js canvas rendering to rasterize vector PDF pages into crisp, pixel-perfect PNG or JPG images. By rendering pages at elevated DPI scaling factors, fine typography, vector charts, and embedded graphics remain sharp and legible.",
        "steps": [
            ("1. Select PDF", "Choose any single or multi-page PDF document to convert into image files."),
            ("2. Pick Format", "Choose PNG for lossless graphics and transparent elements, or JPG for photographs and smaller file sizes."),
            ("3. Export Images", "Single pages download directly, while multi-page documents are packaged into a convenient ZIP archive.")
        ],
        "table_title": "Raster Conversion Standards",
        "table": [
            ("Metric", "PNG Output", "JPG Output"),
            ("Compression Type", "Lossless (DEFLATE)", "Lossy Quantization (DCT)"),
            ("Ideal Use Case", "Text, charts, logos, diagrams", "Photographs, scanned physical pages"),
            ("Color Fidelity", "24-bit RGB + Alpha channel", "24-bit TrueColor RGB"),
            ("Download Packaging", "High-Resolution Image / ZIP", "Optimized Web Image / ZIP")
        ],
        "faqs": [
            ("What resolution are the converted images?", "Pages are rendered at high-DPI canvas resolutions (equivalent to 150–200 DPI), ensuring typography and fine linework remain sharp."),
            ("How do I download multiple pages?", "For multi-page documents, each page is converted sequentially and compiled into a single clean ZIP archive for one-click downloading."),
            ("Can I convert scanned PDFs into images?", "Yes! Scanned PDF pages are extracted and rendered directly into full-resolution images without loss."),
            ("Is there any watermark on the output images?", "None. AuraToolkit360 never inserts watermarks, promotional stamps, or restrictions on your converted files.")
        ]
    },

    "pdf-to-txt": {
        "title": "Clean Vector Text Extraction from PDF Documents",
        "intro": "Extracting clean raw text from PDF files is essential when feeding document content into AI models, spreadsheets, translation software, or text analysis pipelines.",
        "p1": "PDFs store text as coordinate-based glyph positioning operators (such as <code>Tj</code> and <code>TJ</code>) mapped to font encoding tables. AuraToolkit360 parses the document structure, translates glyph indexes into Unicode characters via <code>ToUnicode</code> CMaps, and outputs a formatted <code>.txt</code> file.",
        "steps": [
            ("1. Upload PDF", "Select the PDF file containing text you want to extract."),
            ("2. Parse Streams", "Our engine traverses each page's content stream, reconstructing words and paragraph breaks."),
            ("3. Download TXT", "Download your formatted UTF-8 plain text file ready for editing, search indexing, or AI processing.")
        ],
        "table_title": "Text Extraction Specifications",
        "table": [
            ("Feature", "AuraToolkit360 Text Extraction", "Standard Copy-Paste"),
            ("Character Encoding", "UTF-8 Normalized Unicode", "Often carries broken line breaks & ligatures"),
            ("Formatting Overhead", "Zero (Clean plain text stream)", "Messy formatting and broken tables"),
            ("Batch Capability", "Full multi-page extraction at once", "Manual page-by-page copy-paste required"),
            ("Privacy", "Zero cloud transmission", "May upload clipboard to cloud tools")
        ],
        "faqs": [
            ("Why do some PDFs produce garbled text?", "PDFs using custom non-standard font encodings without Unicode CMap tables may output unmapped characters. Standard searchable PDFs extract with 100% accuracy."),
            ("Does this tool perform OCR on scanned image PDFs?", "This tool extracts vector text embedded in the PDF. For scanned images of printed papers, use our dedicated Image to Text (OCR) tool."),
            ("Can I extract text from multi-page academic papers?", "Yes. It processes all pages sequentially and maintains paragraph separation throughout the document."),
            ("Is the output compatible with Microsoft Word and Notepad?", "Yes. The downloaded file is standard UTF-8 text, opening effortlessly in Notepad, VS Code, Word, and Google Docs.")
        ]
    },

    "rtf-to-docx": {
        "title": "Rich Text Format (.rtf) to Microsoft Word (.docx) Conversion",
        "intro": "Rich Text Format (RTF) was widely used for cross-platform interchange, but modern workflows demand the OpenXML (.docx) format supported by Office 365, Google Docs, and modern enterprise software.",
        "p1": "AuraToolkit360 parses RTF control words and token groups, mapping formatting tags (bold, italics, underline, paragraph justification, bullet lists, and font tables) into ISO/IEC 29500 compliant WordprocessingML. The output is a standard zipped OpenXML package ready for enterprise editing.",
        "steps": [
            ("1. Select RTF File", "Upload your legacy .rtf document from your computer or mobile device."),
            ("2. Parse Control Words", "Our in-browser parser maps RTF formatting tokens into modern WordprocessingML XML structures."),
            ("3. Download DOCX", "Download a clean Microsoft Word .docx document compatible with Word, LibreOffice, and Pages.")
        ],
        "table_title": "RTF vs DOCX Architectural Differences",
        "table": [
            ("Property", "Legacy RTF (.rtf)", "Modern DOCX (.docx)"),
            ("File Architecture", "Plain-text ASCII token stream", "Zipped XML package (OpenXML)"),
            ("Compression", "Uncompressed (Large file size)", "Deflate compressed (Compact file size)"),
            ("Modern Collaboration", "Limited support in cloud editors", "Full Google Docs & Office 365 support"),
            ("Security & Macros", "Vulnerable to legacy exploit vectors", "Standardized sandboxed XML structure")
        ],
        "faqs": [
            ("Will my text formatting and bold/italics be preserved?", "Yes. Standard text styling including bold, italics, font sizing, and paragraph alignments are cleanly translated into DOCX properties."),
            ("Can I open the resulting .docx in Google Docs?", "Yes. The output is 100% compliant with standard OpenXML specifications, opening seamlessly in Microsoft Word, Google Docs, Apple Pages, and LibreOffice."),
            ("Is this conversion performed securely?", "All parsing takes place locally inside your browser via client-side JavaScript. No document content is ever sent to external cloud servers."),
            ("Are there daily conversion limits?", "None. You can convert as many RTF documents as you need without any restrictions.")
        ]
    },

    "txt-to-pdf": {
        "title": "Plain Text (.txt) to Formatted PDF Converter Guide",
        "intro": "Plain text files lack standard print formatting and look rudimentary when shared with clients or professors. Convert raw notes, code logs, and transcripts into publication-ready PDF documents.",
        "p1": "AuraToolkit360 measures text glyph widths against standard page margins (A4 or US Letter format). Long lines are wrapped intelligently to prevent clipping, paragraph spacing is preserved, and pages are paginated dynamically with consistent typography.",
        "steps": [
            ("1. Upload Text File", "Select your .txt or code file. The file is read instantaneously in browser memory."),
            ("2. Layout Synthesis", "Our engine calculates line heights, character metrics, and page breaks automatically."),
            ("3. Download Print-Ready PDF", "Download your clean, read-only PDF file ready for distribution, printing, or archiving.")
        ],
        "table_title": "Text to PDF Layout Standards",
        "table": [
            ("Setting", "AuraToolkit360 Output", "Basic Print to PDF"),
            ("Page Size", "Standard ISO A4 (595 x 842 pt)", "Varies by printer setup"),
            ("Typography", "Crisp high-readability sans-serif font", "Default browser serif"),
            ("Word Wrapping", "Smart word boundary wrapping", "Risk of horizontal text clipping"),
            ("File Portability", "Identical layout on all mobile & desktop devices", "May reflow depending on viewer")
        ],
        "faqs": [
            ("Can readers copy text out of the generated PDF?", "Yes. The generated PDF uses standard vector text embedding, ensuring all text remains selectable, searchable, and copyable."),
            ("How does it handle long text documents?", "The engine calculates vertical page boundaries and automatically introduces clean page breaks, generating multi-page PDFs seamlessly."),
            ("Does it support UTF-8 special characters and symbols?", "Yes. Standard ASCII, Latin-extended characters, punctuation, and formatting symbols are supported."),
            ("Can I print the resulting PDF directly?", "Yes. The document is formatted to standard A4 printing dimensions with standard margin spacing suitable for office printers.")
        ]
    },

    "docx-to-txt": {
        "title": "Clean Text Extraction from Microsoft Word DOCX Files",
        "intro": "When preparing datasets for AI fine-tuning, training language models, or stripping proprietary formatting for text databases, extracting clean text from DOCX files is a routine necessity.",
        "p1": "Microsoft Word .docx files are zipped archives containing multiple XML descriptors, font tables, and styling sheets. AuraToolkit360 unzips the file in browser memory via JSZip and parses <code>word/document.xml</code>, extracting paragraph (<code>w:p</code>) and run (<code>w:r</code>) text nodes while discarding heavy XML metadata.",
        "steps": [
            ("1. Select Word DOCX", "Upload your Microsoft Word document. The file is analyzed strictly within your local device memory."),
            ("2. XML Node Extraction", "Our parser reads document.xml, extracts all text sequences, and reconstructs clean paragraph breaks."),
            ("3. Download Clean Text", "Download your streamlined .txt file stripped of bloated styling and ready for data workflows.")
        ],
        "table_title": "DOCX Extraction Highlights",
        "table": [
            ("Extraction Metric", "AuraToolkit360 Engine", "Manual Copy-Paste"),
            ("Speed", "Instantaneous client-side parsing", "Tedious multi-step manual selection"),
            ("Cleanliness", "No hidden style tags or control codes", "Carries clipboard formatting baggage"),
            ("Data Privacy", "100% Zero-knowledge in-browser", "Clipboard may sync with cloud history"),
            ("File Format", "Standard UTF-8 encoded .txt file", "Unformatted text clipboard")
        ],
        "faqs": [
            ("Does text extraction include tables and bullet points?", "Yes. Text within tables and list items is extracted in natural reading order, separated by clean line breaks."),
            ("What happens to images and graphics in the Word document?", "Images and graphics are omitted from the text file, leaving only the clean, raw textual narrative."),
            ("Can I extract text from password-locked Word files?", "The document must be unencrypted for the browser XML parser to access document.xml."),
            ("Is there any limit on document length?", "No. Documents with tens of thousands of words are parsed in fractions of a second.")
        ]
    },

    "excel-to-csv": {
        "title": "Excel Workbooks (.xlsx, .xls) to Standard RFC 4180 CSV Guide",
        "intro": "Excel files often contain proprietary binary data, multiple sheets, and complex macros that prevent direct ingestion into SQL databases or data science libraries. Convert spreadsheets to universal CSV format.",
        "p1": "AuraToolkit360 uses SheetJS in your browser memory to parse workbook cell tables. Each cell value is extracted, dates are normalized into standard ISO formats, and strings containing commas or quotation marks are escaped according to RFC 4180 standards.",
        "steps": [
            ("1. Select Spreadsheet", "Choose your .xlsx or legacy .xls Excel workbook from your computer or phone."),
            ("2. Table Extraction", "The primary active worksheet is converted into comma-separated rows and columns."),
            ("3. Download Clean CSV", "Download your standard .csv file ready for PostgreSQL, MySQL, Python pandas, or CRM import.")
        ],
        "table_title": "Excel vs CSV Comparison",
        "table": [
            ("Format", "Microsoft Excel (.xlsx)", "Comma-Separated Values (.csv)"),
            ("Compatibility", "Requires Excel, Sheets, or specialized viewers", "Universal (Any text editor, database, script)"),
            ("File Size", "Heavier due to XML, styles & themes", "Lightweight plain text data only"),
            ("Database Ingestion", "Requires complex ETL parsing libraries", "Direct 1-click SQL COPY / LOAD DATA import"),
            ("Security", "Can contain VBA macros and external links", "Safe plain text; impossible to contain macros")
        ],
        "faqs": [
            ("How are cells with commas or quotation marks handled?", "In compliance with RFC 4180, any cell containing commas, quotes, or line breaks is automatically wrapped in double quotation marks with internal quotes escaped."),
            ("Which worksheet is converted if my workbook has multiple tabs?", "The first (active) worksheet is converted. Ensure your primary data table is on the first sheet before converting."),
            ("Can I import the converted CSV into Python or R?", "Yes! The output is clean, standard CSV that imports instantly with <code>pandas.read_csv()</code> in Python or <code>read.csv()</code> in R."),
            ("Are my financial numbers or dates modified?", "Calculated numerical values and ISO formatted dates are preserved as clean textual representations.")
        ]
    },

    "word-to-html": {
        "title": "Converting Word DOCX to Semantic HTML5 Web Markup",
        "intro": "Saving a Word document as HTML using Microsoft Word's built-in exporter produces thousands of lines of messy proprietary CSS styles and MSO tags. Convert DOCX into clean, semantic HTML5.",
        "p1": "AuraToolkit360 utilizes Mammoth.js in your browser memory to map semantic Word styles into modern web tags. Headings become <code>&lt;h1&gt;</code> through <code>&lt;h6&gt;</code>, paragraphs become <code>&lt;p&gt;</code>, lists become clean <code>&lt;ul&gt;</code> / <code>&lt;ol&gt;</code>, and tables are structured with standard HTML5 elements.",
        "steps": [
            ("1. Upload DOCX", "Choose the Word document you want to convert into web-ready HTML code."),
            ("2. Semantic AST Mapping", "Word document elements are mapped directly to clean semantic HTML5 markup without junk styles."),
            ("3. Export HTML", "Download your clean .html file ready for WordPress, Webflow, email newsletters, or website publishing.")
        ],
        "table_title": "HTML Generation Quality Comparison",
        "table": [
            ("Exporter", "AuraToolkit360 Semantic Engine", "Microsoft Word 'Save as Web Page'"),
            ("Markup Quality", "Clean semantic HTML5 (&lt;p&gt;, &lt;h2&gt;, &lt;ul&gt;)", "Bloated proprietary MSO tags & inline styles"),
            ("Code Size", "Lightweight (e.g., 5KB)", "Extremely bloated (often 50KB–200KB)"),
            ("CMS Readiness", "Direct paste into WordPress Gutenberg / TinyMCE", "Breaks website stylesheets and layouts"),
            ("Data Privacy", "100% In-browser zero-knowledge processing", "Often synced to cloud OneDrive history")
        ],
        "faqs": [
            ("Does this tool produce inline CSS styles?", "No. It generates clean, semantic HTML tags, allowing your website's CSS stylesheet to style the typography consistently."),
            ("How are images in the Word document handled?", "Embedded graphics are encoded as inline base64 images or clean image tags, ensuring the document displays self-contained without broken image links."),
            ("Can I paste this HTML directly into WordPress or Shopify?", "Yes! The output is ideal for pasting directly into the HTML editor of WordPress, Shopify, Ghost, Webflow, or Substack."),
            ("Will tables convert cleanly?", "Yes. Tables are mapped to standard semantic &lt;table&gt;, &lt;tr&gt;, &lt;th&gt;, and &lt;td&gt; structures.")
        ]
    },

    "csv-to-json": {
        "title": "Converting CSV Spreadsheets to Structured JSON Data",
        "intro": "Comma-Separated Values (CSV) are standard for spreadsheets, but modern web applications, REST APIs, and NoSQL databases require structured JSON arrays of objects. Convert CSV to JSON seamlessly.",
        "p1": "AuraToolkit360 utilizes PapaParse in your browser memory to parse CSV data streams. The first row is automatically detected as property keys, while subsequent rows are transformed into strongly typed JSON objects with automatic number and boolean inference.",
        "steps": [
            ("1. Select CSV File", "Upload your .csv file from your computer or mobile device."),
            ("2. Parse Rows & Types", "Headers are mapped to object keys, and cell values are converted into typed JSON properties."),
            ("3. Download JSON", "Download a formatted, indented .json file ready for front-end APIs or database seeding.")
        ],
        "table_title": "Data Schema Transformation",
        "table": [
            ("Dimension", "CSV Input Format", "JSON Output Format"),
            ("Structure", "Delimited rows and columns", "Array of key-value JavaScript objects"),
            ("Type System", "Flat text strings", "Inferred numbers, booleans, nulls, and strings"),
            ("API Readiness", "Requires custom parsing", "Native to JavaScript, Python, Node.js, and REST APIs"),
            ("NoSQL Ingestion", "Requires manual mapping", "Direct import into MongoDB, Firebase, and DynamoDB")
        ],
        "faqs": [
            ("Does it automatically convert numeric strings into actual numbers?", "Yes. Our parsing engine detects numbers and booleans, converting them into native JSON data types rather than strings."),
            ("How does it handle empty cells?", "Empty cells are converted into null or empty string values, preserving structural integrity across your dataset."),
            ("Can I use this for large CSV files?", "Yes. Client-side streaming efficiently parses thousands of rows in a few seconds."),
            ("Is my data uploaded to any server?", "No. The entire transformation happens in your browser's local memory with zero server transmission.")
        ]
    },

    "json-to-csv": {
        "title": "Flattening JSON Arrays into Tabular CSV Spreadsheets",
        "intro": "When exporting analytics data, API responses, or database records from MongoDB or Firebase, converting nested JSON structures into tabular CSV is required for Excel analysis.",
        "p1": "AuraToolkit360 parses JSON arrays of objects, compiles a unified master list of unique keys across all records, and maps values into aligned tabular columns. Delimiters, newlines, and quotes inside values are escaped automatically according to RFC 4180.",
        "steps": [
            ("1. Upload JSON File", "Select your .json file containing an array of objects or key-value data."),
            ("2. Schema Mapping", "All unique keys are mapped into column headers, aligning mismatched records seamlessly."),
            ("3. Download CSV", "Download your spreadsheet-ready CSV file for instant opening in Microsoft Excel or Google Sheets.")
        ],
        "table_title": "JSON to Tabular Transformation",
        "table": [
            ("Feature", "AuraToolkit360 Engine", "Manual Scripting"),
            ("Mismatched Keys", "Compiles master header list across all objects", "Frequently errors on missing keys"),
            ("Quoting Rules", "RFC 4180 compliant escaping for commas & quotes", "Manual regex often breaks on newlines"),
            ("Speed", "Instant in-browser conversion", "Requires writing custom Python/Node scripts"),
            ("Security", "100% Confidential local processing", "Risk of uploading sensitive API tokens")
        ],
        "faqs": [
            ("What if some objects in the JSON array have different keys?", "Our engine collects all unique keys across all records, creating a comprehensive header row and populating empty cells where keys are absent."),
            ("Can I open the generated CSV directly in Microsoft Excel?", "Yes. The output is fully compatible with Microsoft Excel, Apple Numbers, Google Sheets, and LibreOffice Calc."),
            ("How does it handle nested objects or arrays?", "Nested structures are stringified or flattened so they fit cleanly into single spreadsheet cells."),
            ("Is there a file size limit?", "You can convert multi-megabyte JSON payloads comfortably within your browser.")
        ]
    },

    "json-formatter": {
        "title": "JSON Formatter, Validator & Beautifier Guide",
        "intro": "Minified API responses and machine-generated JSON files are notoriously difficult to read and debug. Beautify, validate syntax, and format your JSON data into clean, readable code.",
        "p1": "AuraToolkit360 parses your JSON against strict RFC 8259 syntax specifications. If valid, it reconstructs the tree with clean 2-space or 4-space indentation, highlighting key-value pairs. If syntax errors exist (such as trailing commas or unquoted keys), detailed error offsets help pinpoint the issue immediately.",
        "steps": [
            ("1. Input JSON", "Paste raw JSON code or upload a .json file directly into the editor."),
            ("2. Syntax Validation", "Our engine parses the AST, checks strict JSON compliance, and highlights syntax errors."),
            ("3. Beautify or Minify", "Choose between 2-space indented readable code or 1-line minified production payload.")
        ],
        "table_title": "Formatting Modes & Features",
        "table": [
            ("Mode", "Beautified JSON", "Minified JSON"),
            ("Readability", "2-space / 4-space indentation with clean newlines", "Single compact line with zero whitespace"),
            ("Use Case", "Debugging API payloads, configuration editing", "Production REST APIs, network bandwidth optimization"),
            ("Validation", "Strict RFC 8259 syntax verification", "Strict RFC 8259 syntax verification"),
            ("Execution", "100% Client-side browser execution", "100% Client-side browser execution")
        ],
        "faqs": [
            ("Why did my JSON fail validation?", "Common causes include trailing commas after the last array/object element, single quotes instead of double quotes, or unquoted property keys. Standard JSON requires double quotes around all keys and string values."),
            ("Can I minify my JSON to reduce file size?", "Yes! Click the Minify option to strip all redundant whitespace, indentation, and newlines, reducing payload size for faster network delivery."),
            ("Does AuraToolkit360 log or store my JSON data?", "No. All formatting and validation happens strictly in your browser memory. We never transmit or store your data."),
            ("Can it handle large JSON files (10MB+)?", "Yes. Modern browser JavaScript engines parse multi-megabyte payloads in fractions of a second.")
        ]
    },

    "flip-image": {
        "title": "Mirroring & Flipping Photos Horizontally and Vertically",
        "intro": "Selfies taken on mobile devices often appear mirror-reversed, and graphic design compositions frequently require horizontal or vertical symmetry. Flip and mirror photos instantly.",
        "p1": "AuraToolkit360 utilizes HTML5 Canvas 2D matrix transformations. By applying <code>scale(-1, 1)</code> for horizontal mirroring or <code>scale(1, -1)</code> for vertical inversion, pixel arrays are mirrored mathematically without downsampling, preserving original photo resolution and sharpness.",
        "steps": [
            ("1. Select Photo", "Choose the JPG, PNG, or WebP image you want to flip."),
            ("2. Choose Direction", "Select 'Flip Horizontal' for a mirror reflection, or 'Flip Vertical' for an upside-down inversion."),
            ("3. Download Result", "Download your mirrored image in high resolution with zero watermarks.")
        ],
        "table_title": "Image Transformation Quality",
        "table": [
            ("Feature", "AuraToolkit360 Canvas Engine", "Social Media App Built-In Flippers"),
            ("Resolution", "100% Original pixel dimensions preserved", "Frequently compresses to 1080p"),
            ("Metadata / Quality", "Zero recompression artifacts", "Aggressive compression applied"),
            ("Supported Formats", "PNG, JPG, WEBP, GIF", "Limited to JPEG"),
            ("Privacy", "Zero server upload; 100% local", "Photos uploaded to social media cloud")
        ],
        "faqs": [
            ("Does flipping an image reduce its sharpness or clarity?", "No. The canvas matrix transformation repositions pixel coordinates without resampling, maintaining 100% of the image's original sharpness."),
            ("What is the difference between horizontal and vertical flipping?", "Horizontal flipping creates a left-to-right mirror reflection (ideal for selfies). Vertical flipping turns the image upside-down (top-to-bottom inversion)."),
            ("Will transparent backgrounds in PNG files remain transparent?", "Yes. When exporting to PNG, full alpha transparency is preserved perfectly."),
            ("Is there any limit on image resolution?", "You can flip photos up to 4K and 8K resolutions comfortably within your computer's browser.")
        ]
    },

    "jpg-to-png": {
        "title": "Converting Compressed JPG Photos to Lossless PNG Format",
        "intro": "JPEG files use lossy compression that degrades every time an image is edited and resaved. Converting JPG to PNG stabilizes the image into a lossless format ideal for graphic design and transparent editing.",
        "p1": "AuraToolkit360 decodes Discrete Cosine Transform (DCT) compressed JPEG blocks into uncompressed 32-bit RGBA pixel bitmaps in browser canvas memory, then re-encodes the bitmap using lossless DEFLATE compression into standard PNG format.",
        "steps": [
            ("1. Upload JPG Image", "Select the JPEG photo or graphic you wish to convert."),
            ("2. Decode & Render", "The image is decoded to an uncompressed bitmap buffer in browser memory."),
            ("3. Export Lossless PNG", "Download your clean PNG image, free from additional compression artifacts.")
        ],
        "table_title": "JPG vs PNG Technical Characteristics",
        "table": [
            ("Characteristic", "JPEG (.jpg / .jpeg)", "Portable Network Graphics (.png)"),
            ("Compression Type", "Lossy (DCT Block Quantization)", "Lossless (DEFLATE / LZ77)"),
            ("Transparency Support", "No (Solid background only)", "Yes (Full 8-bit alpha channel)"),
            ("Artifacts", "Prone to ringing and mosquito noise", "Zero compression artifacts"),
            ("Ideal Use", "Photographs with smooth gradients", "Graphics, screenshots, text, logos")
        ],
        "faqs": [
            ("Will converting JPG to PNG automatically remove the background?", "No. JPG files do not contain an alpha transparency channel. The conversion stabilizes the image into a lossless PNG container, which you can then edit to remove backgrounds."),
            ("Why is the PNG file size sometimes larger than the original JPG?", "PNG uses lossless compression, preserving every individual pixel without discarding data, whereas JPG actively discards subtle color variations to achieve smaller file sizes."),
            ("Does converting JPG to PNG improve photo quality?", "It does not magically restore data previously lost during JPEG compression, but it prevents any further quality loss during future edits."),
            ("Are there any hidden watermarks on the converted PNG?", "Never. AuraToolkit360 provides 100% clean, watermark-free images.")
        ]
    },

    "png-to-jpg": {
        "title": "Converting High-Res PNG Images to Compact JPG Format",
        "intro": "PNG files (especially high-resolution screenshots and digital artwork) often have massive file sizes (5MB–15MB) that exceed upload limits on job portals, admission forms, or email clients. Convert PNG to compact JPG.",
        "p1": "AuraToolkit360 renders the source PNG onto an HTML5 Canvas backed with an opaque white background to cleanly flatten any transparent alpha channels. The canvas is then serialized into standard JPEG format using calibrated quality quantization.",
        "steps": [
            ("1. Upload PNG Image", "Select your PNG graphic or screenshot from your device."),
            ("2. Flatten & Quantize", "Transparent pixels are flattened onto crisp white background, and JPEG compression is applied."),
            ("3. Download Compact JPG", "Download your optimized JPG photo with up to 80% smaller file size.")
        ],
        "table_title": "PNG to JPG Compression Results",
        "table": [
            ("Metric", "Original PNG", "Converted JPG"),
            ("Average File Size", "3MB – 10MB", "200KB – 800KB (approx. 80% reduction)"),
            ("Upload Compatibility", "Frequently rejected by job & exam portals", "Universally accepted across all portals"),
            ("Alpha Channel", "Transparent background supported", "Flattened to solid white background"),
            ("Processing Location", "Local browser memory", "Local browser memory")
        ],
        "faqs": [
            ("What happens to transparent areas in my PNG?", "Because the JPG format does not support transparency, transparent areas are automatically rendered onto a clean solid white background."),
            ("How much file size will I save?", "PNG graphics typically shrink by 70% to 90% when converted to JPG, making them easy to attach to emails or submit on portals."),
            ("Will text in screenshots remain readable?", "Yes. Our default quality setting preserves sharp edges and high typographic clarity while compressing photographic regions."),
            ("Can I convert multiple PNG files?", "You can convert individual files quickly one after another with zero daily limits or delays.")
        ]
    },

    "webp-to-png": {
        "title": "Converting Modern WebP Images to Universal PNG Format",
        "intro": "Google's WebP image format provides great compression for modern web browsers, but many desktop graphics tools, older Photoshop versions, and offline office suites still cannot open or edit WebP files.",
        "p1": "AuraToolkit360 decodes WebP bitstreams (both lossy VP8 and lossless VP8L) using native browser image decoders. The resulting full-color RGBA bitmap is exported into universal, lossless Portable Network Graphics (PNG) format.",
        "steps": [
            ("1. Select WebP Image", "Choose the .webp image downloaded from the web."),
            ("2. Decode Bitstream", "Your browser decodes the WebP graphic into a high-fidelity image buffer."),
            ("3. Download Universal PNG", "Download your clean PNG file compatible with Photoshop, Word, and all graphics editors.")
        ],
        "table_title": "WebP vs PNG Compatibility Comparison",
        "table": [
            ("Platform / Tool", "WebP Support", "PNG Support"),
            ("Modern Web Browsers", "Full Support", "Full Support"),
            ("Older Photoshop & Graphics Suites", "Requires third-party plugins", "Native 100% Support"),
            ("Microsoft Office (Older Versions)", "Often fails to display", "Native 100% Support"),
            ("Transparency Preservation", "Supported", "Fully Preserved in Output")
        ],
        "faqs": [
            ("Will transparent backgrounds in WebP images be preserved?", "Yes! When converting to PNG, all alpha transparency channels are preserved perfectly with zero color distortion."),
            ("Does converting WebP to PNG degrade visual quality?", "No. The decoding process reads the exact pixel values from the WebP bitstream and stores them losslessly in the PNG container."),
            ("Why do websites use WebP instead of PNG?", "WebP offers smaller file sizes for website loading speed, but PNG remains the industry standard for offline software and professional editing."),
            ("Can I open the downloaded PNG in any image viewer?", "Yes. PNG is universally supported across Windows, macOS, iOS, Android, and Linux without any plugins.")
        ]
    },

    "svg-to-png": {
        "title": "Rasterizing Scalable Vector Graphics (SVG) to High-Res PNG",
        "intro": "Scalable Vector Graphics (SVG) are ideal for responsive web design, but social media platforms, office presentations, and mobile messaging apps require raster image formats like PNG.",
        "p1": "AuraToolkit360 loads the SVG XML DOM into an in-memory vector image object and renders it onto a high-DPI canvas buffer. Vector paths, cubic Bézier curves, gradients, and typography are rasterized with clean anti-aliasing against a transparent background.",
        "steps": [
            ("1. Upload SVG File", "Select your vector .svg logo, icon, or illustration."),
            ("2. High-DPI Rasterization", "Our engine renders paths and gradients with anti-aliasing onto a transparent canvas."),
            ("3. Download High-Res PNG", "Download a crisp, transparent PNG ready for social media avatars, documents, and videos.")
        ],
        "table_title": "SVG to PNG Rasterization Metrics",
        "table": [
            ("Attribute", "Vector SVG", "Raster PNG Output"),
            ("Resolution Dependency", "Resolution-independent (Infinite zoom)", "Crisp fixed resolution with anti-aliasing"),
            ("Social Media Compatibility", "Blocked by Twitter, LinkedIn, Instagram", "Universally accepted on all platforms"),
            ("Transparency", "Full transparency support", "Full alpha transparency preserved"),
            ("Rendering Engine", "Browser XML vector renderer", "High-DPI canvas anti-aliasing")
        ],
        "faqs": [
            ("Will the background of my SVG remain transparent?", "Yes. Unless your SVG explicitly includes a solid background rectangle, the exported PNG will have full alpha transparency."),
            ("Will gradients and drop shadows in the SVG be preserved?", "Yes. Modern browser canvas rendering accurately rasterizes linear gradients, radial gradients, and drop shadows defined in the SVG markup."),
            ("Can I use the generated PNG for social media profile pictures?", "Yes! PNG is the recommended format for logos and icons on LinkedIn, Twitter, YouTube, and Facebook."),
            ("Does this tool upload my proprietary vector graphics anywhere?", "No. The entire vector rasterization takes place locally in your browser memory.")
        ]
    },

    "image-to-pdf": {
        "title": "Converting Photos, Scans & Graphics into Clean Multi-Page PDF",
        "intro": "Submitting expenses, job application receipts, identification cards, or academic assignments often requires compiling scattered photos into a single, professional PDF document.",
        "p1": "AuraToolkit360 embeds image binaries (JPG, PNG, WebP) directly into standard PDF page dictionaries using PDF-Lib. Image aspect ratios are preserved with proportional scaling to fit standard page margins without stretching or distortion.",
        "steps": [
            ("1. Select Image", "Choose the photo, document scan, or certificate you want in your PDF."),
            ("2. Auto-Fit Page Framing", "The image is centered on a standard page with proportional margin padding."),
            ("3. Download Standard PDF", "Download your professional PDF document ready for email submission or portal upload.")
        ],
        "table_title": "Image to PDF Technical Highlights",
        "table": [
            ("Specification", "AuraToolkit360 Engine", "Generic Converters"),
            ("Aspect Ratio", "Strict proportional preservation", "Often stretches or crops image edges"),
            ("Page Framing", "Standard A4 / Letter margin padding", "Unpadded edge-to-edge printing errors"),
            ("Output Quality", "Original image resolution maintained", "Aggressive compression downgrades readability"),
            ("Confidentiality", "100% In-browser zero-knowledge", "Photos uploaded to public cloud servers")
        ],
        "faqs": [
            ("Does converting an image to PDF stretch or distort the picture?", "No. Our engine calculates proportional aspect ratios so your image retains its natural proportions centered neatly on the page."),
            ("Can I convert scanned ID cards and receipts?", "Yes. It is ideal for expense reports, passport copies, diplomas, and official documents."),
            ("Will the text on my scanned document remain clear?", "Yes. The original image resolution is preserved without downsampling, keeping fine text crisp and legible in PDF readers."),
            ("Can I open the generated PDF on both phones and computers?", "Yes. The output adheres to ISO PDF standards, rendering identically on iOS, Android, Windows, and Mac.")
        ]
    }
}

# Apply to all 23 catalog tools
updated_23 = 0
for slug, data in TOOL_CONTENT_23.items():
    file_path = os.path.join(base_dir, slug, "index.html")
    if not os.path.exists(file_path):
        print(f"Skipping {slug}: not found")
        continue

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Build the rich info cards HTML
    steps_html = ""
    for title, desc in data["steps"]:
        steps_html += f"""                    <div class="step-box">
                        <h4>{title}</h4>
                        <p>{desc}</p>
                    </div>\n"""

    table_rows_html = ""
    for col1, col2, col3 in data["table"]:
        table_rows_html += f"""                            <tr>
                                <td style="padding:0.75rem 1rem; border-bottom:1px solid rgba(255,255,255,0.06); font-weight:600; color:#cbd5e1;">{col1}</td>
                                <td style="padding:0.75rem 1rem; border-bottom:1px solid rgba(255,255,255,0.06); color:#38bdf8;">{col2}</td>
                                <td style="padding:0.75rem 1rem; border-bottom:1px solid rgba(255,255,255,0.06); color:#94a3b8;">{col3}</td>
                            </tr>\n"""

    faqs_html = ""
    for q, a in data["faqs"]:
        faqs_html += f"""                    <div class="faq-item">
                        <div class="faq-q">❓ {q}</div>
                        <div class="faq-a">{a}</div>
                    </div>\n"""

    rich_info_section = f"""        <!-- Technical Deep Dive & Educational Guide -->
        <section class="info-section">
            <div class="info-card">
                <h2>{data['title']}</h2>
                <p>{data['intro']}</p>
                <p>{data['p1']}</p>

                <div class="steps-grid" style="margin-top: 1.5rem;">
{steps_html}                </div>
            </div>

            <!-- Technical Specification Table -->
            <div class="info-card">
                <h2>{data['table_title']}</h2>
                <div style="overflow-x:auto; margin-top:1rem;">
                    <table style="width:100%; border-collapse:collapse; font-size:0.88rem; text-align:left;">
                        <thead>
                            <tr style="background:rgba(15,23,42,0.6); border-bottom:1px solid rgba(255,255,255,0.12);">
                                <th style="padding:0.8rem 1rem; color:#f8fafc; font-weight:700;">Feature / Metric</th>
                                <th style="padding:0.8rem 1rem; color:#38bdf8; font-weight:700;">AuraToolkit360 Client-Side</th>
                                <th style="padding:0.8rem 1rem; color:#94a3b8; font-weight:700;">Traditional Cloud / Web Tools</th>
                            </tr>
                        </thead>
                        <tbody>
{table_rows_html}                        </tbody>
                    </table>
                </div>
            </div>

            <!-- Detailed In-Depth FAQs -->
            <div class="info-card">
                <h2>Frequently Asked Questions (FAQ)</h2>
                <div class="faq-accordion">
{faqs_html}                </div>
            </div>"""

    # Replace the existing info-card and FAQ inside section.info-section
    pattern = r'<section class="info-section">.*?(<!--\s*Related Tools Section\s*-->|<div class="info-card"\s*style="margin-top:\s*2rem;)'
    match = re.search(pattern, content, flags=re.DOTALL)
    if match:
        new_content = content[:match.start()] + rich_info_section + "\n\n            " + match.group(1) + content[match.end():]
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        updated_23 += 1
        print(f"[OK] Enriched {slug}")
    else:
        print(f"[WARN] Could not find pattern in {slug}")

print(f"\nDone! Successfully enriched {updated_23} catalog tool pages.")
