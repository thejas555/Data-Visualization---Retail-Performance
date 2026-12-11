"""
Generate an editable Word document (2026EM1100153_DVS_Report.docx)
with a dedicated front title page and all sections, tables, and charts
from Assignment 1: From Raw Data to Business Decisions.
"""

import docx
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn


NAVY = RGBColor(0x1E, 0x3A, 0x8A)
BLUE = RGBColor(0x25, 0x63, 0xEB)
TEAL = RGBColor(0x0D, 0x94, 0x88)
DARK = RGBColor(0x0F, 0x17, 0x2A)
SLATE = RGBColor(0x47, 0x55, 0x69)


def set_cell_bg(cell, hex_color):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=80, bottom=80, left=110, right=110):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_styled_table(doc, headers, rows, col_widths_in, header_hex="1E3A8A"):
    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"

    # Header
    for j, h_text in enumerate(headers):
        cell = table.rows[0].cells[j]
        cell.width = Inches(col_widths_in[j])
        set_cell_bg(cell, header_hex)
        set_cell_margins(cell)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(h_text)
        run.bold = True
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # Body
    for i, row_data in enumerate(rows):
        bg = "F1F5F9" if i % 2 == 1 else "FFFFFF"
        for j, val in enumerate(row_data):
            cell = table.rows[i + 1].cells[j]
            cell.width = Inches(col_widths_in[j])
            set_cell_bg(cell, bg)
            set_cell_margins(cell)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            run = p.add_run(val)
            run.font.size = Pt(8.5)
            run.font.color.rgb = DARK

    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return table


def add_h1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(14)
    run.font.color.rgb = NAVY
    return p


def add_h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(11)
    run.font.color.rgb = BLUE
    return p


