const fs = require('fs');
const path = require('path');

const ROOT_DIR = path.resolve(__dirname, '..');
const SITE_URL = 'https://auratoolkit360.com';
const LANGS = JSON.parse(fs.readFileSync(path.join(__dirname, 'languages.json'), 'utf8'));
const PAGES = ['', 'converter/', 'resume-cv-maker/', 'resume-score-checker/', 'hr-helper/'];
const failures = [];

for (const lang of LANGS) {
    for (const page of PAGES) {
        const relativeFile = page
            ? path.join(ROOT_DIR, lang.code, page, 'index.html')
            : path.join(ROOT_DIR, lang.code, 'index.html');
        const route = `/${lang.code}/${page}`;

        if (!fs.existsSync(relativeFile)) {
            failures.push(`Missing localized route file: ${relativeFile}`);
            continue;
        }

        const html = fs.readFileSync(relativeFile, 'utf8');
        const robots = html.match(/<meta\s+name="robots"\s+content="([^"]+)"/i);
        const canonical = html.match(/<link\s+rel="canonical"\s+href="([^"]+)"/i);
        const expectedCanonical = `${SITE_URL}/${page}`;

        if (!robots || !/\bnoindex\b/i.test(robots[1])) {
            failures.push(`Localized route is not noindex: ${route}`);
        }
        if (!canonical || canonical[1] !== expectedCanonical) {
            failures.push(`Localized route has an unexpected canonical: ${route}`);
        }
        if (/<link\s+rel="alternate"\s+hreflang=/i.test(html)) {
            failures.push(`Unreviewed localized route still advertises hreflang: ${route}`);
        }
    }
}

const sitemap = fs.readFileSync(path.join(ROOT_DIR, 'sitemap.xml'), 'utf8');
for (const match of sitemap.matchAll(/<loc>(.*?)<\/loc>/g)) {
    const url = match[1];
    if (new RegExp(`^${SITE_URL}/(${LANGS.map(lang => lang.code).join('|')})(/|$)`).test(url)) {
        failures.push(`Unreviewed localized route remains in sitemap: ${url}`);
    }
}

if (failures.length) {
    console.error(failures.join('\n'));
    process.exitCode = 1;
} else {
    console.log(`Verified ${LANGS.length * PAGES.length} unreviewed locale routes are noindex, canonicalized to English, and excluded from the sitemap.`);
    console.log('No localized pages were generated. Add human-reviewed translated source content before publishing locale routes.');
}
