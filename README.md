# PesaPap Growth & Onboarding Analytics Capstone (Track B)

## Business Problem
PesaPap needs to understand what drives active mobile-money usage, retention, and transaction volume across counties, acquisition channels, and products—and evaluate whether a streamlined onboarding experience (`Group B`) outperforms the baseline (`Group A`).

## Key Findings
- **Activation & Transaction Volume:** **3,117** of **3,500** users (**89.06%**) completed valid transactions totaling **KES 7,784,213.36** across **9,009** transactions (ARPU: **KES 2,224.06**).
- **A/B Experiment (`B` vs `A`):** Group B conversion is **18.39%** vs. Group A **13.65%** (**+4.74 pp**, **+34.77%** relative lift, 95% CI **[+2.32%, +7.17%]**, $p = 0.0001$).
- **Segmentation & Retention:** RFM segmentation separates active champions and loyal users from at-risk, hibernating, and unactivated cohorts, with cohort tables tracking repeat usage over time.

## Tools Used
- Python (`pandas`, `numpy`, `scipy`, `matplotlib`, `openpyxl`, `nbformat`), SQLite, SQL, Google Colab, Git & GitHub, BI dashboard / reporting tools.

## Repository Structure
- `README.md` — Project overview, findings, setup instructions, and deliverables guide.
- `data/README.md` — Data source, licence, access date, table grain, and Ethics & Privacy Statement.
- `data/generate_capstone_data.py` — Reproducible synthetic dataset generator (`seed = 77`).
- `src/cleaning.py` — Reusable data-cleaning function returning cleaned tables and a `cleaning_log`.
- `notebooks/01_cleaning.ipynb` — Six-dimension data-quality audit, cleaning log, and SQLite load.
- `notebooks/02_eda.ipynb` — Univariate, bivariate, and segmentation EDA with charts.
- `notebooks/03_analysis.ipynb` — SQL execution via `pd.read_sql`, KPI scorecard with definitions, and statistical test.
- `sql/queries.sql` — Six commented SQL queries including `JOIN`, `GROUP BY ... HAVING`, and window functions.
- `reports/executive_summary.md` — Executive summary (`Big Idea`, `Key Findings`, `Recommendations`, `Business Impact`, `Limitations`).
- `reports/stakeholder_summary.xlsx` — Filterable summary table for stakeholders.
- `reports/visual_report.pdf` (or `reports/dashboard.png`) & `reports/slides.pdf` — Visual report/dashboard and presentation slides.
- `requirements.txt` — Python dependencies.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
