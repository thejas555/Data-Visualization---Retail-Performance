# Assignment 1: From Raw Data to Business Decisions

**Institution:** BITS Pilani Digital  
**Course:** Data Visualization and Storytelling  
**Assessment Type:** Individual graded assignment  
**Maximum Marks:** 20  
**Submission Deadline and Duration:** 5th December 2026, 11:59 PM  

---

## Business Scenario

You are a business analyst supporting a retail company selling technology, furniture and office-supply products across multiple regions. Management wants to understand changes in sales and profitability over 2024–2026, the contribution of product categories and customer segments, and opportunities to improve performance. The company has provided separate annual order files and product/customer master data. The files require preparation before analysis.

---

## Management Questions

1. How have sales changed from 2024 to 2026? Are there notable trends or seasonal patterns?
2. Which regions generate the highest and lowest sales and profit? Does higher sales always mean higher profitability?
3. Which product categories and subcategories contribute most and least to sales and profit?
4. What relationship, if any, is visible between discounts, sales and profitability?
5. Based on your analysis, which two actions should management prioritize, and why?

> **Note:** Answer all five questions using appropriate visualizations, supporting calculations and a coherent narrative. There is no fixed number of charts: choose as many as needed to communicate the findings clearly without redundancy. Do not invent additional required questions.

---

## Learning Outcomes

- Combine annual datasets and enrich transactions using master tables.
- Identify and resolve data-quality issues using defensible decisions.
- Determine and calculate relevant business measures from raw fields.
- Choose accurate, clear visualizations and communicate a coherent business story.
- Make actionable recommendations supported by evidence.

---

## Files Supplied

| File | Contents |
| :--- | :--- |
| `BITS_Retail_2024.xlsx` *(present in workspace as `BITS_Retail_2024 (1).xlsx`)* | 2024 order transactions (`Orders_2024`, 362 data rows) |
| `BITS_Retail_2025.xlsx` | 2025 order transactions (`Orders_2025`, 442 data rows) |
| `BITS_Retail_2026.xlsx` | 2026 order transactions (`Orders_2026`, 512 data rows) |
| `BITS_Retail_Master.xlsx` | `Product_Master` (15 data rows) and `Customer_Master` (220 data rows) |
| `BITS_Retail_Student_Guide.xlsx` | Field definitions and business conventions (`Data_Guide`) |

### Schema & Field Definitions (from `BITS_Retail_Student_Guide.xlsx` & Source Files)

- **Dataset:** Retail transactions for 2024–2026
- **Currency:** INR (₹)
- **Order Transaction Columns:** `Order_ID`, `Order_Date`, `Customer_ID`, `Product_ID`, `Region`, `Quantity`, `Unit_Price`, `Discount_Pct`, `Shipping_Cost`
  - `Order_ID`: Unique identifier for a transaction
  - `Order_Date`: Transaction date in `YYYY-MM-DD` format
  - `Customer_ID`: Key for `Customer_Master`
  - `Product_ID`: Key for `Product_Master`
  - `Region`: Region where transaction occurred
  - `Quantity`: Units ordered
  - `Unit_Price`: Selling price per item before discount
  - `Discount_Pct`: Fraction of unit price discounted (`0.10` means 10%)
  - `Shipping_Cost`: Shipping expense for entire transaction
- **`Product_Master` Columns:** `Product_ID`, `Product_Name`, `Category`, `Subcategory`, `Unit_Cost`
  - `Unit_Cost`: Cost to retailer for one unit; sourced from Product Master
  - `Category`: Product category
- **`Customer_Master` Columns:** `Customer_ID`, `Customer_Segment`

---

## Assignment Tasks

### Task 1 — Understand the given business questions (2 marks)
Explain briefly how your analysis will address the management questions provided above, including which business measures and comparisons are relevant. You are **NOT** required to formulate your own business questions.

### Task 2 — Prepare and integrate the data (5 marks)
- Inspect the source tables, document their structure, and append the three annual order files.
- Merge relevant product and customer attributes using suitable keys; verify join quality and row counts.
- Profile the data and identify duplicate records, inconsistent labels and unusual values. Explain and justify any correction, removal or retention.
- Decide which business measures are required; create them using available raw fields and clearly state calculation assumptions.
- Document validation checks (e.g., duplicates, unmatched keys, data types, arithmetic consistency) and provide reproducible transformation steps.

> **Important Constraints:**  
> - Do not assume that all unusual values are errors.  
> - Do not remove records without a documented reason.  
> - No precomputed sales or profit fields are provided.

### Task 3 — Select and create appropriate business visualizations (4 marks)
Create appropriate visualizations to answer all the supplied management questions. There is no minimum, maximum or fixed number of visuals. Select chart types suited to the analysis; include accurate axes, units, titles and legends where needed. Organize the visuals into a dashboard with meaningful filters or slicers where supported by the chosen tool.

### Task 4 — Apply effective visualization design (3 marks)
Use clear titles, readable labels, consistent color encoding, appropriate scales, and an intentional visual hierarchy. Avoid unnecessary decoration, 3-D effects, misleading axes, and clutter. Highlight key evidence without distorting comparisons.

### Task 5 — Tell a data-driven story (4 marks)
Present at least three distinct, evidence-based insights connected in a logical narrative: **business context → key findings → implications**. Reference the relevant visuals and distinguish observations from interpretations. Discuss relevant limitations arising from data preparation or assumptions.

### Task 6 — Recommend actions (2 marks)
Provide two specific, feasible business recommendations, each supported by a finding. Explain the expected business benefit and, where appropriate, what should be investigated before action.

---

## Submission Requirements

1. **PDF Report:** One PDF report, recommended **5–7 pages** excluding optional appendix, answering each supplied business question, documenting data preparation, and including clear dashboard screenshots, at least three insights, and two recommendations.
2. **Working Files:** The editable dashboard working file (or an accessible interactive dashboard link) **AND** reproducible data-preparation working files, as appropriate for the tool used.
3. **Cleaned Dataset:** A separate cleaned and integrated dataset in Excel or CSV format.
4. **Data-Cleaning Log:** A brief data-cleaning log: issue identified, action taken, justification, and validation outcome.

### Tool Choice & Academic Integrity
- **Tool choice:** Any suitable tool (including Power BI, Tableau, Excel, Python or equivalent). Grading is tool-neutral.
- **Academic integrity:** Work must be individual and appropriately attributed; follow institutional academic-integrity rules.

---

## Grading Overview

| Criterion | Marks |
| :--- | :---: |
| Understanding the given business questions | 2 |
| Data integration, cleaning and measures | 5 |
| Visualization selection and accuracy | 4 |
| Visual design | 3 |
| Storytelling and insights | 4 |
| Business recommendations | 2 |
| **TOTAL** | **20** |
