# -*- coding: utf-8 -*-
"""
AuraToolkit360 - Enrich Remaining 7 Tools
Adds in-depth FAQ accordions and technical reference tables to:
emi-calculator, watermark-image, bmi-calculator, percentage-calculator,
merge-photo-signature, resize-image, zakat-calculator.
"""

import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
base_dir = r"c:\Users\Ali Raza Bhatti\Desktop\AuraToolKit 360\converter"

ENRICHMENT_7 = {
    "emi-calculator": {
        "table_title": "Loan Amortization & Repayment Comparison",
        "headers": ("Repayment Strategy", "Monthly Cash Flow", "Total Interest Paid Over Tenor"),
        "rows": [
            ("Standard Monthly EMI", "Fixed, predictable monthly payment", "Baseline standard interest according to schedule"),
            ("1 Extra EMI Paid Annually", "Modest 1-month extra payment per year", "Reduces overall loan tenure by up to 2–4 years"),
            ("5% Annual EMI Step-Up", "Increases in step with salary increments", "Saves up to 30%–45% of total cumulative interest"),
            ("Shorter Tenor (15 vs 30 yrs)", "Higher monthly installment", "Cuts total interest liability by more than half")
        ],
        "faqs": [
            ("How does reducing balance interest differ from a flat interest rate?", "In a reducing balance loan (standard for home and auto loans), interest is calculated only on the remaining outstanding principal each month. A flat interest rate charges interest on the original loan amount throughout the full tenure, making flat rates significantly more expensive in real annual percentage rate (APR) terms."),
            ("How can making extra prepayments reduce my loan tenure?", "Any extra lump-sum payment is deducted directly from your outstanding principal. Because subsequent monthly interest is computed on the reduced principal, more of your future EMI goes toward principal repayment, shortening the loan term."),
            ("Are processing fees, property taxes, or insurance included in this calculation?", "Our calculator isolates pure financial interest and principal amortization. Origination fees, property taxes, and loan insurance vary by lender and should be budgeted separately."),
            ("Does AuraToolkit360 log or store my personal financial data?", "The calculator runs in your browser and does not send calculation inputs to an AuraToolkit360 processing server. The page may load third-party resources that receive ordinary connection information; see the Privacy Policy.")
        ]
    },

    "watermark-image": {
        "table_title": "Image Watermarking Best Practices",
        "headers": ("Watermark Placement", "Visibility Level", "Recommended Use Case"),
        "rows": [
            ("Diagonal Center (45°)", "High (Semi-transparent 25% opacity)", "Proof albums, draft photography, copyright protection"),
            ("Bottom-Right Corner", "Subtle (Solid or 60% opacity)", "Branded social media content, website product catalogs"),
            ("Full Repeating Grid", "Maximum security", "Stock photography previews, confidential document proofs"),
            ("Subtle Border Logo", "Low interference", "Corporate press releases and portfolio exhibitions")
        ],
        "faqs": [
            ("What is the optimal opacity for watermarking photos?", "A 20% to 30% alpha opacity is widely recommended. It ensures the copyright stamp remains clearly visible against both light and dark backgrounds while allowing the viewer to inspect photo details underneath."),
            ("Does watermarking decrease the sharpness of my original image?", "No. The watermark is composited directly onto the image canvas using native browser 2D rendering, preserving original photo pixel sharpness and colors."),
            ("Can I watermark transparent PNG images or logos?", "Yes! You can watermark PNG, JPG, and WebP graphics, and export them with full visual fidelity."),
            ("Is my original photo safe?", "Your original image remains unchanged on your computer. A new watermarked copy is created and downloaded directly to your device.")
        ]
    },

    "bmi-calculator": {
        "table_title": "WHO International BMI Classifications",
        "headers": ("BMI Category", "BMI Range (kg/m²)", "Health Risk Classification"),
        "rows": [
            ("Underweight", "< 18.5", "Higher risk of nutritional deficiency and osteoporosis"),
            ("Normal Weight", "18.5 – 24.9", "Lowest statistical risk of cardiovascular diseases"),
            ("Overweight (Pre-obese)", "25.0 – 29.9", "Moderate risk; exercise and dietary adjustments advised"),
            ("Class I Obesity", "30.0 – 34.9", "Elevated risk of hypertension, type-2 diabetes, and stroke"),
            ("Class II / III Obesity", "35.0+", "High clinical risk; medical consultation strongly recommended")
        ],
        "faqs": [
            ("Why can BMI be inaccurate for athletes and muscular individuals?", "BMI calculates total body mass divided by height squared without distinguishing between muscle mass and adipose fat tissue. Muscular athletes often have high BMI scores despite low body fat percentages."),
            ("What is the exact mathematical formula for BMI?", "Metric formula: BMI = weight (kg) / [height (m)]². Imperial formula: BMI = [weight (lbs) / height (inches)²] × 703."),
            ("What is considered an ideal healthy weight range?", "For adults, a healthy weight corresponds to a BMI between 18.5 and 24.9. Our calculator automatically computes this exact target kilogram and pound range for your specific height."),
            ("Does BMI vary by age and biological gender?", "Standard adult BMI thresholds apply to both adult men and women aged 20 and older. However, body fat distribution differs naturally, so waist-to-hip ratio is often evaluated alongside BMI.")
        ]
    },

    "percentage-calculator": {
        "table_title": "Core Percentage Formulas & Practical Examples",
        "headers": ("Calculation Type", "Mathematical Formula", "Everyday Practical Example"),
        "rows": [
            ("Percentage of a Value", "Result = (P / 100) × Value", "Calculating a 15% discount on an $80 jacket ($12 off)"),
            ("Percentage Change (Increase/Decrease)", "% Change = [(New - Old) / Old] × 100", "Measuring a stock price rise from $50 to $65 (+30%)"),
            ("What % is X of Y?", "Percentage = (X / Y) × 100", "Scoring 45 marks out of a 50-mark exam (90%)"),
            ("Value Before % Increase", "Original = New / (1 + P / 100)", "Finding pre-tax price when total includes 10% sales tax")
        ],
        "faqs": [
            ("How do I calculate a retail discount and sales tax quickly?", "To calculate a 20% discount, multiply the original price by 0.20 to get savings, or multiply by 0.80 to get the discounted price. To add 8% sales tax, multiply the discounted price by 1.08."),
            ("How do I calculate percentage difference between two numbers?", "Subtract the original value from the new value, divide by the absolute value of the original, and multiply by 100. A positive result denotes percentage increase; negative denotes decrease."),
            ("What is the mental math trick for calculating percentages?", "Percentages are reversible: X% of Y is always equal to Y% of X. For example, 16% of 50 is tricky to compute mentally, but 50% of 16 is easily 8!"),
            ("Are my calculation inputs saved or sent over the internet?", "No. All mathematical operations execute instantly in your browser's local JavaScript runtime with zero external tracking.")
        ]
    },

    "merge-photo-signature": {
        "table_title": "Official Portal Photo & Signature Specifications",
        "headers": ("Application Portal Type", "Standard Dimensions", "Required File Size Limit"),
        "rows": [
            ("Civil Service & UPSC Portals", "3.5cm x 4.5cm photo with signature below", "Under 50 KB – 100 KB (JPEG)"),
            ("Staff Selection & SSC Exams", "Proportional photo above 1.5cm signature", "20 KB – 50 KB (JPEG/JPG)"),
            ("Banking & IBPS Recruitment", "Unified rectangular card canvas", "Under 100 KB total size"),
            ("University & College Admissions", "300 x 400 px combined layout", "Under 200 KB standard")
        ],
        "faqs": [
            ("What are the standard requirements for combined photo-signature uploads?", "Most government and exam portals require a single composite portrait file containing your passport photograph in the upper section and your handwritten scanned signature placed neatly underneath on a white background."),
            ("How can I keep the merged file under 50KB or 100KB?", "Our tool automatically scales the canvas to standard application proportions and applies optimized JPEG compression so you comfortably meet strict 50KB and 100KB portal limits."),
            ("Can I use a signature photographed with my smartphone?", "Yes! Sign clearly with a black or dark blue pen on clean unlined white paper, take a well-lit photo from directly above, and upload it to the tool."),
            ("Are my passport photograph and signature stored on your servers?", "The image tool processes files in your browser rather than through an AuraToolkit360 processing server. The page may load third-party resources that receive ordinary connection information; see the Privacy Policy.")
        ]
    },

    "resize-image": {
        "table_title": "Standard Image Dimension Guidelines",
        "headers": ("Platform / Use Case", "Standard Dimensions (Pixels)", "Optimal Format"),
        "rows": [
            ("Website Hero Banner", "1920 x 1080 px (16:9 widescreen)", "WebP or Compressed JPG"),
            ("LinkedIn Profile Avatar", "400 x 400 px (1:1 square)", "PNG or High-Quality JPG"),
            ("Standard Passport Photo (Print)", "600 x 600 px (2 x 2 inches at 300 DPI)", "Lossless PNG or JPEG"),
            ("Instagram Feed Post", "1080 x 1350 px (4:5 portrait)", "High-Fidelity JPG"),
            ("Email Newsletter Header", "600 x 300 px (2:1 banner)", "Compressed JPG / PNG")
        ],
        "faqs": [
            ("How do I resize an image without stretching or distorting it?", "Always keep the 'Lock Aspect Ratio' setting enabled. When you adjust the width, our calculator automatically scales the height proportionally so your subject never looks stretched or squished."),
            ("What is the difference between image resizing and image compression?", "Resizing alters the physical pixel dimensions (width and height) of the image. Compression reduces the file size (kilobytes/megabytes) by optimizing color data while keeping pixel dimensions unchanged."),
            ("Does enlarging a small photo improve its sharpness?", "No. Upscaling a low-resolution photo cannot invent lost details; it will interpolate existing pixels and may appear soft or blurry. For best results, resize downward from higher-resolution originals."),
            ("Can I resize images directly on mobile devices?", "Yes! AuraToolkit360 is fully responsive and runs high-speed canvas resizing smoothly on Android, iPhone, iPad, and desktop computers.")
        ]
    },

    "zakat-calculator": {
        "table_title": "Zakat Qualifying vs Exempt Assets Guide",
        "headers": ("Asset Category", "Zakat Eligibility (2.5% Rate)", "Classification Criteria"),
        "rows": [
            ("Cash, Bank Savings & Deposits", "Fully Zakat-eligible", "All liquid funds held across accounts for one lunar year (Hawl)"),
            ("Gold & Silver Bullion / Jewelry", "Fully Zakat-eligible", "Calculated by weight if total surpasses the Nisab threshold"),
            ("Stocks, Mutual Funds & Crypto", "Eligible on trading/dividend value", "Liquid market value for traders; net asset value for long-term investors"),
            ("Business Trade Merchandise", "Eligible at wholesale market value", "Finished goods and inventory intended for commercial resale"),
            ("Personal Home & Daily Car", "100% Exempt (Zero Zakat)", "Primary residence and personal vehicles are exempt from Zakat"),
            ("Deductible Immediate Debts", "Deductible from total wealth", "Short-term debts and monthly bills due immediately are deducted")
        ],
        "faqs": [
            ("Which Nisab threshold should I use—Gold or Silver?", "The Gold Nisab is 87.48 grams (approx. 7.5 tolas / 2.81 troy oz), while the Silver Nisab is 612.36 grams (approx. 52.5 tolas / 19.68 troy oz). Most scholars recommend using the Silver Nisab because its lower monetary value benefits more deserving charity recipients."),
            ("When does Zakat become due?", "Zakat is due once your net qualifying wealth equals or exceeds the Nisab threshold and has been maintained for one complete lunar year (Hawl, approx. 354 days)."),
            ("Can short-term debts and bills be deducted?", "Yes. You can deduct immediate short-term liabilities (such as this month's rent, utility bills, or credit card bills due immediately) from your gross qualifying wealth before applying the 2.5% rate."),
            ("How is Zakat calculated on rental property and real estate?", "The physical market value of a rental property is exempt from Zakat. However, net accumulated rental income saved and held for one lunar year is subject to the standard 2.5% rate.")
        ]
    }
}

