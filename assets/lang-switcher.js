/**
 * AuraToolkit360 - Global Multilingual Language Switcher
 * Handles intelligent URL path resolution, persistence, and accessible dropdown.
 */
(function() {
    const SUPPORTED_LANGS = [
        { code: 'en', label: 'English', flag: '🇺🇸', dir: 'ltr' },
        { code: 'es', label: 'Español', flag: '🇪🇸', dir: 'ltr' },
        { code: 'fr', label: 'Français', flag: '🇫🇷', dir: 'ltr' },
        { code: 'de', label: 'Deutsch', flag: '🇩🇪', dir: 'ltr' },
        { code: 'pt', label: 'Português', flag: '🇧🇷', dir: 'ltr' },
        { code: 'ar', label: 'العربية', flag: '🇸🇦', dir: 'rtl' }
    ];
    const TRANSLATION_NOTICES = {
        es: 'El contenido principal de esta página aún está en inglés; la traducción está en revisión.',
        fr: 'Le contenu principal de cette page est encore en anglais ; la traduction est en cours de révision.',
        de: 'Der Hauptinhalt dieser Seite ist noch auf Englisch; die Übersetzung wird geprüft.',
        pt: 'O conteúdo principal desta página ainda está em inglês; a tradução está em revisão.',
        ar: 'المحتوى الرئيسي لهذه الصفحة ما زال باللغة الإنجليزية؛ الترجمة قيد المراجعة.'
    };

    function getCurrentLang() {
        const path = window.location.pathname;
        const match = path.match(/^\/(es|fr|de|pt|ar)(\/|$)/);
        return match ? match[1] : 'en';
    }

    function getCleanBasePath() {
        let path = window.location.pathname;
        path = path.replace(/^\/(es|fr|de|pt|ar)(\/|$)/, '/');
        if (!path.startsWith('/')) path = '/' + path;
        return path;
    }

    function buildLangUrl(targetCode) {
        const basePath = getCleanBasePath();
        if (targetCode === 'en') {
            return basePath;
        }
        return '/' + targetCode + (basePath === '/' ? '/' : basePath);
    }

    function showTranslationNotice(currentCode) {
        const robots = document.querySelector('meta[name="robots"]');
        const noticeText = TRANSLATION_NOTICES[currentCode];
        const main = document.querySelector('main');
        if (!noticeText || !robots || !/\bnoindex\b/i.test(robots.content) || !main) {
            return;
        }

        const notice = document.createElement('aside');
        notice.className = 'translation-status-notice';
        notice.setAttribute('role', 'status');
        notice.textContent = noticeText + ' ';

        const link = document.createElement('a');
        link.href = getCleanBasePath();
        link.textContent = currentCode === 'es' ? 'Ver en inglés' :
            currentCode === 'fr' ? 'Voir en anglais' :
            currentCode === 'de' ? 'Auf Englisch ansehen' :
            currentCode === 'pt' ? 'Ver em inglês' : 'عرض باللغة الإنجليزية';
        notice.appendChild(link);
        main.prepend(notice);
    }

    function initLangSwitcher() {
        const currentCode = getCurrentLang();
        const currentObj = SUPPORTED_LANGS.find(l => l.code === currentCode) || SUPPORTED_LANGS[0];

        // Update any current-lang indicator labels
        document.querySelectorAll('.lang-current-label').forEach(el => {
            el.textContent = currentObj.code.toUpperCase();
        });
        document.querySelectorAll('.lang-current-flag').forEach(el => {
            el.textContent = currentObj.flag;
        });

        // Set up links inside desktop and mobile dropdowns
        document.querySelectorAll('.lang-dropdown-menu a[data-lang], .mobile-lang-grid a[data-lang]').forEach(link => {
            const langCode = link.getAttribute('data-lang');
            link.href = buildLangUrl(langCode);
            if (langCode === currentCode) {
                link.classList.add('active');
            } else {
                link.classList.remove('active');
            }
        });

        showTranslationNotice(currentCode);
    }

    window.toggleLangDropdown = function(e) {
        if (e) e.stopPropagation();
        const dropdown = document.getElementById('langDropdownMenu');
        if (dropdown) {
            const isOpen = dropdown.classList.toggle('show');
            dropdown.style.display = isOpen ? 'flex' : 'none';
            const btn = document.getElementById('langSwitcherBtn');
            if (btn) btn.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
        }
    };

    // Close on outside click or ESC key
    document.addEventListener('click', function(e) {
        const dropdown = document.getElementById('langDropdownMenu');
        const btn = document.getElementById('langSwitcherBtn');
        if (dropdown && dropdown.classList.contains('show')) {
            if (!dropdown.contains(e.target) && (!btn || !btn.contains(e.target))) {
                dropdown.classList.remove('show');
                dropdown.style.display = 'none';
                if (btn) btn.setAttribute('aria-expanded', 'false');
            }
        }
    });

    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') {
            const dropdown = document.getElementById('langDropdownMenu');
            if (dropdown && dropdown.classList.contains('show')) {
                dropdown.classList.remove('show');
                dropdown.style.display = 'none';
                const btn = document.getElementById('langSwitcherBtn');
                if (btn) btn.setAttribute('aria-expanded', 'false');
            }
        }
    });

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initLangSwitcher);
    } else {
        initLangSwitcher();
    }
})();
