import os
import re

base_dir = r"c:\Users\Ali Raza Bhatti\Desktop\AuraToolKit 360"

# ==========================================
# 1. EXPAND TERMS OF SERVICE
# ==========================================
terms_card_html = """    <div class="container">
        <div class="card">
            <h1>Terms of Service</h1>
            <p class="subtitle">Effective Date: October 2026 &bull; Last Revised: October 8, 2026</p>
            <p>Welcome to <strong>AuraToolkit360</strong> ("we", "our", "us", or "AuraToolkit360"). These Terms of Service ("Terms") govern your access to and use of our website located at <a href="https://auratoolkit360.com/">auratoolkit360.com</a>, including all associated tools, file converters, ATS resume checkers, resume builders, calculators, web utilities, and digital services (collectively, the "Services").</p>
            <p>By accessing, browsing, or using any part of AuraToolkit360, you acknowledge that you have read, understood, and agree to be bound by these Terms and our <a href="/privacy-policy/">Privacy Policy</a>. If you do not agree with any part of these Terms, you must immediately discontinue using our Services.</p>

            <hr class="separator">

            <h2>1. Service Overview &amp; Zero-Knowledge Architecture</h2>
            <p>AuraToolkit360 provides client-side productivity utilities designed for privacy-conscious users, job seekers, educators, developers, and HR professionals. Our tools include in-browser PDF conversion, document formatting, image compression, calculations, and ATS resume scanning algorithms.</p>
            <p><strong>Client-Side Execution:</strong> Our core utilities operate under a zero-knowledge architecture. File conversions, resume parsing, and calculations take place directly within your browser's local sandbox utilizing HTML5, WebAssembly, and JavaScript APIs. Unless explicitly stated otherwise, your private files and uploaded documents are never transferred to, processed by, or permanently stored on our remote web servers.</p>

            <h2>2. Permitted Use &amp; Eligibility</h2>
            <p>You must be at least 13 years of age (or the minimum legal age required in your jurisdiction) to use our Services. By using AuraToolkit360, you represent and warrant that:</p>
            <ul>
                <li>You will use the Services solely for lawful personal, professional, or educational purposes in full compliance with all local, national, and international laws.</li>
                <li>You will not use automated scripts, bots, spiders, or crawlers to flood, scrape, disrupt, or degrade our web infrastructure or service performance.</li>
                <li>You will not attempt to decompile, reverse-engineer, exploit, or inject malicious payloads, viruses, or cross-site scripting into our web interfaces.</li>
                <li>You hold all necessary legal rights, copyrights, and licenses for any text, document, image, or media you process through our tools.</li>
            </ul>

            <h2>3. Intellectual Property Rights &amp; User Content Ownership</h2>
            <p><strong>Your Content:</strong> You retain complete, unconditional ownership of all documents, resumes, images, code, and text you input or convert through our tools. AuraToolkit360 claims zero ownership, license, or intellectual property rights over your user content.</p>
            <p><strong>Our Platform IP:</strong> The design, layout, graphics, brand logos, code, domain names, stylesheets, custom algorithms, and editorial guides published on AuraToolkit360 are the exclusive property of AuraToolkit360 and TeamHatch, protected by international copyright, trademark, and unfair competition laws. You may not duplicate, mirror, resell, or distribute our platform code or content without prior written authorization.</p>

            <h2>4. Third-Party Advertising &amp; Google AdSense Disclosure</h2>
            <p>AuraToolkit360 is committed to keeping core tools free for everyone. To maintain high-speed hosting and ongoing development, we display third-party advertisements served by Google AdSense and affiliated advertising partners.</p>
            <ul>
                <li><strong>Cookies &amp; Tracking:</strong> Google AdSense uses cookies, including the DoubleClick DART cookie, to serve advertisements based on prior visits to our website or other internet sites.</li>
                <li><strong>Ad Preferences:</strong> You can manage or disable personalized advertising at any time by visiting <a href="https://adssettings.google.com/" target="_blank" rel="noopener">Google Ads Settings</a> or through our interactive Cookie Consent banner.</li>
                <li><strong>External Sponsors:</strong> We do not endorse, guarantee, or assume liability for products, services, or claims advertised through third-party ad networks on our website.</li>
            </ul>

            <h2>5. Disclaimer of Warranties ("As-Is" Basis)</h2>
            <p>AuraToolkit360 provides all tools, calculators, templates, and guides on an <strong>"as-is"</strong> and <strong>"as-available"</strong> basis without warranties of any kind, whether express, statutory, or implied. To the fullest extent permissible by applicable law, AuraToolkit360 disclaims all warranties, including but not limited to:</p>
            <ul>
                <li>Warranties of merchantability, fitness for a particular purpose, and non-infringement.</li>
                <li>Warranties that tool outputs, conversions, calculations, or ATS resume matching scores will be completely error-free, uninterrupted, or fully accurate.</li>
                <li>Warranties that using our ATS tools will guarantee interviews, job offers, or specific employment outcomes.</li>
            </ul>

            <h2>6. Limitation of Liability</h2>
            <p>Under no circumstances shall AuraToolkit360, its founders, contributors, affiliates, or licensors be liable for any direct, indirect, incidental, consequential, special, punitive, or exemplary damages arising out of or related to:</p>
            <ul>
                <li>Your access to, use of, or inability to use our tools or website.</li>
                <li>Any corruption, loss of data, formatting discrepancies, or calculation variations resulting from client-side processing.</li>
                <li>Unavailability of third-party CDNs, external links, or network latency.</li>
            </ul>
            <p>Your sole and exclusive remedy for dissatisfaction with the Services is to stop using AuraToolkit360.</p>

            <h2>7. External Links &amp; Third-Party Services</h2>
            <p>Our website and blog articles may contain links to external third-party resources, software repositories, or educational references. We have no control over the content, security policies, or practices of external websites and assume no responsibility for them.</p>

            <h2>8. Modifications to Terms &amp; Services</h2>
            <p>We reserve the right, at our sole discretion, to modify, update, or replace these Terms at any time without prior notice. Any changes will become effective immediately upon posting to this page with an updated "Last Revised" date. Your continued use of the website following any changes constitutes acceptance of the new Terms.</p>

            <h2>9. Governing Law &amp; Jurisdiction</h2>
            <p>These Terms of Service and any disputes arising out of or related to your use of AuraToolkit360 shall be governed by and construed in accordance with the laws of Pakistan, without regard to its conflict of law principles. Any legal actions or proceedings shall be instituted in the competent courts of Lahore, Pakistan.</p>

            <h2>10. Contact &amp; Legal Notices</h2>
            <p>If you have any questions, concerns, feedback, or legal inquiries regarding these Terms of Service, please reach out to us:</p>
            <div class="tool-block" style="margin-top: 1rem;">
                <p style="margin-bottom: 0.3rem;"><strong>AuraToolkit360 Legal &amp; Compliance Team</strong></p>
                <p style="margin-bottom: 0.3rem;">📧 Email: <a href="mailto:info@auratoolkit360.com">info@auratoolkit360.com</a></p>
                <p style="margin-bottom: 0.3rem;">📍 Location: Lahore, Pakistan</p>
                <p style="margin-bottom: 0;">🌐 Website: <a href="https://auratoolkit360.com/">https://auratoolkit360.com</a></p>
            </div>
        </div>
    </div>"""