updated_7 = 0
for slug, data in ENRICHMENT_7.items():
    file_path = os.path.join(base_dir, slug, "index.html")
    if not os.path.exists(file_path):
        print(f"Skipping {slug}: not found")
        continue

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Build the table and FAQ cards
    headers = data["headers"]
    table_rows = ""
    for r in data["rows"]:
        table_rows += f"""                        <tr>
                            <td style="padding:0.75rem 1rem; border-bottom:1px solid rgba(255,255,255,0.06); font-weight:600; color:#cbd5e1;">{r[0]}</td>
                            <td style="padding:0.75rem 1rem; border-bottom:1px solid rgba(255,255,255,0.06); color:#38bdf8;">{r[1]}</td>
                            <td style="padding:0.75rem 1rem; border-bottom:1px solid rgba(255,255,255,0.06); color:#94a3b8;">{r[2]}</td>
                        </tr>\n"""

    faqs_html = ""
    for q, a in data["faqs"]:
        faqs_html += f"""            <div class="faq-item" style="background:rgba(15,23,42,0.5); border:1px solid rgba(255,255,255,0.08); border-radius:12px; padding:1.2rem; margin-bottom:0.8rem;">
                <div style="color:#38bdf8; font-weight:700; margin-bottom:0.4rem; font-size:0.95rem;">❓ {q}</div>
                <div style="color:#cbd5e1; font-size:0.88rem; line-height:1.6;">{a}</div>
            </div>\n"""

    new_cards_html = f"""
        <!-- Technical Reference Table -->
        <div class="info-card" style="margin-top: 1.5rem;">
            <h2>{data['table_title']}</h2>
            <div style="overflow-x:auto; margin-top:1rem;">
                <table style="width:100%; border-collapse:collapse; font-size:0.88rem; text-align:left;">
                    <thead>
                        <tr style="background:rgba(15,23,42,0.6); border-bottom:1px solid rgba(255,255,255,0.12);">
                            <th style="padding:0.8rem 1rem; color:#f8fafc; font-weight:700;">{headers[0]}</th>
                            <th style="padding:0.8rem 1rem; color:#38bdf8; font-weight:700;">{headers[1]}</th>
                            <th style="padding:0.8rem 1rem; color:#94a3b8; font-weight:700;">{headers[2]}</th>
                        </tr>
                    </thead>
                    <tbody>
{table_rows}                    </tbody>
                </table>
            </div>
        </div>

        <!-- In-Depth Frequently Asked Questions -->
        <div class="info-card" style="margin-top: 1.5rem;">
            <h2>Frequently Asked Questions (FAQ)</h2>
            <div style="margin-top: 1rem;">
{faqs_html}            </div>
        </div>
"""

    # Insert right before the Related Tools Section
    target_pattern = r'(<!--\s*Related Tools Section\s*-->|<div class="info-card"\s*style="margin-top:\s*2rem;)'
    match = re.search(target_pattern, content)
    if match:
        new_content = content[:match.start()] + new_cards_html + "\n        " + content[match.start():]
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        updated_7 += 1
        print(f"[OK] Enriched {slug}")
    else:
        print(f"[WARN] Could not find target pattern in {slug}")

print(f"\nDone! Enriched {updated_7} additional tools.")
