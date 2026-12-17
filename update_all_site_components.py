import os
import re

HEADER_NAV_DROPDOWNS = """                    <!-- 1. Tools & Converters Dropdown -->
                    <div class="nav-item-dropdown">
                        <a href="/converter/" class="nav-link {active_converter}">Tools &amp; Converters <span class="nav-chevron">▾</span></a>
                        <div class="nav-dropdown-content">
                            <div class="dropdown-group-title">Popular Converters</div>
                            <a href="/converter/pdf-to-word/"><span class="nav-dd-label">PDF to Word</span><svg class="nav-dd-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line></svg></a>
                            <a href="/converter/word-to-pdf/"><span class="nav-dd-label">Word to PDF</span><svg class="nav-dd-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="12" y1="18" x2="12" y2="12"></line><line x1="9" y1="15" x2="15" y2="15"></line></svg></a>
                            <a href="/converter/merge-pdf/"><span class="nav-dd-label">Merge PDF</span><svg class="nav-dd-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="2" width="13" height="13" rx="2"></rect><path d="M4 8v12a2 2 0 0 0 2 2h12"></path></svg></a>
                            <a href="/converter/compress-pdf/"><span class="nav-dd-label">Compress PDF</span><svg class="nav-dd-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14h6m0 0v6m0-6L3 21m17-7h-6m0 0v6m0-6l7 7M14 4h6m0 0v6m0-6l-7 7M4 10h6m0 0V4m0 6L3 3"></path></svg></a>
                            <a href="/converter/split-pdf/"><span class="nav-dd-label">Split PDF</span><svg class="nav-dd-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="6" r="3"></circle><circle cx="6" cy="18" r="3"></circle><line x1="20" y1="4" x2="8.12" y2="15.88"></line><line x1="14.47" y1="14.48" x2="20" y2="20"></line><line x1="8.12" y1="8.12" x2="12" y2="12"></line></svg></a>
                            <a href="/converter/ocr-to-text/"><span class="nav-dd-label">OCR to Text</span><svg class="nav-dd-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg></a>
                            <a href="/converter/" class="dropdown-view-all">Explore All 59+ In-Browser Tools →</a>
                        </div>
                    </div>

                    <!-- 2. Career & HR Suite Dropdown -->
                    <div class="nav-item-dropdown">
                        <a href="/resume-cv-maker/" class="nav-link {active_career}">Career &amp; HR <span class="nav-chevron">▾</span></a>
                        <div class="nav-dropdown-content">
                            <div class="dropdown-group-title">Job Seeker Tools</div>
                            <a href="/resume-cv-maker/"><span class="nav-dd-label">ATS Resume Builder</span><span class="nav-dd-right"><span class="nav-tag-badge">12 Templates</span><svg class="nav-dd-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline></svg></span></a>
                            <a href="/resume-score-checker/"><span class="nav-dd-label">ATS Score Checker</span><span class="nav-dd-right"><span class="nav-tag-badge">Match</span><svg class="nav-dd-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="6"></circle><circle cx="12" cy="12" r="2"></circle></svg></span></a>
                            <a href="/cover-letter-maker/"><span class="nav-dd-label">Cover Letter Builder</span><svg class="nav-dd-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"></path><polyline points="22,6 12,13 2,6"></polyline></svg></a>
                            <div class="dropdown-divider"></div>
                            <div class="dropdown-group-title">HR &amp; Recruitment</div>
                            <a href="/hr-helper/"><span class="nav-dd-label">HR Bulk Screener</span><span class="nav-dd-right"><span class="nav-tag-badge">300+ CVs</span><svg class="nav-dd-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg></span></a>
                        </div>
                    </div>

                    <!-- 3. Resources Dropdown -->
                    <div class="nav-item-dropdown">
                        <a href="/blogs/" class="nav-link {active_resources}">Resources <span class="nav-chevron">▾</span></a>
                        <div class="nav-dropdown-content">
                            <a href="/blogs/"><span class="nav-dd-label">Career &amp; Tech Blogs</span><svg class="nav-dd-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path></svg></a>
                            <a href="/about/"><span class="nav-dd-label">About AuraToolkit360</span><svg class="nav-dd-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="16" x2="12" y2="12"></line><line x1="12" y1="8" x2="12.01" y2="8"></line></svg></a>
                            <a href="/about/#privacy"><span class="nav-dd-label">Privacy Architecture</span><svg class="nav-dd-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg></a>
                            <a href="/contact/"><span class="nav-dd-label">Help &amp; Support</span><svg class="nav-dd-icon" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path></svg></a>
                        </div>
                    </div>"""

FOOTER_SHARE_HTML = """                <div class="footer-share-row">
                    <button type="button" class="footer-share-btn btn-share-wa" onclick="AuraShare.whatsapp()" title="Share on WhatsApp" aria-label="Share on WhatsApp">
                        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"></path></svg>
                        <span>WhatsApp</span>
                    </button>
                    <button type="button" class="footer-share-btn btn-share-li" onclick="AuraShare.linkedin()" title="Share on LinkedIn" aria-label="Share on LinkedIn">
                        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"></path><rect x="2" y="9" width="4" height="12"></rect><circle cx="4" cy="4" r="2"></circle></svg>
                        <span>LinkedIn</span>
                    </button>
                    <button type="button" class="footer-share-btn btn-share-x" onclick="AuraShare.twitter()" title="Share on X" aria-label="Share on X">
                        <svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>
                        <span>Post on X</span>
                    </button>
                    <button type="button" class="footer-share-btn btn-share-copy" onclick="AuraShare.copyLink(this)" title="Copy Link to Clipboard" aria-label="Copy Link">
                        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"></path><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"></path></svg>
                        <span>Copy Link</span>
                    </button>
                </div>"""

print("Component constants defined successfully.")