terms_path = os.path.join(base_dir, "terms", "index.html")
if os.path.exists(terms_path):
    with open(terms_path, "r", encoding="utf-8") as f:
        t_content = f.read()
    t_content = re.sub(r'<div class="container">\s*<div class="card">.*?</div>\s*</div>', terms_card_html, t_content, flags=re.DOTALL)
    with open(terms_path, "w", encoding="utf-8") as f:
        f.write(t_content)
    print("Expanded terms/index.html successfully.")


# ==========================================
# 2. EXPAND DISCLAIMER
# ==========================================
disclaimer_card_html = """    <div class="container">
        <div class="card">
            <h1>Legal &amp; Service Disclaimer</h1>
            <p class="subtitle">Effective Date: October 2026 &bull; Last Revised: October 8, 2026</p>
            <p>The information, utilities, conversion algorithms, ATS resume evaluation systems, calculators, and educational guides provided on <strong>AuraToolkit360</strong> (<a href="https://auratoolkit360.com/">auratoolkit360.com</a>) are published in good faith for general informational, educational, and productivity purposes only.</p>
            <p>By using AuraToolkit360, you agree to the conditions and disclaimers outlined on this page. If you do not accept these disclaimers, please discontinue use of the site immediately.</p>

            <hr class="separator">

            <h2>1. No Professional or Employment Guarantee</h2>
            <p>AuraToolkit360 provides tools designed to simulate ATS (Applicant Tracking System) keyword parsing, formatting checks, and score analysis. While our scanning algorithms are modeled after standard recruitment screening practices (such as Workday, Greenhouse, Taleo, and iCIMS):</p>
            <ul>
                <li>Our ATS score checkers, resume builders, and candidate evaluation tools <strong>do not guarantee job interviews, placement, employment, or hiring decisions</strong>.</li>
                <li>Recruiting methodologies vary significantly across employers, human resource departments, and hiring managers. Proprietary algorithms and human judgment ultimately dictate actual job candidate selection.</li>
                <li>The feedback, scores, and improvement suggestions generated by our tools should be used as guidance alongside your own professional discretion.</li>
            </ul>

            <h2>2. File Conversion &amp; Technical Accuracy Disclaimer</h2>
            <p>Our document converters (including PDF to Word, Word to PDF, Excel to CSV, OCR image-to-text, and image compression tools) operate entirely within client-side browser memory via WebAssembly and HTML5 APIs.</p>
            <ul>
                <li>While we strive for high conversion fidelity, complex typography, multi-column tables, scanned images, proprietary fonts, or encrypted documents may result in formatting variations.</li>
                <li>AuraToolkit360 does not warrant that converted files will be 100% identical in structure or layout to original source files.</li>
                <li>Users are strongly advised to keep permanent backups of all original source files prior to processing and to review output documents carefully before submitting them for formal or legal uses.</li>
            </ul>

            <h2>3. Calculators &amp; Financial Utilities Disclaimer</h2>
            <p>All calculations generated by our financial, mathematical, and health tools (such as Currency Converter, Loan EMI Calculator, Percentage Calculator, Age Calculator, and BMI Calculator) are intended strictly for illustrative and educational estimations:</p>
            <ul>
                <li><strong>Financial Tools:</strong> Currency rates and loan amortization calculations are subject to market fluctuations, bank fee structures, and regional regulatory variances. They do not constitute certified financial, tax, or investment advice.</li>
                <li><strong>Health &amp; BMI Tools:</strong> Body Mass Index is a broad statistical indicator and does not replace diagnostic evaluations or medical advice from licensed healthcare practitioners.</li>
            </ul>

            <h2>4. Third-Party Advertisements &amp; Google AdSense</h2>
            <p>AuraToolkit360 participates in the Google AdSense program and may display contextual banner advertisements, links, and commercial messages from third-party advertising networks:</p>
            <ul>
                <li>We do not control, endorse, monitor, or make any representations regarding the quality, safety, accuracy, or legality of products or services advertised by third parties.</li>
                <li>Any transactions, contracts, or interactions entered into with advertisers found on or through our website are solely between you and the respective third party.</li>
            </ul>

            <h2>5. External Web Links Disclaimer</h2>
            <p>Our website, blog articles, and documentation may contain hyperlinks to external websites that are not operated, maintained, or controlled by AuraToolkit360. We do not guarantee the completeness, relevance, timeliness, or accuracy of information found on external third-party sites.</p>

            <h2>6. Limitation of Liability</h2>
            <p>To the maximum extent permitted by applicable law, in no event shall AuraToolkit360, TeamHatch, its creators, or affiliates be liable for any direct, indirect, special, incidental, consequential, or punitive damages (including loss of data, missed job opportunities, business interruption, or financial losses) arising out of or in connection with the use or inability to use this website or its tools.</p>

            <h2>7. Inquiries &amp; Questions</h2>
            <p>If you have questions, feedback, or require clarification regarding any aspect of this disclaimer, please contact us:</p>
            <div class="tool-block" style="margin-top: 1rem;">
                <p style="margin-bottom: 0.3rem;"><strong>AuraToolkit360 Support &amp; Compliance</strong></p>
                <p style="margin-bottom: 0.3rem;">📧 Email: <a href="mailto:info@auratoolkit360.com">info@auratoolkit360.com</a></p>
                <p style="margin-bottom: 0.3rem;">📍 Location: Lahore, Pakistan</p>
                <p style="margin-bottom: 0;">🌐 Website: <a href="https://auratoolkit360.com/">https://auratoolkit360.com</a></p>
            </div>
        </div>
    </div>"""

