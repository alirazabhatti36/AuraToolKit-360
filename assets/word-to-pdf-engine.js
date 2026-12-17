/**
 * AuraToolkit360 — High-Fidelity Client-Side Word (.docx) to PDF Engine
 * Preserves 100% of document layout: tables, cell shading, borders, headers,
 * footers, logos, embedded images, watermarks, typography, alignments, and
 * multi-page pagination while embedding a searchable/ATS-friendly text layer.
 */
(function () {
    'use strict';

    const CDN_URLS = {
        jszip: 'https://cdn.jsdelivr.net/npm/jszip@3.10.1/dist/jszip.min.js',
        docxPreview: 'https://cdn.jsdelivr.net/npm/docx-preview@0.3.3/dist/docx-preview.min.js',
        html2canvas: 'https://cdn.jsdelivr.net/npm/html2canvas@1.4.1/dist/html2canvas.min.js',
        pdfLib: 'https://cdn.jsdelivr.net/npm/pdf-lib@1.17.1/dist/pdf-lib.min.js'
    };

    function loadScript(src) {
        return new Promise((resolve, reject) => {
            const existing = document.querySelector(`script[src="${src}"]`);
            if (existing && existing.getAttribute('data-loaded') === 'true') {
                resolve();
                return;
            }
            const s = document.createElement('script');
            s.src = src;
            s.async = true;
            s.onload = () => {
                s.setAttribute('data-loaded', 'true');
                resolve();
            };
            s.onerror = () => reject(new Error('Failed to load library: ' + src));
            document.head.appendChild(s);
        });
    }

    async function ensureDependencies() {
        if (!window.JSZip) {
            await loadScript(CDN_URLS.jszip);
        }
        if (!window.PDFLib) {
            await loadScript(CDN_URLS.pdfLib);
        }
        if (!window.html2canvas) {
            await loadScript(CDN_URLS.html2canvas);
        }
        if (!window.docxPreview || typeof window.docxPreview.renderAsync !== 'function') {
            if (window.docx && typeof window.docx.renderAsync === 'function') {
                window.docxPreview = window.docx;
            } else {
                const prevDocxWriter = window.docx;
                await loadScript(CDN_URLS.docxPreview);
                if (window.docx && typeof window.docx.renderAsync === 'function') {
                    window.docxPreview = window.docx;
                }
                if (prevDocxWriter && prevDocxWriter !== window.docxPreview) {
                    window.docx = prevDocxWriter;
                }
            }
        }
    }

    function sanitizeWinAnsiText(str) {
        if (!str) return '';
        return str
            .replace(/[\u201C\u201D\u201E\u201F]/g, '"')
            .replace(/[\u2018\u2019\u201A\u201B]/g, "'")
            .replace(/[\u2013\u2014\u2015]/g, '-')
            .replace(/[\u2022\u2023\u25E6\u2043\u2219]/g, '* ')
            .replace(/\u2026/g, '...')
            .replace(/[^\x20-\x7E]/g, ' ');
    }

    function fixBase64DataUri(val) {
        if (!val || !val.startsWith('data:application/octet-stream;base64,')) return val;
        const b64 = val.slice('data:application/octet-stream;base64,'.length);
        let mime = 'image/png';
        if (b64.startsWith('/9j/')) mime = 'image/jpeg';
        else if (b64.startsWith('R0lGOD')) mime = 'image/gif';
        else if (b64.startsWith('PHN2Zy') || b64.startsWith('PD94bW')) mime = 'image/svg+xml';
        else if (b64.startsWith('UklGR')) mime = 'image/webp';
        return 'data:' + mime + ';base64,' + b64;
    }

    /**
     * Converts a Word (.docx) File or ArrayBuffer into PDF bytes (Uint8Array)
     * and optionally returns page preview data URLs for live preview UI.
     */
    async function convertDocxToPdf(fileOrBuffer, options = {}) {
        const onProgress = typeof options.onProgress === 'function' ? options.onProgress : () => {};
        onProgress('Loading conversion engine...');
        await ensureDependencies();

        const rawBuffer = (fileOrBuffer instanceof ArrayBuffer)
            ? fileOrBuffer
            : await fileOrBuffer.arrayBuffer();

        // Check for legacy binary .doc (OLE2 compound document D0 CF 11 E0) vs OOXML .docx (PK zip)
        const magic = new Uint8Array(rawBuffer.slice(0, 4));
        if (magic[0] === 0xD0 && magic[1] === 0xCF && magic[2] === 0x11 && magic[3] === 0xE0) {
            throw new Error('Legacy binary .doc files are not supported directly in-browser. Please save the file as .docx in Word or LibreOffice and try again.');
        }

        // 1. Inspect & preprocess OOXML inside DOCX archive for watermarks & explicit pageBreakBefore
        let vmlTextWatermarks = [];
        let behindDocWatermarks = [];
        let processedBuffer = rawBuffer;

        try {
            const zip = await window.JSZip.loadAsync(rawBuffer);
            const xmlKeys = Object.keys(zip.files).filter(k => /^word\/(header|document).*\.xml$/i.test(k));

            for (const key of xmlKeys) {
                const xml = await zip.file(key).async('string');

                // Extract VML text watermarks (<v:shape ...><v:textpath string="..."/></v:shape>)
                const tpRegex = /<v:shape[^>]*style="([^"]*)"[^>]*>[\s\S]*?<v:textpath[^>]*string="([^"]*)"[^>]*\/>[\s\S]*?<\/v:shape>/gi;
                let m;
                while ((m = tpRegex.exec(xml)) !== null) {
                    vmlTextWatermarks.push({ style: m[1], text: m[2] });
                }

                // Extract DrawingML behindDoc watermarks in headers (<wp:anchor ... behindDoc="1" ...>)
                if (/^word\/header/i.test(key)) {
                    const ancRegex = /<wp:anchor[^>]*behindDoc="1"[^>]*>([\s\S]*?)<\/wp:anchor>/gi;
                    while ((m = ancRegex.exec(xml)) !== null) {
                        const block = m[1];
                        const rotM = block.match(/<a:xfrm[^>]*rot="(-?\d+)"/i);
                        const alphaM = block.match(/<a:alphaModFix[^>]*amt="(\d+)"/i);
                        const extM = block.match(/<wp:extent[^>]*cx="(\d+)"[^>]*cy="(\d+)"/i);
                        behindDocWatermarks.push({
                            rotDeg: rotM ? (parseInt(rotM[1], 10) / 60000) : 0,
                            opacity: alphaM ? Math.min(0.4, Math.max(0.06, parseInt(alphaM[1], 10) / 100000)) : 0.14,
                            widthPt: extM ? Math.round(parseInt(extM[1], 10) / 12700) : 340
                        });
                    }
                }
            }

            // Convert <w:pageBreakBefore/> into a preceding page-break paragraph so docx-preview splits cleanly
            if (zip.file('word/document.xml')) {
                let docXml = await zip.file('word/document.xml').async('string');
                if (/<w:pageBreakBefore(?:\s+w:val="(?:true|1|on)")?\s*\/>/i.test(docXml)) {
                    docXml = docXml.replace(
                        /<w:p(\s[^>]*)?>(\s*<w:pPr>(?:(?!<\/w:pPr>)[\s\S])*?)<w:pageBreakBefore(?:\s+w:val="(?:true|1|on)")?\s*\/>/gi,
                        '<w:p><w:r><w:br w:type="page"/></w:r></w:p><w:p$1>$2'
                    );
                    zip.file('word/document.xml', docXml);
                    processedBuffer = await zip.generateAsync({ type: 'arraybuffer' });
                }
            }
        } catch (err) {
            console.warn('DOCX XML pre-scan notice:', err);
        }

        // 2. Render inside an isolated clean iframe so dark-theme site CSS never bleeds into the document
        const iframe = document.createElement('iframe');
        iframe.style.cssText = 'position:fixed;left:-20000px;top:0;width:1400px;height:1800px;border:none;opacity:0.01;pointer-events:none;z-index:-9999;';
        document.body.appendChild(iframe);

        try {
            onProgress('Rendering document layout, tables & headers...');
            const idoc = iframe.contentDocument || iframe.contentWindow.document;
            idoc.open();
            idoc.write(
                '<!DOCTYPE html><html><head><meta charset="utf-8"><style>' +
                'html, body { margin: 0; padding: 0; background: #ffffff; color: #000000; -webkit-print-color-adjust: exact; print-color-adjust: exact; }' +
                '.docx-wrapper { background: transparent !important; padding: 0 !important; margin: 0 !important; display: block !important; }' +
                '.docx-wrapper > section.docx { margin: 0 !important; box-shadow: none !important; background: #ffffff !important; position: relative !important; overflow: hidden !important; box-sizing: border-box !important; }' +
                ':where(.docx table) { border-collapse: collapse; border-spacing: 0; }' +
                ':where(.docx table td, .docx table th) { padding: 3.5pt 5.4pt; vertical-align: middle; }' +
                ':where(.docx p) { margin: 0; line-height: 1.22; }' +
                '.docx header, .docx article, .docx footer { position: relative; z-index: 2; }' +
                '.aura-watermark-layer { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; pointer-events: none; z-index: 1; overflow: hidden; }' +
                '</style></head><body><div id="docx-root"></div></body></html>'
            );
            idoc.close();

            const root = idoc.getElementById('docx-root');
            await window.docxPreview.renderAsync(processedBuffer, root, null, {
                className: 'docx',
                inWrapper: true,
                ignoreWidth: false,
                ignoreHeight: false,
                ignoreFonts: false,
                breakPages: true,
                ignoreLastRenderedPageBreak: false,
                experimental: true,
                trimXmlDeclaration: true,
                renderHeaders: true,
                renderFooters: true,
                renderFootnotes: true,
                renderEndnotes: true,
                useBase64URL: true
            });

            // 3. Fix base64 image MIME types on all <img> and SVG <image> elements
            root.querySelectorAll('img').forEach(img => {
                const src = img.getAttribute('src');
                if (src) img.setAttribute('src', fixBase64DataUri(src));
            });
            root.querySelectorAll('image').forEach(img => {
                const href = img.getAttribute('href') || img.getAttribute('xlink:href');
                if (href) img.setAttribute('href', fixBase64DataUri(href));
            });

            // 4. Transform VML & behindDoc watermarks into centered background watermark layers
            const processSectionWatermarks = (sec) => {
                sec.querySelectorAll('svg').forEach(svg => {
                    const rawStyle = svg.getAttribute('style') || '';
                    const isWatermark = /rotation\s*:\s*(-?[\d.]+)|z-index\s*:\s*-|mso-position-horizontal\s*:\s*center/i.test(rawStyle);
                    if (isWatermark) {
                        const rotMatch = rawStyle.match(/rotation\s*:\s*(-?[\d.]+)/i);
                        let deg = rotMatch ? parseFloat(rotMatch[1]) : -35;
                        if (deg > 180) deg = deg - 360;
                        const wMatch = rawStyle.match(/width\s*:\s*([\d.]+(?:pt|px|in|cm|%))/i);
                        const svgImg = svg.querySelector('image');

                        const wmWrap = idoc.createElement('div');
                        wmWrap.className = 'aura-watermark-layer';

                        if (svgImg) {
                            const href = svgImg.getAttribute('href') || svgImg.getAttribute('xlink:href');
                            const imgEl = idoc.createElement('img');
                            imgEl.src = fixBase64DataUri(href);
                            imgEl.style.width = wMatch ? wMatch[1] : '360pt';
                            imgEl.style.maxWidth = '82%';
                            imgEl.style.height = 'auto';
                            imgEl.style.opacity = '0.14';
                            imgEl.style.transform = 'rotate(' + deg + 'deg)';
                            wmWrap.appendChild(imgEl);
                        } else if (vmlTextWatermarks.length > 0) {
                            const tw = vmlTextWatermarks[0];
                            const spanEl = idoc.createElement('div');
                            spanEl.textContent = tw.text;
                            spanEl.style.fontSize = '52pt';
                            spanEl.style.fontWeight = '700';
                            spanEl.style.color = 'rgba(148, 163, 184, 0.22)';
                            spanEl.style.whiteSpace = 'nowrap';
                            spanEl.style.transform = 'rotate(' + deg + 'deg)';
                            wmWrap.appendChild(spanEl);
                        }
                        const parentP = svg.closest('p');
                        svg.remove();
                        if (parentP && !parentP.textContent.trim() && parentP.querySelectorAll('img,table').length === 0) {
                            parentP.remove();
                        }
                        sec.appendChild(wmWrap);
                    }
                });

                // Also check if header has a behindDoc floating image div from <wp:anchor behindDoc="1">
                if (behindDocWatermarks.length > 0 && !sec.querySelector('.aura-watermark-layer')) {
                    const hdr = sec.querySelector('header');
                    if (hdr) {
                        const floatDivs = Array.from(hdr.querySelectorAll('div[style*="float"]'));
                        for (const fd of floatDivs) {
                            const img = fd.querySelector('img');
                            if (img && !fd.closest('table')) {
                                const bw = behindDocWatermarks[0];
                                const wmWrap = idoc.createElement('div');
                                wmWrap.className = 'aura-watermark-layer';
                                const imgEl = idoc.createElement('img');
                                imgEl.src = img.src;
                                imgEl.style.width = (bw.widthPt || 340) + 'pt';
                                imgEl.style.maxWidth = '82%';
                                imgEl.style.height = 'auto';
                                imgEl.style.opacity = String(bw.opacity || 0.14);
                                let deg = bw.rotDeg || -35;
                                if (deg > 180) deg = deg - 360;
                                imgEl.style.transform = 'rotate(' + deg + 'deg)';
                                wmWrap.appendChild(imgEl);
                                const parentP = fd.closest('p');
                                fd.remove();
                                if (parentP && !parentP.textContent.trim() && parentP.querySelectorAll('img,table').length === 0) {
                                    parentP.remove();
                                }
                                sec.appendChild(wmWrap);
                                break;
                            }
                        }
                    }
                }
            };

            const wrapper = root.querySelector('.docx-wrapper') || root;
            let sections = Array.from(wrapper.querySelectorAll('section.docx'));
            sections.forEach(processSectionWatermarks);

            // Preserve master header, footer, and watermark across all split pages
            let masterHeader = null;
            let masterFooter = null;
            let masterWatermark = null;
            for (const s of sections) {
                if (!masterHeader && s.querySelector('header')) masterHeader = s.querySelector('header').cloneNode(true);
                if (!masterFooter && s.querySelector('footer')) masterFooter = s.querySelector('footer').cloneNode(true);
                if (!masterWatermark && s.querySelector('.aura-watermark-layer')) masterWatermark = s.querySelector('.aura-watermark-layer').cloneNode(true);
            }
            sections.forEach(s => {
                if (!s.querySelector('header') && masterHeader) s.insertBefore(masterHeader.cloneNode(true), s.firstChild);
                if (!s.querySelector('.aura-watermark-layer') && masterWatermark) s.appendChild(masterWatermark.cloneNode(true));
                if (!s.querySelector('footer') && masterFooter) s.appendChild(masterFooter.cloneNode(true));
            });

            // Wait for all embedded images to finish decoding
            const allImgs = Array.from(root.querySelectorAll('img'));
            await Promise.all(allImgs.map(img => img.complete ? Promise.resolve() : new Promise(r => { img.onload = r; img.onerror = r; })));

            const isHeadingLike = (el) => {
                if (!el || el.tagName === 'TABLE') return false;
                const txt = (el.textContent || '').trim();
                if (!txt || txt.length > 120) return false;
                const st = el.getAttribute('style') || '';
                const hasBorderBottom = /border-bottom/i.test(st);
                const hasBold = !!el.querySelector('[style*="bold"], b, strong') || /^H[1-6]$/.test(el.tagName);
                return hasBorderBottom || hasBold;
            };

            // 5. Smart multi-page pagination & orphan-heading protection
            for (let sIdx = 0; sIdx < sections.length; sIdx++) {
                const sec = sections[sIdx];
                const minHStyle = sec.style.minHeight || sec.style.height || '841.9pt';
                const probe = idoc.createElement('div');
                probe.style.cssText = 'position:absolute;visibility:hidden;height:' + minHStyle + ';width:' + (sec.style.width || '595.3pt') + ';';
                sec.appendChild(probe);
                const targetHeightPx = probe.getBoundingClientRect().height || 1122.5;
                probe.remove();

                const article = sec.querySelector('article');
                if (!article) continue;

                // Clean up trailing empty bordered paragraphs left by page-break splits
                while (article.lastElementChild &&
                       article.lastElementChild.tagName === 'P' &&
                       !(article.lastElementChild.textContent || '').trim() &&
                       article.lastElementChild.querySelectorAll('img,svg,table').length === 0 &&
                       /border/i.test(article.lastElementChild.getAttribute('style') || '')) {
                    article.lastElementChild.remove();
                }

                const padBottomPx = parseFloat(idoc.defaultView.getComputedStyle(sec).paddingBottom) || 72;
                const footer = sec.querySelector('footer');
                const footerH = footer ? footer.getBoundingClientRect().height : 0;
                const secRect = sec.getBoundingClientRect();
                const maxBottom = secRect.top + targetHeightPx - padBottomPx - footerH;

                const children = Array.from(article.children);
                let splitIndex = -1;
                let tableRowSplit = null;

                for (let i = 0; i < children.length; i++) {
                    const ch = children[i];
                    const cRect = ch.getBoundingClientRect();
                    if (cRect.bottom > maxBottom + 3) {
                        if (ch.tagName === 'TABLE' && (i === 0 || !isHeadingLike(children[i - 1]))) {
                            const rows = Array.from(ch.querySelectorAll(':scope > tbody > tr, :scope > tr'));
                            let firstOverflowRow = -1;
                            for (let rIdx = 0; rIdx < rows.length; rIdx++) {
                                if (rows[rIdx].getBoundingClientRect().bottom > maxBottom + 2) {
                                    firstOverflowRow = rIdx;
                                    break;
                                }
                            }
                            const minKeepRows = (i === 0) ? 1 : 3;
                            if (firstOverflowRow >= minKeepRows && firstOverflowRow < rows.length) {
                                tableRowSplit = { tableIndex: i, rowIndex: firstOverflowRow, rows };
                                splitIndex = i + 1;
                                break;
                            }
                        }
                        if (i === 0) continue; // Keep at least first non-splittable element on page
                        splitIndex = i;
                        if (splitIndex > 1 && isHeadingLike(children[splitIndex - 1])) {
                            splitIndex = splitIndex - 1;
                        }
                        break;
                    }
                }

                if ((splitIndex > 0 && splitIndex < children.length) || tableRowSplit) {
                    const nextSec = sec.cloneNode(false);
                    const hdr = sec.querySelector('header') || masterHeader;
                    if (hdr) nextSec.appendChild(hdr.cloneNode(true));
                    const wm = sec.querySelector('.aura-watermark-layer') || masterWatermark;
                    if (wm) nextSec.appendChild(wm.cloneNode(true));
                    const nextArt = idoc.createElement('article');

                    if (tableRowSplit) {
                        const origTable = children[tableRowSplit.tableIndex];
                        const clonedTable = origTable.cloneNode(false);
                        const colgroup = origTable.querySelector('colgroup');
                        if (colgroup) clonedTable.appendChild(colgroup.cloneNode(true));
                        const thead = origTable.querySelector('thead');
                        if (thead) clonedTable.appendChild(thead.cloneNode(true));
                        const tbody = idoc.createElement('tbody');
                        for (let r = tableRowSplit.rowIndex; r < tableRowSplit.rows.length; r++) {
                            tbody.appendChild(tableRowSplit.rows[r]);
                        }
                        clonedTable.appendChild(tbody);
                        nextArt.appendChild(clonedTable);
                    }

                    for (let j = splitIndex; j < children.length; j++) {
                        nextArt.appendChild(children[j]);
                    }
                    nextSec.appendChild(nextArt);
                    if (footer) nextSec.appendChild(footer.cloneNode(true));
                    sec.after(nextSec);
                    sections.splice(sIdx + 1, 0, nextSec);
                }

                sec.style.height = targetHeightPx + 'px';
                sec.style.minHeight = targetHeightPx + 'px';
            }

            // Remove any completely blank trailing sections
            sections = Array.from(wrapper.querySelectorAll('section.docx'));
            while (sections.length > 1) {
                const lastSec = sections[sections.length - 1];
                const lastArt = lastSec.querySelector('article');
                if (lastArt && !(lastArt.textContent || '').trim() && lastArt.querySelectorAll('img,table,svg').length === 0) {
                    lastSec.remove();
                    sections.pop();
                } else {
                    break;
                }
            }

            // Sanitize any broken external images so canvas never gets tainted
            root.querySelectorAll('img').forEach(img => {
                if (img.src && /^https?:/i.test(img.src) && (!img.complete || img.naturalWidth === 0)) {
                    img.removeAttribute('src');
                }
            });

            // 6. Render each page at high DPI and compile PDF with searchable text layer
            const pdfDoc = await window.PDFLib.PDFDocument.create();
            const helvFont = await pdfDoc.embedFont(window.PDFLib.StandardFonts.Helvetica);
            const previewPages = [];

            for (let idx = 0; idx < sections.length; idx++) {
                onProgress(`Rendering PDF Page ${idx + 1} of ${sections.length}...`);
                const sec = sections[idx];
                const rect = sec.getBoundingClientRect();
                const wPx = Math.round(rect.width) || 794;
                const hPx = Math.round(rect.height) || 1123;
                const wPt = wPx * 0.75;
                const hPt = hPx * 0.75;

                iframe.style.width = Math.max(1400, wPx + 80) + 'px';

                const canvas = await window.html2canvas(sec, {
                    scale: 2.5,
                    useCORS: true,
                    allowTaint: false,
                    backgroundColor: '#ffffff',
                    logging: false,
                    width: wPx,
                    height: hPx,
                    windowWidth: wPx,
                    windowHeight: hPx
                });

                const jpgDataUrl = canvas.toDataURL('image/jpeg', 0.96);
                if (options.collectPreviewPages) {
                    previewPages.push(jpgDataUrl);
                }

                const jpgBytes = await fetch(jpgDataUrl).then(r => r.arrayBuffer());
                const embeddedJpg = await pdfDoc.embedJpg(jpgBytes);
                const page = pdfDoc.addPage([wPt, hPt]);
                page.drawImage(embeddedJpg, { x: 0, y: 0, width: wPt, height: hPt });

                // Invisible searchable & ATS-compatible text layer
                sec.querySelectorAll('p, li').forEach(pEl => {
                    const rawTxt = sanitizeWinAnsiText((pEl.textContent || '').trim());
                    if (!rawTxt) return;
                    const pRect = pEl.getBoundingClientRect();
                    const relX = (pRect.left - rect.left) * 0.75;
                    const relY = hPt - ((pRect.bottom - rect.top) * 0.75) + 2;
                    if (relX >= 0 && relY >= 0 && relY <= hPt) {
                        try {
                            page.drawText(rawTxt.slice(0, 180), {
                                x: Math.min(relX, wPt - 20),
                                y: Math.max(4, Math.min(relY, hPt - 10)),
                                size: 9,
                                font: helvFont,
                                color: window.PDFLib.rgb(0, 0, 0),
                                opacity: 0.001
                            });
                        } catch (e) {}
                    }
                });
            }

            const pdfBytes = await pdfDoc.save();
            return {
                pdfBytes,
                pageCount: sections.length,
                previewPages
            };
        } finally {
            iframe.remove();
        }
    }

    window.AuraWordToPdf = {
        convertDocxToPdf,
        ensureDependencies
    };
})();
