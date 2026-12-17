/**
 * AuraToolkit360 — Luxury Animation & Micro-Interactions FX Engine
 * Lightweight, zero-dependency, 60fps hardware accelerated
 */
(function(window) {
    'use strict';

    const AuraFX = {
        /**
         * Smooth CountUp Number Animation (Ease-out Quart)
         */
        animateCount: function(el, target, duration = 800, prefix = '', suffix = '', decimals = 0) {
            if (!el) return;
            const targetNum = typeof target === 'number' ? target : parseFloat(String(target).replace(/[^0-9.-]+/g, '')) || 0;
            const startNum = 0;
            const startTime = performance.now();

            function easeOutQuart(x) {
                return 1 - Math.pow(1 - x, 4);
            }

            function update(now) {
                const elapsed = now - startTime;
                const progress = Math.min(elapsed / duration, 1);
                const currentVal = startNum + (targetNum - startNum) * easeOutQuart(progress);

                const formatted = decimals > 0 
                    ? currentVal.toFixed(decimals) 
                    : Math.round(currentVal).toLocaleString();

                el.textContent = `${prefix}${formatted}${suffix}`;

                if (progress < 1) {
                    requestAnimationFrame(update);
                } else {
                    const finalFormatted = decimals > 0 
                        ? targetNum.toFixed(decimals) 
                        : Math.round(targetNum).toLocaleString();
                    el.textContent = `${prefix}${finalFormatted}${suffix}`;
                }
            }

            requestAnimationFrame(update);
        },

        /**
         * High-Performance Canvas Confetti Burst
         */
        confetti: function() {
            let canvas = document.getElementById('auraConfettiCanvas');
            if (!canvas) {
                canvas = document.createElement('canvas');
                canvas.id = 'auraConfettiCanvas';
                document.body.appendChild(canvas);
            }
            const ctx = canvas.getContext('2d');
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;

            const particles = [];
            const colors = ['#38bdf8', '#818cf8', '#c084fc', '#34d399', '#fbbf24', '#f472b6'];

            for (let i = 0; i < 70; i++) {
                particles.push({
                    x: canvas.width / 2 + (Math.random() - 0.5) * 200,
                    y: canvas.height * 0.45,
                    vx: (Math.random() - 0.5) * 14,
                    vy: (Math.random() - 1) * 12 - 4,
                    size: Math.random() * 8 + 4,
                    color: colors[Math.floor(Math.random() * colors.length)],
                    tilt: Math.random() * 10,
                    tiltAngle: 0,
                    tiltSpeed: Math.random() * 0.1 + 0.05,
                    opacity: 1
                });
            }

            let animId;
            function render() {
                ctx.clearRect(0, 0, canvas.width, canvas.height);
                let alive = 0;

                particles.forEach(p => {
                    p.x += p.vx;
                    p.y += p.vy;
                    p.vy += 0.35; // gravity
                    p.tiltAngle += p.tiltSpeed;
                    p.tilt = Math.sin(p.tiltAngle) * 12;
                    p.opacity -= 0.012;

                    if (p.opacity > 0) {
                        alive++;
                        ctx.fillStyle = p.color;
                        ctx.globalAlpha = Math.max(0, p.opacity);
                        ctx.beginPath();
                        ctx.ellipse(p.x, p.y, p.size, Math.abs(p.tilt), p.tiltAngle, 0, 2 * Math.PI);
                        ctx.fill();
                    }
                });

                if (alive > 0) {
                    animId = requestAnimationFrame(render);
                } else {
                    cancelAnimationFrame(animId);
                    ctx.clearRect(0, 0, canvas.width, canvas.height);
                }
            }

            render();
        },

        /**
         * Dynamic Mouse-Follower Radial Border Glow (Linear/Raycast style)
         */
        initCardGlow: function() {
            document.querySelectorAll('.aura-glow-card, .tool-card, .trending-card').forEach(card => {
                card.addEventListener('mousemove', function(e) {
                    const rect = card.getBoundingClientRect();
                    const x = e.clientX - rect.left;
                    const y = e.clientY - rect.top;
                    card.style.setProperty('--mouse-x', `${x}px`);
                    card.style.setProperty('--mouse-y', `${y}px`);
                });
            });
        },

        /**
         * Slick Toast Notification
         */
        toast: function(msg, icon = '✨') {
            let container = document.getElementById('auraToastBox');
            if (!container) {
                container = document.createElement('div');
                container.id = 'auraToastBox';
                container.style.cssText = 'position:fixed;bottom:24px;right:24px;display:flex;flex-direction:column;gap:8px;z-index:999999;pointer-events:none;';
                document.body.appendChild(container);
            }

            const toast = document.createElement('div');
            toast.style.cssText = 'background:rgba(15,23,42,0.92);backdrop-filter:blur(12px);border:1px solid rgba(56,189,248,0.3);color:#f8fafc;padding:0.75rem 1.25rem;border-radius:12px;font-size:0.88rem;font-weight:600;display:flex;align-items:center;gap:0.5rem;box-shadow:0 12px 30px rgba(0,0,0,0.35);transform:translateY(20px);opacity:0;transition:all 0.3s cubic-bezier(0.16,1,0.3,1);';
            toast.innerHTML = `<span>${icon}</span><span>${msg}</span>`;
            container.appendChild(toast);

            requestAnimationFrame(() => {
                toast.style.transform = 'translateY(0)';
                toast.style.opacity = '1';
            });

            setTimeout(() => {
                toast.style.transform = 'translateY(10px)';
                toast.style.opacity = '0';
                setTimeout(() => toast.remove(), 300);
            }, 2500);
        }
    };

    // Global Mobile Navigation Toggle
    window.toggleMobileMenu = function() {
        const drawer = document.getElementById('mobileNavDrawer');
        const hamburger = document.getElementById('navHamburger');
        if (drawer) {
            drawer.classList.toggle('open');
            const isOpen = drawer.classList.contains('open');
            if (hamburger) {
                hamburger.classList.toggle('active', isOpen);
                hamburger.setAttribute('aria-expanded', isOpen);
            }
        }
    };

    // Global Bookmark Handler
    window.bookmarkSite = function() {
        if (navigator.userAgent.toLowerCase().indexOf('mac') !== -1) {
            alert('Press Cmd + D to bookmark AuraToolkit360!');
        } else {
            alert('Press Ctrl + D to bookmark AuraToolkit360!');
        }
    };

    // Global Language Switcher Toggle
    window.toggleLangDropdown = function(e) {
        if (e) e.stopPropagation();
        const menu = document.getElementById('langDropdownMenu');
        const btn = document.getElementById('langSwitcherBtn');
        if (menu) {
            menu.classList.toggle('show');
            if (btn) btn.setAttribute('aria-expanded', menu.classList.contains('show'));
        }
    };

    document.addEventListener('click', function(e) {
        const menu = document.getElementById('langDropdownMenu');
        const btn = document.getElementById('langSwitcherBtn');
        if (menu && menu.classList.contains('show')) {
            if (!menu.contains(e.target) && (!btn || !btn.contains(e.target))) {
                menu.classList.remove('show');
                if (btn) btn.setAttribute('aria-expanded', 'false');
            }
        }
        const drawer = document.getElementById('mobileNavDrawer');
        const hamburger = document.getElementById('navHamburger');
        if (drawer && drawer.classList.contains('open')) {
            if (!drawer.contains(e.target) && (!hamburger || !hamburger.contains(e.target))) {
                drawer.classList.remove('open');
                if (hamburger) {
                    hamburger.classList.remove('active');
                    hamburger.setAttribute('aria-expanded', 'false');
                }
            }
        }
    });

    // Global Language Dropdown Fallback
    if (!window.toggleLangDropdown) {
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
    }

    // Theme toggle neutralized (site runs permanently on signature Dark Luxury mode)
    window.toggleAuraTheme = function() {};

    // PWA Install Fallback
    if (!window.installPwaApp) {
        window.installPwaApp = function() {
            alert('To install AuraToolkit360 on your device:\n\n• Chrome/Edge (Desktop): Click the install icon in the URL address bar.\n• Android: Tap the three dots (⋮) and select "Install app" or "Add to Home Screen".\n• iPhone/iPad: Tap the Share button (⎋) and select "Add to Home Screen".');
        };
    }

    // Highlight Active Navigation Link Automatically
    function highlightActiveNav() {
        const path = window.location.pathname;
        const normalized = path.replace(/\/$/, '') || '/';

        document.querySelectorAll('.navbar .nav-link, .mobile-nav-item, .mobile-nav-sub-item').forEach(link => {
            const href = link.getAttribute('href');
            if (!href) return;
            const linkNorm = href.replace(/\/$/, '') || '/';
            if (linkNorm === '/' && normalized === '/') {
                link.classList.add('active');
            } else if (linkNorm !== '/' && (normalized === linkNorm || normalized.startsWith(linkNorm + '/'))) {
                link.classList.add('active');
            } else if (linkNorm === '/' && normalized !== '/') {
                link.classList.remove('active');
            }
        });

        // Also highlight parent dropdown triggers
        document.querySelectorAll('.nav-item-dropdown').forEach(dropdown => {
            const childLinks = dropdown.querySelectorAll('.nav-dropdown-content a');
            let isChildActive = false;
            childLinks.forEach(cl => {
                const href = cl.getAttribute('href');
                if (!href) return;
                const linkNorm = href.replace(/\/$/, '') || '/';
                if (linkNorm !== '/' && (normalized === linkNorm || normalized.startsWith(linkNorm + '/'))) {
                    isChildActive = true;
                }
            });
            const trigger = dropdown.querySelector(':scope > .nav-link');
            if (trigger && isChildActive) {
                trigger.classList.add('active');
            }
        });
    }

    /**
     * Universal FAQ Accordion Handler (Graphite & Copper Design System)
     * Rules: 1st open by default, all others closed, one open at a time (accordion loop),
     * smooth arrow rotation.
     */
    function initAuraFAQs() {
        const containers = document.querySelectorAll('.faq-accordion, .faq-list, .faq-container');
        const groups = [];

        if (containers.length > 0) {
            containers.forEach(c => groups.push(c));
        } else {
            const allItems = Array.from(document.querySelectorAll('.faq-item'));
            const parentSet = new Set(allItems.map(it => it.parentElement).filter(Boolean));
            parentSet.forEach(p => groups.push(p));
        }

        groups.forEach(group => {
            const items = Array.from(group.querySelectorAll(':scope > .faq-item, .faq-item'));
            if (items.length === 0) return;

            items.forEach((item, idx) => {
                const q = item.querySelector('.faq-question, .faq-q');
                if (!q) return;

                // Remove any question mark icons or emojis
                const oldIcons = q.querySelectorAll('.faq-q-icon, .q-mark, .faq-mark');
                oldIcons.forEach(el => el.remove());
                for (let node of Array.from(q.childNodes)) {
                    if (node.nodeType === 3) { // TEXT_NODE
                        node.textContent = node.textContent.replace(/^[❓\?]\s*/, '');
                    }
                }

                // Ensure arrow down icon is present on the right
                let arrow = q.querySelector('.faq-icon-arrow');
                if (!arrow) {
                    arrow = document.createElement('span');
                    arrow.className = 'faq-icon-arrow';
                    arrow.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>';
                    q.appendChild(arrow);
                }

                // 1st open by default, others closed
                if (idx === 0) {
                    item.classList.add('active');
                } else {
                    item.classList.remove('active', 'open');
                }

                // Accordion click handler: one open at a time (loop)
                if (!q._auraFaqBound) {
                    q._auraFaqBound = true;
                    q.addEventListener('click', function(e) {
                        e.preventDefault();
                        const wasActive = item.classList.contains('active');
                        // Close all other items in this group
                        items.forEach(it => it.classList.remove('active', 'open'));
                        // Toggle this item
                        if (!wasActive) {
                            item.classList.add('active');
                        }
                    });
                }
            });
        });
    }

    // Universal AuraShare helper for footer buttons across all pages
    if (!window.AuraShare) {
        window.AuraShare = {
            getDefaultUrl: function() {
                var canonical = document.querySelector('link[rel="canonical"]');
                return canonical ? canonical.href : window.location.href.split('#')[0];
            },
            getDefaultText: function() {
                var title = document.title.split('|')[0].trim();
                return "Check out " + title + " on AuraToolkit360 — 100% Free, Private In-Browser Tools:";
            },
            whatsapp: function() {
                var text = this.getDefaultText() + " " + this.getDefaultUrl();
                window.open("https://api.whatsapp.com/send?text=" + encodeURIComponent(text), '_blank', 'noopener,noreferrer');
            },
            linkedin: function() {
                window.open("https://www.linkedin.com/sharing/share-offsite/?url=" + encodeURIComponent(this.getDefaultUrl()), '_blank', 'noopener,noreferrer,width=600,height=600');
            },
            twitter: function() {
                window.open("https://twitter.com/intent/tweet?text=" + encodeURIComponent(this.getDefaultText()) + "&url=" + encodeURIComponent(this.getDefaultUrl()), '_blank', 'noopener,noreferrer,width=600,height=500');
            },
            copyLink: function(btn) {
                var url = this.getDefaultUrl();
                var originalHtml = btn ? btn.innerHTML : '';
                var showCopied = function() {
                    if (btn) {
                        btn.classList.add('copied');
                        btn.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg><span>Copied!</span>';
                        setTimeout(function() {
                            btn.classList.remove('copied');
                            btn.innerHTML = originalHtml;
                        }, 2500);
                    }
                };
                if (navigator.clipboard && window.isSecureContext) {
                    navigator.clipboard.writeText(url).then(showCopied).catch(function() {
                        fallbackCopy(url, showCopied);
                    });
                } else {
                    fallbackCopy(url, showCopied);
                }
                function fallbackCopy(text, cb) {
                    var ta = document.createElement('textarea');
                    ta.value = text;
                    ta.style.position = 'fixed';
                    ta.style.left = '-9999px';
                    document.body.appendChild(ta);
                    ta.focus();
                    ta.select();
                    try { document.execCommand('copy'); cb(); } catch (e) { prompt("Copy link:", text); }
                    document.body.removeChild(ta);
                }
            }
        };
    }

    window.initAuraFAQs = initAuraFAQs;
    window.AuraFX = AuraFX;

    document.addEventListener('DOMContentLoaded', () => {
        AuraFX.initCardGlow();
        highlightActiveNav();
        initAuraFAQs();
    });
})(window);