disclaimer_path = os.path.join(base_dir, "disclaimer", "index.html")
if os.path.exists(disclaimer_path):
    with open(disclaimer_path, "r", encoding="utf-8") as f:
        d_content = f.read()
    d_content = re.sub(r'<div class="container">\s*<div class="card">.*?</div>\s*</div>', disclaimer_card_html, d_content, flags=re.DOTALL)
    with open(disclaimer_path, "w", encoding="utf-8") as f:
        f.write(d_content)
    print("Expanded disclaimer/index.html successfully.")


# ==========================================
# 3. EXPAND CONTACT US
# ==========================================
contact_card_html = """    <div class="container">
        <div class="card">
            <h1>Contact AuraToolkit360 Support</h1>
            <p class="subtitle">We value your questions, feedback, bug reports, and partnership inquiries.</p>

            <div class="contact-info" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem; margin-bottom: 1.5rem;">
                <div class="tool-block" style="margin: 0;">
                    <div style="font-size: 1.2rem; margin-bottom: 0.3rem;">📧 Email Inquiries</div>
                    <div style="color: #f8fafc; font-weight: 700;"><a href="mailto:info@auratoolkit360.com" style="color: #38bdf8; text-decoration: none;">info@auratoolkit360.com</a></div>
                    <div style="color: #94a3b8; font-size: 0.82rem; margin-top: 0.2rem;">Average response: 24–48 hours</div>
                </div>
                <div class="tool-block" style="margin: 0;">
                    <div style="font-size: 1.2rem; margin-bottom: 0.3rem;">📍 Headquarters</div>
                    <div style="color: #f8fafc; font-weight: 700;">Lahore, Pakistan</div>
                    <div style="color: #94a3b8; font-size: 0.82rem; margin-top: 0.2rem;">TeamHatch Engineering Hub</div>
                </div>
                <div class="tool-block" style="margin: 0;">
                    <div style="font-size: 1.2rem; margin-bottom: 0.3rem;">🕒 Support Hours</div>
                    <div style="color: #f8fafc; font-weight: 700;">Mon – Fri: 9am – 6pm PKT</div>
                    <div style="color: #94a3b8; font-size: 0.82rem; margin-top: 0.2rem;">Emergency server monitoring: 24/7</div>
                </div>
            </div>

            <hr class="separator">

            <h2>Send Us a Message</h2>
            <p style="color:#94a3b8; font-size:0.9rem; margin-bottom:1.5rem;">Have questions, bug reports, or feature suggestions? Fill out the form below. We typically respond within 24–48 business hours.</p>

            <form id="contactForm" onsubmit="handleContactSubmit(event)">
                <div class="form-group">
                    <label for="name">Full Name</label>
                    <input aria-label="name" type="text" id="name" name="name" placeholder="Your full name" required>
                </div>
                <div class="form-group">
                    <label for="email">Email Address</label>
                    <input aria-label="email" type="email" id="email" name="email" placeholder="name@example.com" required>
                </div>
                <div class="form-group">
                    <label for="subject">Subject</label>
                    <input aria-label="subject" type="text" id="subject" name="subject" placeholder="Inquiry topic or tool name" required>
                </div>
                <div class="form-group">
                    <label for="message">Message</label>
                    <textarea aria-label="message" id="message" name="message" rows="5" placeholder="How can our support team assist you?" required></textarea>
                </div>
                <button type="submit" class="btn" style="width:auto; padding:0.8rem 2rem;">⚡ Send Message</button>
            </form>

            <div id="contactFeedback" style="display:none; margin-top:1.5rem; background:rgba(16,185,129,0.12); border:1px solid rgba(16,185,129,0.3); border-radius:14px; padding:1.2rem; color:#34d399;">
                <h4 style="margin-bottom:0.4rem; color:#34d399;">Message Prepared Successfully!</h4>
                <p style="color:#cbd5e1; font-size:0.9rem; margin-bottom:0.4rem;">Your message has been formatted for <strong>info@auratoolkit360.com</strong>. Your email client will now open automatically.</p>
            </div>

            <hr class="separator" style="margin-top: 2rem;">

            <h2>Frequently Asked Questions</h2>
            <div style="display: grid; gap: 1rem; margin-top: 1rem;">
                <div class="tool-block" style="margin: 0;">
                    <strong style="color: #38bdf8; display: block; margin-bottom: 0.3rem;">❓ Are my files stored on your servers when using converter tools?</strong>
                    <span style="color: #cbd5e1; font-size: 0.88rem;">No. AuraToolkit360 is built with a strict zero-knowledge architecture. File conversions and text extraction happen 100% client-side in your browser memory. We never store, inspect, or log your files.</span>
                </div>
                <div class="tool-block" style="margin: 0;">
                    <strong style="color: #38bdf8; display: block; margin-bottom: 0.3rem;">❓ Is there any cost or subscription fee for using these tools?</strong>
                    <span style="color: #cbd5e1; font-size: 0.88rem;">All our consumer web tools (40+ file converters, ATS resume builder, cover letter maker, and resume score checker) are completely free with zero limits, watermarks, or sign-up requirements.</span>
                </div>
                <div class="tool-block" style="margin: 0;">
                    <strong style="color: #38bdf8; display: block; margin-bottom: 0.3rem;">❓ How do I report a bug or suggest a new tool?</strong>
                    <span style="color: #cbd5e1; font-size: 0.88rem;">Please submit your feedback using the contact form above with the subject "Bug Report" or "Feature Suggestion". Include your browser version and operating system for quick troubleshooting.</span>
                </div>
                <div class="tool-block" style="margin: 0;">
                    <strong style="color: #38bdf8; display: block; margin-bottom: 0.3rem;">❓ For advertising and partnership queries:</strong>
                    <span style="color: #cbd5e1; font-size: 0.88rem;">For business partnerships, sponsorship, or media inquiries, email directly to <a href="mailto:info@auratoolkit360.com" style="color: #38bdf8;">info@auratoolkit360.com</a> with subject "Partnership Inquiry".</span>
                </div>
            </div>
        </div>
    </div>"""

contact_path = os.path.join(base_dir, "contact", "index.html")
if os.path.exists(contact_path):
    with open(contact_path, "r", encoding="utf-8") as f:
        c_content = f.read()
    c_content = re.sub(r'<div class="container">\s*<div class="card">.*?</div>\s*</div>', contact_card_html, c_content, flags=re.DOTALL)
    with open(contact_path, "w", encoding="utf-8") as f:
        f.write(c_content)
    print("Expanded contact/index.html successfully.")