def add_body(doc, text, bold_prefix=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.size = Pt(10)
        r_pre.font.color.rgb = DARK
    run = p.add_run(text)
    run.font.size = Pt(10)
    run.font.color.rgb = DARK
    return p


def add_bullet(doc, bold_prefix, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.size = Pt(9.5)
        r_pre.font.color.rgb = DARK
    run = p.add_run(text)
    run.font.size = Pt(9.5)
    run.font.color.rgb = DARK
    return p


def add_figure(doc, img_path, caption, width_in=6.7):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.add_run().add_picture(img_path, width=Inches(width_in))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(8)
    r = p_cap.add_run(caption)
    r.italic = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = SLATE


def main():
    doc = docx.Document()

    # Page margins
    for section in doc.sections:
        section.top_margin = Cm(1.8)
        section.bottom_margin = Cm(1.8)
        section.left_margin = Cm(1.8)
        section.right_margin = Cm(1.8)

        # Header & Footer (suppressed on title page)
        section.different_first_page_header_footer = True
        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fr = fp.add_run("BITS Pilani Digital | Data Visualization and Storytelling | 2026EM1100153")
        fr.font.size = Pt(8.5)
        fr.font.color.rgb = SLATE

    # Default font
    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Calibri"
    normal_style.font.size = Pt(10)

    # ==================================================================
    # FRONT TITLE PAGE
    # ==================================================================
    for _ in range(3):
        doc.add_paragraph()

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_inst = p_inst.add_run("BITS PILANI DIGITAL")
    r_inst.bold = True
    r_inst.font.size = Pt(14)
    r_inst.font.color.rgb = TEAL

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(16)
    p_title.paragraph_format.space_after = Pt(8)
    r_title = p_title.add_run("Data Visualization and Storytelling Assignment - Report")
    r_title.bold = True
    r_title.font.size = Pt(24)
    r_title.font.color.rgb = NAVY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(28)
    r_sub = p_sub.add_run("Assignment 1: From Raw Data to Business Decisions")
    r_sub.font.size = Pt(14)
    r_sub.font.color.rgb = BLUE

    # Student details table
    add_styled_table(
        doc,
        headers=["Student & Submission Details", "Value"],
        rows=[
            ["Name", "Thejas Gopan"],
            ["BITS Student ID", "2026EM1100153"],
            ["Course", "Data Visualization and Storytelling"],
            ["Assessment", "Individual Graded Assignment 1 (Max Marks: 20)"],
            ["Dataset Currency", "INR (₹)"],
            ["Submission Date", "5th December 2026"],
        ],
        col_widths_in=[2.4, 3.6],
        header_hex="1E3A8A",
    )

    doc.add_page_break()

    # ==================================================================
    # SECTION 1: Understanding the Business Questions (Task 1)
    # ==================================================================
    add_h1(doc, "1. Understanding the Business Questions (Task 1)")
    add_body(
        doc,
        "Management seeks an evidence-based assessment of retail performance across Technology, Furniture, and Office Supplies from 2024 to 2026. "
        "Because the raw order files contain no precomputed revenue or profit fields, all five management questions are addressed by deriving "
        "Net Sales, COGS, Net Profit, and Net Profit Margin (%) from raw transaction quantities, unit prices, discounts, unit costs, and shipping expenses:"
    )

    add_styled_table(
        doc,
        headers=["Management Question", "Primary Business Measures & Comparisons"],
        rows=[
            ["Q1. Sales change (2024–2026) & seasonality", "Annual & YoY Net Sales growth (%), Quarterly/Monthly Net Sales & Margin trends."],
            ["Q2. Regional sales/profit & profitability", "Regional Net Sales, Net Profit, Net Margin (%), Avg Discount (%), and Loss-Order count."],
            ["Q3. Category & subcategory contribution", "Category/Subcategory share of Net Sales & Net Profit (%), Margin (%), and Segment mix."],
            ["Q4. Discount, sales & profit relationship", "Discount Tier Margin (%), Loss Rate (%), and Pearson correlations (Discount vs. Sales/Profit/Margin)."],
            ["Q5. Two prioritized management actions", "Quantified profit-recovery opportunities, expected INR benefit, and pre-action checks."],
        ],
        col_widths_in=[2.5, 4.3],
    )

    add_h2(doc, "Executive Dashboard Overview (Interactive HTML Dashboard Also Provided)")
    add_figure(
        doc,
        "charts/dashboard_overview.png",
        "Figure 1: Executive Dashboard summarizing 2024–2026 KPIs (INR 35.22M Net Sales, INR 5.80M Net Profit, 16.48% Margin), regional, category, and discount performance.",
        width_in=6.8,
    )

    doc.add_page_break()

    # ==================================================================
    # SECTION 2: Data Preparation, Integration & Validation (Task 2)
    # ==================================================================
    add_h1(doc, "2. Data Preparation, Integration & Validation (Task 2)")
    add_body(
        doc,
        "All data preparation was executed reproducibly in Python (prepare_data.py). Three annual transaction files—2024 (362 rows), "
        "2025 (442 rows), and 2026 (512 rows)—were appended into a 1,316-row raw table. After removing 6 exact duplicate records, the 1,310 unique "
        "orders were enriched via many-to-one left joins with Product_Master (15 products on Product_ID) and Customer_Master (220 customers on Customer_ID). "
        "Join verification confirmed 100% key match (0 unmatched keys, 0 nulls, 1,310 rows preserved)."
    )

    add_h2(doc, "Derived Business Measures & Calculation Assumptions")
    add_bullet(doc, "Gross Sales & Discount Amount: ", "Gross Sales = Quantity × Unit_Price | Discount Amount = Gross Sales × Discount_Pct.")
    add_bullet(doc, "Net Sales: ", "Gross Sales − Discount Amount (reflects realized top-line revenue after promotional discounts).")
    add_bullet(doc, "COGS & Net Profit: ", "COGS = Quantity × Unit_Cost (from Product_Master) | Net Profit = Net Sales − COGS − Shipping_Cost.")
    add_bullet(doc, "Net Profit Margin (%): ", "(Net Profit / Net Sales) × 100. Assumption: Shipping_Cost is a transaction-level fulfillment expense borne by the retailer.")

    add_h2(doc, "Data-Cleaning Log & Validation Outcomes")
    add_styled_table(
        doc,
        headers=["ID", "Issue Identified", "Action Taken", "Justification & Validation Outcome"],
        rows=[
            ["DQ-01", "6 exact duplicate rows (2 per year: ORD-2024/25/26-0036 & -0171).", "Removed duplicates keeping first occurrence.", "Order_ID is the unique transaction key. Validated: 1,316 → 1,310 unique Order_IDs."],
            ["DQ-02", "3 misspelled Category labels in Product_Master ('Tech', 'Office Suply', 'Office Suppllies').", "Standardized to 'Technology' and 'Office Supplies'.", "Prevents category fragmentation. Validated: 15 products map cleanly to 3 categories."],
            ["DQ-03", "Float precision artifacts in Discount_Pct (e.g., 0.16999999999999998); string Order_Date.", "Rounded Discount_Pct to 2 decimals; parsed Order_Date.", "Enables exact tier grouping & time-series sorting. Validated: 0 unparseable dates."],
            ["DQ-04", "1 extreme Unit_Price outlier: ORD-2026-0225 (P004 Monitor at INR 55,564.33 vs INR 12,285 median).", "Retained & flagged (Price_Outlier_Flag).", "Unusual values not assumed errors without source audit. Flagged for sensitivity check."],
            ["DQ-05", "108 negative-profit orders & Shipping_Cost up to INR 989.40 (10-unit laptop order).", "Retained all records.", "Valid operational losses from high discounts/shipping. Arithmetic consistency verified."],
        ],
        col_widths_in=[0.6, 2.0, 1.6, 2.6],
    )

    add_h2(doc, "Validation Summary")
    add_styled_table(
        doc,
        headers=["Validation Check", "Result", "Validation Check", "Result"],
        rows=[
            ["Final Clean Row Count", "1,310 (360 / 440 / 510)", "Total Net Sales (2024–2026)", "INR 35,215,016.75"],
            ["Unmatched Master Keys / Nulls", "0 unmatched / 0 nulls", "Total Net Profit (2024–2026)", "INR 5,802,471.05 (16.48%)"],
        ],
        col_widths_in=[1.8, 1.6, 1.8, 1.6],
        header_hex="0D9488",
    )

    doc.add_page_break()

    # ==================================================================
    # SECTION 3: Answers to Management Questions (Tasks 3 & 4)
    # ==================================================================
    add_h1(doc, "3. Answers to Management Questions (Tasks 3 & 4)")

    add_h2(doc, "Q1. How have sales changed from 2024 to 2026? Are there notable trends or seasonal patterns?")
    add_body(
        doc,
        "Net Sales more than doubled (+102.9%) over the three-year period, rising from INR 7.79M (360 orders) in 2024 to INR 11.61M "
        "(+49.0% YoY, 440 orders) in 2025, and reaching INR 15.81M (+36.1% YoY, 510 orders) in 2026. Net Profit grew even faster (+219.0% overall), "
        "expanding from INR 0.95M (12.14% margin) to INR 1.84M (15.83%) and INR 3.02M (19.09%), demonstrating strong operating leverage."
    )
    add_body(
        doc,
        "Demand is heavily back-loaded into Q4, which generates 33.1% (INR 11.65M) of total sales compared to Q1's 15.1% (INR 5.30M). "
        "Across all three years, sales surge in September (INR 4.07M) and peak in October (INR 4.84M). However, aggressive holiday discounting "
        "in November (12.47% avg discount) and December (13.56% avg discount) compresses December's net margin to 12.14%—the lowest of any month.",
        bold_prefix="Seasonality: "
    )
    add_figure(
        doc,
        "charts/q1_sales_trends_seasonality.png",
        "Figure 2: Annual Net Sales & Profit growth (left) and monthly seasonal trajectory highlighting the Q4 peak (right).",
        width_in=6.7,
    )

    add_h2(doc, "Q2. Which regions generate the highest and lowest sales and profit? Does higher sales always mean higher profitability?")
    add_body(
        doc,
        "West leads both Net Sales (INR 10.56M, 30.0% share) and Net Profit (INR 1.77M, 30.5% share), followed by North (INR 9.54M sales, INR 1.65M profit). "
        "Central ranks lowest in both Net Sales (INR 3.88M, 11.0% share) and Net Profit (INR 0.52M, 8.9% share). No—higher sales does not guarantee higher "
        "profitability: North achieves the highest profit margin (17.33%), outperforming West (16.76%) despite INR 1.02M lower sales, because North maintains "
        "the lowest average discount (8.71%). Conversely, Central's margin drops to 13.28% (3.25 pp below South's 16.53% on similar sales volume) due to "
        "Central's elevated 11.90% average discount."
    )
    add_figure(
        doc,
        "charts/q2_regional_performance.png",
        "Figure 3: Regional Net Sales vs. Net Profit (left) and Net Profit Margin % relative to the 16.48% company average (right).",
        width_in=6.7,
    )

    doc.add_page_break()

    add_h2(doc, "Q3. Which product categories and subcategories contribute most and least to sales and profit?")
    add_body(
        doc,
        "Technology is the primary revenue and profit engine, contributing 78.3% of Net Sales (INR 27.57M) and 74.8% of Net Profit (INR 4.34M; 15.75% margin). "
        "Furniture contributes 19.8% of sales (INR 6.96M) and 22.5% of profit (INR 1.31M; 18.79% margin). Office Supplies contributes just 2.0% of sales "
        "(INR 0.69M) and 2.6% of profit (INR 0.15M), yet accounts for 82 of the 108 loss-making orders (75.9% of all losses) because fixed shipping fees "
        "(INR 73.5K total) erode small-ticket margins. By customer segment, Consumer leads (51.0% sales, 16.91% margin), followed by Corporate (30.4%, 16.56%) "
        "and Small Business (18.6%, 15.16%)."
    )
    add_body(
        doc,
        "At the subcategory level, Computers (Laptop 14-inch) contributes the most (39.7% of sales = INR 13.99M; 33.1% of profit = INR 1.92M), followed by "
        "Phones (25.3% sales, 21.6% profit). Writing contributes the least (0.17% of sales = INR 60.8K; 0.18% of profit = INR 10.4K), while Paper has the "
        "lowest margin (11.84%) with 71 loss-making orders out of 175."
    )
    add_figure(
        doc,
        "charts/q3_category_subcategory.png",
        "Figure 4: Category and Subcategory contribution to Net Sales (left) and Net Profit with Margin % (right).",
        width_in=6.7,
    )

    add_h2(doc, "Q4. What relationship, if any, is visible between discounts, sales and profitability?")
    add_body(
        doc,
        "There is a clear negative relationship between discounts and profitability (Pearson r = −0.494 between Discount % and Profit Margin %; "
        "r = −0.229 with Net Profit), while discounts show virtually no positive lift on order-level Net Sales (r = −0.061). As shown in Figure 5, "
        "Net Margin declines monotonically from 23.80% at 0% discount (INR 1.67M profit) to 13.84% at 11–15% discount, collapses to 4.27% at 16–20% discount, "
        "and turns negative (−0.71%, −INR 7,422 net loss, 34.4% loss rate) above 20% discount."
    )
    add_figure(
        doc,
        "charts/q4_discount_profitability.png",
        "Figure 5: Net Profit Margin % across discount tiers (left) and order-level Discount % vs. Profit Margin % scatter (right).",
        width_in=6.7,
    )

    doc.add_page_break()

    # ==================================================================
    # SECTION 4: Data-Driven Story (Task 5)
    # ==================================================================
    add_h1(doc, "4. Data-Driven Story: Key Insights & Limitations (Task 5)")
    add_body(
        doc,
        "The following three evidence-based insights connect business context, observed data, and strategic implications—explicitly separating "
        "observations (what the data shows) from interpretations (what it means for the business):"
    )

    add_h2(doc, "Insight 1: Over-Discounting Destroys Margin Without Driving Order Volume")
    add_bullet(doc, "Business Context: ", "Discounts are widely used across regions and Q4 campaigns to stimulate demand (9.36% overall average discount).")
    add_bullet(doc, "Key Findings (Observation): ", "Orders with >15% discount (188 orders, 14.4% of volume) generate only INR 133K in Net Profit (2.3% of total profit), and orders >20% (64 orders) lose −INR 7,422 overall. Correlation between Discount % and order Net Sales is near zero (r = −0.061).")
    add_bullet(doc, "Implications (Interpretation): ", "Heavy discounting (>15%) is subsidizing purchases that would likely occur at lower discount tiers, explaining why Central (11.90% avg discount) lags North (8.71% avg discount) by 4.05 percentage points in margin.")

    add_h2(doc, "Insight 2: Fixed Shipping Overhead Turns Low-Ticket Office Supplies into a Profit Drain")
    add_bullet(doc, "Business Context: ", "Office Supplies accounts for 30.9% of order count (405 orders) despite representing only 2.0% of revenue.")
    add_bullet(doc, "Key Findings (Observation): ", "82 of the company's 108 loss-making orders occur in Office Supplies—71 in Paper alone (40.6% loss rate). Shipping costs average INR 181/order in Office Supplies, frequently exceeding the INR 100–INR 150 gross margin on 1–3 unit Paper/Writing orders.")
    add_bullet(doc, "Implications (Interpretation): ", "Unconstrained single-item fulfillment on low-ASP products creates structural per-order losses. Unless these orders serve as loss-leader hooks for Technology/Furniture buyers, minimum order thresholds are urgently needed.")

    add_h2(doc, "Insight 3: Q4 Volume Surge Masks a December Margin Hangover")
    add_bullet(doc, "Business Context: ", "Retail demand peaks strongly in Q4 (33.1% of annual sales), led by September–October.")
    add_bullet(doc, "Key Findings (Observation): ", "While October delivers peak sales (INR 4.84M) at a healthy 16.46% margin (8.09% avg discount), November and December see average discounts jump to 12.47% and 13.56%, pulling December's margin down to 12.14% (4.34 pp below average).")
    add_bullet(doc, "Implications (Interpretation): ", "Late-Q4 promotional campaigns appear reactive rather than value-accretive, training customers to wait for steep year-end markdowns on high-demand Technology items.")

    add_h2(doc, "Limitations & Sensitivity Analysis")
    add_bullet(doc, "1. Price Outlier Sensitivity (ORD-2026-0225): ", "A single retained West/Technology/Monitors order is priced at INR 55,564.33 (4.5× the P004 median), representing 0.27% of total Net Sales (INR 94.5K) and 1.32% of Net Profit (INR 76.8K). Excluding it would not alter any regional or category rankings.")
    add_bullet(doc, "2. Missing Cost & Return Dimensions: ", "The dataset excludes product returns, customer acquisition costs (CAC), and warehouse overhead; actual net profitability may be lower if high-discount or Technology orders experience higher return rates.")
    add_bullet(doc, "3. Shipping Cost Structure: ", "Shipping_Cost is reported at the transaction level without weight or distance metadata, limiting granular logistics optimization.")

    doc.add_page_break()

    # ==================================================================
    # SECTION 5: Prioritized Recommendations (Task 6 / Q5)
    # ==================================================================
    add_h1(doc, "5. Prioritized Recommendations (Task 6 / Management Question 5)")
    add_body(doc, "Based on the analysis, management should prioritize the following two specific, feasible actions:")

    add_styled_table(
        doc,
        headers=[
            "Dimension",
            "Recommendation 1: Cap Discounts at 15% (Approval Gate Above 15%)",
            "Recommendation 2: Minimum Order / Bundled Shipping for Office Supplies",
        ],
        rows=[
            [
                "Supporting Finding",
                "Orders >15% discount (188 orders) yield just 2.3% of total profit; >20% discount loses −INR 7,422 (34.4% loss rate). Central's 11.90% avg discount drags its margin to 13.28%, and Dec discounting (13.56%) drops margin to 12.14%.",
                "82 of 108 loss-making orders occur in Office Supplies (71 in Paper, 40.6% loss rate), where ~INR 181/order shipping exceeds gross margin on small-ticket Paper and Writing purchases.",
            ],
            [
                "Proposed Action",
                "Implement a 15% standard discount ceiling across all regions and Q4 campaigns; require regional manager sign-off for any exception above 15%.",
                "Introduce a INR 1,500 minimum order threshold for free shipping (or bundle Paper/Writing into 5-unit multipacks) on Office Supplies.",
            ],
            [
                "Expected Business Benefit",
                "Re-pricing >15% discounted orders to the 11–15% tier (13.84% margin) is projected to recover ~INR 460K+ in Net Profit over a 3-year cycle without sacrificing top-line demand (r = −0.061).",
                "Eliminating sub-INR 1,000 standalone Paper/Writing fulfillment losses converts ~70–82 loss orders into break-even or ~20% margin transactions, saving ~INR 15K–INR 25K in direct losses and improving fulfillment efficiency.",
            ],
            [
                "Pre-Action Investigation",
                "Audit whether >15% discounts are tied to contracted Corporate/Small Business bulk agreements or slow-moving Furniture clearance before enforcing a hard cap.",
                "Run a Customer_ID cross-sell analysis to verify whether low-ticket Office Supplies buyers also purchase high-margin Technology/Furniture (loss-leader effect).",
            ],
        ],
        col_widths_in=[1.3, 2.75, 2.75],
    )

    add_h1(doc, "6. Conclusion & Submission Deliverables")
    add_body(
        doc,
        "BITS Retail has achieved strong top-line momentum (+102.9% Net Sales growth from 2024 to 2026) and expanding overall profitability (12.14% to 19.09%). "
        "By tightening discount governance above 15%—especially in the Central region and late Q4—and restructuring fulfillment economics for low-ticket "
        "Office Supplies, management can protect margins while sustaining growth."
    )

    add_styled_table(
        doc,
        headers=["Deliverable", "File Name", "Description"],
        rows=[
            ["Report (PDF & DOCX)", "2026EM1100153_DVS_Report.pdf / .docx", "Report covering Tasks 1–6, Q1–Q5, visuals, insights & recommendations."],
            ["Interactive Dashboard", "BITS_Retail_Dashboard.html & build_dashboard.py", "Interactive HTML dashboard with Year, Region, Category & Segment slicers."],
            ["Reproducible Prep & Visuals", "prepare_data.py & build_visuals.py", "End-to-end Python scripts for cleaning, integration, measures & charts."],
            ["Cleaned Dataset", "BITS_Retail_Cleaned.xlsx", "1,310-row cleaned & integrated dataset with Cleaning Log & Validation tabs."],
            ["Data-Cleaning Log", "Data_Cleaning_Log.csv", "Standalone log of issues, actions, justifications & validation outcomes."],
        ],
        col_widths_in=[1.7, 2.3, 2.8],
        header_hex="0D9488",
    )

    out_path = "2026EM1100153_DVS_Report.docx"
    doc.save(out_path)
    print(f"Editable Word report generated: {out_path}")


if __name__ == "__main__":
    main()
