"""
Generate the 6-page PDF Report (Assignment_1_Report.pdf) using ReportLab.
Covers Tasks 1-6, all 5 Management Questions, embedded high-res visuals,
data-cleaning log, narrative insights, limitations, and recommendations.
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch, cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY


NAVY = colors.HexColor("#1E3A8A")
BLUE = colors.HexColor("#2563EB")
TEAL = colors.HexColor("#0D9488")
SLATE = colors.HexColor("#475569")
DARK = colors.HexColor("#0F172A")
LIGHT_BG = colors.HexColor("#F1F5F9")
BORDER = colors.HexColor("#CBD5E1")


def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(SLATE)
    canvas.drawString(1.6 * cm, 1.1 * cm, "BITS Pilani Digital | Data Visualization and Storytelling | Assignment 1")
    canvas.drawRightString(A4[0] - 1.6 * cm, 1.1 * cm, f"Page {doc.page}")
    canvas.restoreState()


def styled_table(data, col_widths, header_bg=NAVY):
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 8.2),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 7.8),
        ("TEXTCOLOR", (0, 1), (-1, -1), DARK),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT_BG]),
        ("GRID", (0, 0), (-1, -1), 0.4, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


def main():
    doc = SimpleDocTemplate(
        "Assignment_1_Report.pdf",
        pagesize=A4,
        leftMargin=1.5 * cm,
        rightMargin=1.5 * cm,
        topMargin=1.4 * cm,
        bottomMargin=1.6 * cm,
    )

    styles = getSampleStyleSheet()
    s_title = ParagraphStyle("TitleCustom", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=18, textColor=NAVY, spaceAfter=4, alignment=TA_LEFT)
    s_sub = ParagraphStyle("SubCustom", parent=styles["Normal"], fontName="Helvetica", fontSize=9.5, textColor=SLATE, spaceAfter=10)
    s_h1 = ParagraphStyle("H1Custom", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=12.5, textColor=NAVY, spaceBefore=8, spaceAfter=4)
    s_h2 = ParagraphStyle("H2Custom", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=10.5, textColor=BLUE, spaceBefore=6, spaceAfter=3)
    s_body = ParagraphStyle("BodyCustom", parent=styles["Normal"], fontName="Helvetica", fontSize=9.0, leading=12.5, textColor=DARK, spaceAfter=5, alignment=TA_JUSTIFY)
    s_bullet = ParagraphStyle("BulletCustom", parent=s_body, leftIndent=12, bulletIndent=4, spaceAfter=3)
    s_caption = ParagraphStyle("CapCustom", parent=styles["Normal"], fontName="Helvetica-Oblique", fontSize=8.0, textColor=SLATE, alignment=TA_CENTER, spaceAfter=6)
    s_tbl_cell = ParagraphStyle("TblCell", parent=styles["Normal"], fontName="Helvetica", fontSize=7.6, leading=9.8, textColor=DARK)
    s_tbl_hdr = ParagraphStyle("TblHdr", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=7.8, leading=10, textColor=colors.white)

    story = []

    # ==================================================================
    # PAGE 1: Title, Task 1 (Business Questions) & Executive Dashboard
    # ==================================================================
    story.append(Paragraph("Assignment 1: From Raw Data to Business Decisions", s_title))
    story.append(Paragraph("BITS Pilani Digital | Course: Data Visualization and Storytelling | Individual Graded Assignment | Currency: INR", s_sub))

    story.append(Paragraph("1. Understanding the Business Questions (Task 1)", s_h1))
    story.append(Paragraph(
        "Management seeks an evidence-based assessment of retail performance across Technology, Furniture, and Office Supplies from 2024 to 2026. "
        "Because the raw order files contain no precomputed revenue or profit fields, all five management questions are addressed by deriving "
        "<b>Net Sales</b>, <b>COGS</b>, <b>Net Profit</b>, and <b>Net Profit Margin (%)</b> from raw transaction quantities, unit prices, discounts, unit costs, and shipping expenses:",
        s_body
    ))

    q_map = [
        [Paragraph("<b>Management Question</b>", s_tbl_hdr), Paragraph("<b>Primary Business Measures &amp; Comparisons</b>", s_tbl_hdr)],
        [Paragraph("Q1. Sales change (2024–2026) &amp; seasonality", s_tbl_cell), Paragraph("Annual &amp; YoY Net Sales growth (%), Quarterly/Monthly Net Sales &amp; Margin trends.", s_tbl_cell)],
        [Paragraph("Q2. Regional sales/profit &amp; profitability", s_tbl_cell), Paragraph("Regional Net Sales, Net Profit, Net Margin (%), Avg Discount (%), and Loss-Order count.", s_tbl_cell)],
        [Paragraph("Q3. Category &amp; subcategory contribution", s_tbl_cell), Paragraph("Category/Subcategory share of Net Sales &amp; Net Profit (%), Margin (%), and Segment mix.", s_tbl_cell)],
        [Paragraph("Q4. Discount, sales &amp; profit relationship", s_tbl_cell), Paragraph("Discount Tier Margin (%), Loss Rate (%), and Pearson correlations (Discount vs. Sales/Profit/Margin).", s_tbl_cell)],
        [Paragraph("Q5. Two prioritized management actions", s_tbl_cell), Paragraph("Quantified profit-recovery opportunities, expected INR benefit, and pre-action checks.", s_tbl_cell)],
    ]
    story.append(styled_table(q_map, [6.5 * cm, 11.5 * cm]))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Executive Dashboard Overview (Interactive HTML Dashboard Also Provided)", s_h2))
    story.append(Image("charts/dashboard_overview.png", width=17.8 * cm, height=10.9 * cm))
    story.append(Paragraph("Figure 1: Executive Dashboard summarizing 2024–2026 KPIs (INR 35.22M Net Sales, INR 5.80M Net Profit, 16.48% Margin), regional, category, and discount performance.", s_caption))

    story.append(PageBreak())

    # ==================================================================
    # PAGE 2: Task 2 — Data Preparation, Integration & Cleaning Log
    # ==================================================================
    story.append(Paragraph("2. Data Preparation, Integration &amp; Validation (Task 2)", s_h1))
    story.append(Paragraph(
        "All data preparation was executed reproducibly in Python (<i>prepare_data.py</i>). Three annual transaction files—2024 (362 rows), "
        "2025 (442 rows), and 2026 (512 rows)—were appended into a 1,316-row raw table. After removing 6 exact duplicate records, the 1,310 unique "
        "orders were enriched via many-to-one left joins with <i>Product_Master</i> (15 products on <i>Product_ID</i>) and <i>Customer_Master</i> "
        "(220 customers on <i>Customer_ID</i>). Join verification confirmed 100% key match (0 unmatched keys, 0 nulls, 1,310 rows preserved).",
        s_body
    ))

    story.append(Paragraph("Derived Business Measures &amp; Calculation Assumptions", s_h2))
    story.append(Paragraph("• <b>Gross Sales</b> = Quantity × Unit_Price &nbsp;|&nbsp; <b>Discount Amount</b> = Gross Sales × Discount_Pct", s_bullet))
    story.append(Paragraph("• <b>Net Sales</b> = Gross Sales − Discount Amount (reflects realized top-line revenue after promotional discounts).", s_bullet))
    story.append(Paragraph("• <b>COGS</b> = Quantity × Unit_Cost (sourced from Product_Master) &nbsp;|&nbsp; <b>Net Profit</b> = Net Sales − COGS − Shipping_Cost.", s_bullet))
    story.append(Paragraph("• <b>Net Profit Margin (%)</b> = (Net Profit / Net Sales) × 100. <i>Assumption:</i> Shipping_Cost is a transaction-level fulfillment expense borne by the retailer.", s_bullet))

    story.append(Paragraph("Data-Cleaning Log &amp; Validation Outcomes", s_h2))
    log_data = [
        [Paragraph("<b>ID</b>", s_tbl_hdr), Paragraph("<b>Issue Identified</b>", s_tbl_hdr), Paragraph("<b>Action Taken</b>", s_tbl_hdr), Paragraph("<b>Justification &amp; Validation Outcome</b>", s_tbl_hdr)],
        [Paragraph("DQ-01", s_tbl_cell), Paragraph("6 exact duplicate rows (2 per year: ORD-2024/25/26-0036 &amp; -0171).", s_tbl_cell), Paragraph("Removed duplicates keeping first occurrence.", s_tbl_cell), Paragraph("Order_ID is the unique transaction key. Validated: 1,316 → 1,310 unique Order_IDs.", s_tbl_cell)],
        [Paragraph("DQ-02", s_tbl_cell), Paragraph("3 misspelled Category labels in Product_Master ('Tech', 'Office Suply', 'Office Suppllies').", s_tbl_cell), Paragraph("Standardized to 'Technology' and 'Office Supplies'.", s_tbl_cell), Paragraph("Prevents category fragmentation. Validated: 15 products map cleanly to 3 categories.", s_tbl_cell)],
        [Paragraph("DQ-03", s_tbl_cell), Paragraph("Float precision artifacts in Discount_Pct (e.g., 0.16999999999999998); string Order_Date.", s_tbl_cell), Paragraph("Rounded Discount_Pct to 2 decimals; parsed Order_Date.", s_tbl_cell), Paragraph("Enables exact tier grouping &amp; time-series sorting. Validated: 0 unparseable dates.", s_tbl_cell)],
        [Paragraph("DQ-04", s_tbl_cell), Paragraph("1 extreme Unit_Price outlier: ORD-2026-0225 (P004 Monitor at INR 55,564.33 vs INR 12,285 median).", s_tbl_cell), Paragraph("Retained &amp; flagged (Price_Outlier_Flag).", s_tbl_cell), Paragraph("Unusual values not assumed errors without source audit. Flagged for sensitivity check.", s_tbl_cell)],
        [Paragraph("DQ-05", s_tbl_cell), Paragraph("108 negative-profit orders &amp; Shipping_Cost up to INR 989.40 (10-unit laptop order).", s_tbl_cell), Paragraph("Retained all records.", s_tbl_cell), Paragraph("Valid operational losses from high discounts/shipping. Arithmetic consistency verified.", s_tbl_cell)],
    ]
    story.append(styled_table(log_data, [1.2 * cm, 5.2 * cm, 4.2 * cm, 7.4 * cm]))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Validation Summary", s_h2))
    val_data = [
        [Paragraph("<b>Validation Check</b>", s_tbl_hdr), Paragraph("<b>Result</b>", s_tbl_hdr), Paragraph("<b>Validation Check</b>", s_tbl_hdr), Paragraph("<b>Result</b>", s_tbl_hdr)],
        [Paragraph("Final Clean Row Count", s_tbl_cell), Paragraph("1,310 (360 / 440 / 510)", s_tbl_cell), Paragraph("Total Net Sales (2024–2026)", s_tbl_cell), Paragraph("INR 35,215,016.75", s_tbl_cell)],
        [Paragraph("Unmatched Master Keys / Nulls", s_tbl_cell), Paragraph("0 unmatched / 0 nulls", s_tbl_cell), Paragraph("Total Net Profit (2024–2026)", s_tbl_cell), Paragraph("INR 5,802,471.05 (16.48%)", s_tbl_cell)],
    ]
    story.append(styled_table(val_data, [4.8 * cm, 4.2 * cm, 4.8 * cm, 4.2 * cm], header_bg=TEAL))

    story.append(PageBreak())

    # ==================================================================
    # PAGE 3: Management Questions 1 & 2
    # ==================================================================
    story.append(Paragraph("3. Answers to Management Questions (Tasks 3 &amp; 4)", s_h1))

    story.append(Paragraph("Q1. How have sales changed from 2024 to 2026? Are there notable trends or seasonal patterns?", s_h2))
    story.append(Paragraph(
        "Net Sales more than doubled (+102.9%) over the three-year period, rising from <b>INR 7.79M</b> (360 orders) in 2024 to <b>INR 11.61M</b> "
        "(+49.0% YoY, 440 orders) in 2025, and reaching <b>INR 15.81M</b> (+36.1% YoY, 510 orders) in 2026. Net Profit grew even faster (+219.0% "
        "overall), expanding from <b>INR 0.95M</b> (12.14% margin) to <b>INR 1.84M</b> (15.83%) and <b>INR 3.02M</b> (19.09%), demonstrating strong operating leverage.",
        s_body
    ))
    story.append(Paragraph(
        "<b>Seasonality:</b> Demand is heavily back-loaded into Q4, which generates <b>33.1%</b> (INR 11.65M) of total sales compared to Q1's <b>15.1%</b> "
        "(INR 5.30M). Across all three years, sales surge in <b>September (INR 4.07M)</b> and peak in <b>October (INR 4.84M)</b>. However, aggressive holiday "
        "discounting in November (12.47% avg discount) and December (13.56% avg discount) compresses December's net margin to <b>12.14%</b>—the lowest of any month.",
        s_body
    ))
    story.append(Image("charts/q1_sales_trends_seasonality.png", width=17.8 * cm, height=6.6 * cm))
    story.append(Paragraph("Figure 2: Annual Net Sales & Profit growth (left) and monthly seasonal trajectory highlighting the Q4 peak (right).", s_caption))

    story.append(Paragraph("Q2. Which regions generate the highest and lowest sales and profit? Does higher sales always mean higher profitability?", s_h2))
    story.append(Paragraph(
        "<b>West</b> leads both Net Sales (<b>INR 10.56M</b>, 30.0% share) and Net Profit (<b>INR 1.77M</b>, 30.5% share), followed by <b>North</b> "
        "(INR 9.54M sales, INR 1.65M profit). <b>Central</b> ranks lowest in both Net Sales (<b>INR 3.88M</b>, 11.0% share) and Net Profit (<b>INR 0.52M</b>, 8.9% share). "
        "<b>No—higher sales does not guarantee higher profitability:</b> North achieves the highest profit margin (<b>17.33%</b>), outperforming West "
        "(16.76%) despite INR 1.02M lower sales, because North maintains the lowest average discount (8.71%). Conversely, Central's margin drops to "
        "<b>13.28%</b> (3.25 pp below South's 16.53% on similar sales volume) due to Central's elevated <b>11.90%</b> average discount.",
        s_body
    ))
    story.append(Image("charts/q2_regional_performance.png", width=17.8 * cm, height=6.4 * cm))
    story.append(Paragraph("Figure 3: Regional Net Sales vs. Net Profit (left) and Net Profit Margin % relative to the 16.48% company average (right).", s_caption))

    story.append(PageBreak())

    # ==================================================================
    # PAGE 4: Management Questions 3 & 4
    # ==================================================================
    story.append(Paragraph("Q3. Which product categories and subcategories contribute most and least to sales and profit?", s_h2))
    story.append(Paragraph(
        "<b>Technology</b> is the primary revenue and profit engine, contributing <b>78.3%</b> of Net Sales (INR 27.57M) and <b>74.8%</b> of Net Profit "
        "(INR 4.34M; 15.75% margin). <b>Furniture</b> contributes <b>19.8%</b> of sales (INR 6.96M) and <b>22.5%</b> of profit (INR 1.31M; 18.79% margin). "
        "<b>Office Supplies</b> contributes just <b>2.0%</b> of sales (INR 0.69M) and <b>2.6%</b> of profit (INR 0.15M), yet accounts for <b>82 of the 108 "
        "loss-making orders</b> (75.9% of all losses) because fixed shipping fees (INR 73.5K total) erode small-ticket margins. By customer segment, "
        "<b>Consumer</b> leads (51.0% sales, 16.91% margin), followed by <b>Corporate</b> (30.4%, 16.56%) and <b>Small Business</b> (18.6%, 15.16%).",
        s_body
    ))
    story.append(Paragraph(
        "At the subcategory level, <b>Computers</b> (Laptop 14-inch) contributes the most (<b>39.7%</b> of sales = INR 13.99M; <b>33.1%</b> of profit = INR 1.92M), "
        "followed by <b>Phones</b> (25.3% sales, 21.6% profit). <b>Writing</b> contributes the least (<b>0.17%</b> of sales = INR 60.8K; <b>0.18%</b> of profit = INR 10.4K), "
        "while <b>Paper</b> has the lowest margin (<b>11.84%</b>) with 71 loss-making orders out of 175.",
        s_body
    ))
    story.append(Image("charts/q3_category_subcategory.png", width=17.8 * cm, height=7.0 * cm))
    story.append(Paragraph("Figure 4: Category and Subcategory contribution to Net Sales (left) and Net Profit with Margin % (right).", s_caption))

    story.append(Paragraph("Q4. What relationship, if any, is visible between discounts, sales and profitability?", s_h2))
    story.append(Paragraph(
        "There is a <b>clear negative relationship between discounts and profitability</b> (Pearson <i>r</i> = −0.494 between Discount % and Profit Margin %; "
        "<i>r</i> = −0.229 with Net Profit), while discounts show <b>virtually no positive lift on order-level Net Sales</b> (<i>r</i> = −0.061). "
        "As shown in Figure 5, Net Margin declines monotonically from <b>23.80%</b> at 0% discount (INR 1.67M profit) to <b>13.84%</b> at 11–15% discount, "
        "collapses to <b>4.27%</b> at 16–20% discount, and turns negative (<b>−0.71%</b>, −INR 7,422 net loss, 34.4% loss rate) above 20% discount.",
        s_body
    ))
    story.append(Image("charts/q4_discount_profitability.png", width=17.8 * cm, height=6.4 * cm))
    story.append(Paragraph("Figure 5: Net Profit Margin % across discount tiers (left) and order-level Discount % vs. Profit Margin % scatter (right).", s_caption))

    story.append(PageBreak())

    # ==================================================================
    # PAGE 5: Task 5 — Data-Driven Story (Insights & Limitations)
    # ==================================================================
    story.append(Paragraph("4. Data-Driven Story: Key Insights &amp; Limitations (Task 5)", s_h1))
    story.append(Paragraph(
        "The following three evidence-based insights connect business context, observed data, and strategic implications—explicitly separating "
        "<b>observations</b> (what the data shows) from <b>interpretations</b> (what it means for the business):",
        s_body
    ))

    story.append(Paragraph("Insight 1: Over-Discounting Destroys Margin Without Driving Order Volume", s_h2))
    story.append(Paragraph(
        "• <b>Business Context:</b> Discounts are widely used across regions and Q4 campaigns to stimulate demand (9.36% overall average discount).<br/>"
        "• <b>Key Findings (Observation):</b> Orders with &gt;15% discount (188 orders, 14.4% of volume) generate only INR 133K in Net Profit (2.3% of total profit), "
        "and orders &gt;20% (64 orders) lose −INR 7,422 overall. Correlation between Discount % and order Net Sales is near zero (<i>r</i> = −0.061).<br/>"
        "• <b>Implications (Interpretation):</b> Heavy discounting (&gt;15%) is subsidizing purchases that would likely occur at lower discount tiers, "
        "explaining why Central (11.90% avg discount) lags North (8.71% avg discount) by 4.05 percentage points in margin.",
        s_body
    ))

    story.append(Paragraph("Insight 2: Fixed Shipping Overhead Turns Low-Ticket Office Supplies into a Profit Drain", s_h2))
    story.append(Paragraph(
        "• <b>Business Context:</b> Office Supplies accounts for 30.9% of order count (405 orders) despite representing only 2.0% of revenue.<br/>"
        "• <b>Key Findings (Observation):</b> 82 of the company's 108 loss-making orders occur in Office Supplies—71 in Paper alone (40.6% loss rate). "
        "Shipping costs average INR 181/order in Office Supplies, frequently exceeding the INR 100–INR 150 gross margin on 1–3 unit Paper/Writing orders.<br/>"
        "• <b>Implications (Interpretation):</b> Unconstrained single-item fulfillment on low-ASP products creates structural per-order losses. "
        "Unless these orders serve as loss-leader hooks for Technology/Furniture buyers, minimum order thresholds are urgently needed.",
        s_body
    ))

    story.append(Paragraph("Insight 3: Q4 Volume Surge Masks a December Margin Hangover", s_h2))
    story.append(Paragraph(
        "• <b>Business Context:</b> Retail demand peaks strongly in Q4 (33.1% of annual sales), led by September–October.<br/>"
        "• <b>Key Findings (Observation):</b> While October delivers peak sales (INR 4.84M) at a healthy 16.46% margin (8.09% avg discount), "
        "November and December see average discounts jump to 12.47% and 13.56%, pulling December's margin down to 12.14% (4.34 pp below average).<br/>"
        "• <b>Implications (Interpretation):</b> Late-Q4 promotional campaigns appear reactive rather than value-accretive, training customers to wait "
        "for steep year-end markdowns on high-demand Technology items.",
        s_body
    ))

    story.append(Paragraph("Limitations &amp; Sensitivity Analysis", s_h2))
    story.append(Paragraph(
        "1. <b>Price Outlier Sensitivity (ORD-2026-0225):</b> A single retained West/Technology/Monitors order is priced at INR 55,564.33 (4.5× the P004 median), "
        "representing <b>0.27%</b> of total Net Sales (INR 94.5K) and <b>1.32%</b> of Net Profit (INR 76.8K). Excluding it would not alter any regional or category rankings.<br/>"
        "2. <b>Missing Cost &amp; Return Dimensions:</b> The dataset excludes product returns, customer acquisition costs (CAC), and warehouse overhead; "
        "actual net profitability may be lower if high-discount or Technology orders experience higher return rates.<br/>"
        "3. <b>Shipping Cost Structure:</b> Shipping_Cost is reported at the transaction level without weight or distance metadata, limiting granular logistics optimization.",
        s_body
    ))

    story.append(PageBreak())

    # ==================================================================
    # PAGE 6: Task 6 — Recommendations & Conclusion
    # ==================================================================
    story.append(Paragraph("5. Prioritized Recommendations (Task 6 / Management Question 5)", s_h1))
    story.append(Paragraph(
        "Based on the analysis, management should prioritize the following two specific, feasible actions:",
        s_body
    ))

    rec_data = [
        [Paragraph("<b>Dimension</b>", s_tbl_hdr), Paragraph("<b>Recommendation 1: Cap Discounts at 15% (Approval Gate Above 15%)</b>", s_tbl_hdr), Paragraph("<b>Recommendation 2: Minimum Order / Bundled Shipping for Office Supplies</b>", s_tbl_hdr)],
        [Paragraph("<b>Supporting Finding</b>", s_tbl_cell), Paragraph("Orders &gt;15% discount (188 orders) yield just 2.3% of total profit; &gt;20% discount loses −INR 7,422 (34.4% loss rate). Central's 11.90% avg discount drags its margin to 13.28%, and Dec discounting (13.56%) drops margin to 12.14%.", s_tbl_cell), Paragraph("82 of 108 loss-making orders occur in Office Supplies (71 in Paper, 40.6% loss rate), where ~INR 181/order shipping exceeds gross margin on small-ticket Paper and Writing purchases.", s_tbl_cell)],
        [Paragraph("<b>Proposed Action</b>", s_tbl_cell), Paragraph("Implement a 15% standard discount ceiling across all regions and Q4 campaigns; require regional manager sign-off for any exception above 15%.", s_tbl_cell), Paragraph("Introduce a INR 1,500 minimum order threshold for free shipping (or bundle Paper/Writing into 5-unit multipacks) on Office Supplies.", s_tbl_cell)],
        [Paragraph("<b>Expected Business Benefit</b>", s_tbl_cell), Paragraph("Re-pricing &gt;15% discounted orders to the 11–15% tier (13.84% margin) is projected to recover <b>~INR 460K+ in Net Profit</b> over a 3-year cycle without sacrificing top-line demand (<i>r</i> = −0.061).", s_tbl_cell), Paragraph("Eliminating sub-INR 1,000 standalone Paper/Writing fulfillment losses converts ~70–82 loss orders into break-even or ~20% margin transactions, saving <b>~INR 15K–INR 25K</b> in direct losses and improving fulfillment efficiency.", s_tbl_cell)],
        [Paragraph("<b>Pre-Action Investigation</b>", s_tbl_cell), Paragraph("Audit whether &gt;15% discounts are tied to contracted Corporate/Small Business bulk agreements or slow-moving Furniture clearance before enforcing a hard cap.", s_tbl_cell), Paragraph("Run a Customer_ID cross-sell analysis to verify whether low-ticket Office Supplies buyers also purchase high-margin Technology/Furniture (loss-leader effect).", s_tbl_cell)],
    ]
    story.append(styled_table(rec_data, [3.2 * cm, 7.4 * cm, 7.4 * cm]))
    story.append(Spacer(1, 14))

    story.append(Paragraph("6. Conclusion &amp; Submission Deliverables", s_h1))
    story.append(Paragraph(
        "BITS Retail has achieved strong top-line momentum (+102.9% Net Sales growth from 2024 to 2026) and expanding overall profitability (12.14% to 19.09%). "
        "By tightening discount governance above 15%—especially in the Central region and late Q4—and restructuring fulfillment economics for low-ticket "
        "Office Supplies, management can protect margins while sustaining growth.",
        s_body
    ))

    deliv_data = [
        [Paragraph("<b>Deliverable</b>", s_tbl_hdr), Paragraph("<b>File Name</b>", s_tbl_hdr), Paragraph("<b>Description</b>", s_tbl_hdr)],
        [Paragraph("PDF Report (this document)", s_tbl_cell), Paragraph("Assignment_1_Report.pdf", s_tbl_cell), Paragraph("6-page report covering Tasks 1–6, Q1–Q5, visuals, insights &amp; recommendations.", s_tbl_cell)],
        [Paragraph("Interactive Dashboard", s_tbl_cell), Paragraph("BITS_Retail_Dashboard.html &amp; build_dashboard.py", s_tbl_cell), Paragraph("Interactive HTML dashboard with Year, Region, Category &amp; Segment slicers.", s_tbl_cell)],
        [Paragraph("Reproducible Prep &amp; Visuals", s_tbl_cell), Paragraph("prepare_data.py &amp; build_visuals.py", s_tbl_cell), Paragraph("End-to-end Python scripts for cleaning, integration, measures &amp; charts.", s_tbl_cell)],
        [Paragraph("Cleaned Dataset", s_tbl_cell), Paragraph("BITS_Retail_Cleaned.xlsx", s_tbl_cell), Paragraph("1,310-row cleaned &amp; integrated dataset with Cleaning Log &amp; Validation tabs.", s_tbl_cell)],
        [Paragraph("Data-Cleaning Log", s_tbl_cell), Paragraph("Data_Cleaning_Log.csv", s_tbl_cell), Paragraph("Standalone log of issues, actions, justifications &amp; validation outcomes.", s_tbl_cell)],
    ]
    story.append(styled_table(deliv_data, [4.5 * cm, 5.5 * cm, 8.0 * cm], header_bg=TEAL))

    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
    print("PDF report generated: Assignment_1_Report.pdf")


if __name__ == "__main__":
    main()
