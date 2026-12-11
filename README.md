# BITS Retail Sales & Profitability Analysis (2024–2026)

End-to-end data preparation, exploratory analysis, interactive dashboard, and executive report for **BITS Pilani Digital — Data Visualization and Storytelling (Assignment 1)**.

## Project Highlights
- **Growth & Seasonality:** Net Sales grew **+102.9%** from INR 7.79M (2024) to INR 15.81M (2026), with Net Profit Margin expanding from **12.14%** to **19.09%**. Q4 drives **33.1%** of total sales, peaking in October (INR 4.84M), while heavy Nov–Dec discounting pulls December's margin down to **12.14%**.
- **Regional Performance:** **West** leads sales (INR 10.56M) and profit (INR 1.77M), while **North** achieves the highest margin (**17.33%**). **Central** ranks lowest (INR 3.88M sales, **13.28%** margin) due to an 11.90% average discount.
- **Category & Discount Insights:** **Technology** contributes **78.3%** of sales and **74.8%** of profit; **Office Supplies** accounts for **82 of 108** loss-making orders. Discounts correlate negatively with Profit Margin (*r* = −0.494) with no top-line lift (*r* = −0.061), turning net-negative (**−0.71%**) above 20% discount.

## Key Files
- `BITS_Retail_Dashboard.html` — Self-contained interactive dashboard with Year, Region, Category, and Customer Segment slicers.
- `2026EM1100153_DVS_Report.pdf` / `.docx` — Executive report covering business questions, data prep, visuals, insights, and recommendations.
- `BITS_Retail_Cleaned.xlsx` — Cleaned & integrated 1,310-row dataset with `Data_Cleaning_Log` and `Validation_Summary` tabs.
- `Data_Cleaning_Log.csv` — Structured log of all data-quality issues, actions, justifications, and validation outcomes.
- `prepare_data.py`, `build_visuals.py`, `build_dashboard.py`, `generate_docx.py`, `generate_report.py` — Reproducible Python pipeline.

## Quick Start
```bash
python prepare_data.py
python build_visuals.py
python build_dashboard.py
```
Open `BITS_Retail_Dashboard.html` directly in any browser to explore the interactive dashboard.
