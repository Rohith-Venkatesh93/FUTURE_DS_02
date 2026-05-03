# Task 2: Customer Retention & Churn Analysis

**Future Interns – Data Science & Analytics Track**
**Track Code:** DS | **Repository:** FUTURE_DS_02

---

## Project Overview

End-to-end churn analysis for a subscription-based business with **5,000 customers** across 7 countries and 4 plan tiers. Combines cohort analysis, churn driver identification, and customer lifetime value estimation to surface targeted retention strategies.

## Objective

- Quantify churn rate and identify high-risk customer profiles
- Build a cohort retention heatmap to track customer lifecycle
- Identify the strongest churn drivers (contract, plan, tenure, support behaviour)
- Recommend retention initiatives backed by data

## Tools & Technologies

`Python` `Pandas` `NumPy` `Matplotlib` `Seaborn` `Cohort Analysis` `Jupyter Notebook`

## Dataset

Synthetic subscription dataset modelling realistic churn drivers:

| Field | Description |
|---|---|
| Customer_ID, Signup_Date, Last_Active | Lifecycle markers |
| Age, Gender, Country | Demographics |
| Plan | Basic / Standard / Premium / Enterprise |
| Contract | Monthly / Annual / Two-Year |
| Payment_Method | 4 payment options |
| Monthly_Charges, Total_Charges | Revenue metrics |
| Tenure_Months, Support_Calls | Engagement metrics |
| Avg_Monthly_Usage_Hrs | Product usage |
| Churned, Churn_Date | Target variable |

## Key Performance Indicators

| Metric | Value |
|---|---|
| Total Customers | 5,000 |
| Churn Rate | **32.26%** |
| Retention Rate | **67.74%** |
| Avg Customer Lifetime | 16.1 months |
| Avg Customer Lifetime Value | $376 |
| Revenue Lost to Churn | $294,909 |

## Dashboard

![Churn Analysis Dashboard](dashboards/churn_dashboard.png)

## Key Insights

**1. Contract Type is the #1 Churn Driver**
Monthly contract customers churn at **44.5%**, more than 3× the rate of Two-Year contract holders (13.0%). Annual contracts sit in between at 19.5%. Locking customers into longer commitments has the highest impact on retention.

**2. First 90 Days Are Critical**
Customers in the **0–3 month tenure bucket churn at 73%**, dropping to 54% in months 3–6 and 41% in months 6–12. By 24+ months, churn falls to just 6%. The onboarding window is where retention battles are won or lost.

**3. Basic Plan Has Disproportionate Churn**
Basic plan customers churn at 38.9%, vs. Enterprise at 20.5%. This may reflect price sensitivity, lower perceived value, or weaker product engagement at the entry tier.

**4. Support Calls Signal Distress**
Customers making **5+ support calls show ~65% churn rates**. Support call volume is a strong leading indicator of churn risk and an opportunity for proactive intervention.

**5. Bank Transfer Users Churn More**
Customers paying via Bank Transfer churn at higher rates than credit card users — likely linked to friction in renewal/payment flows. Encouraging auto-renewing payment methods reduces involuntary churn.

**6. Engagement Predicts Retention**
Retained customers average significantly higher monthly usage hours than churned customers. Low-usage flags (e.g. <20 hrs/month after week 4) are strong early-warning indicators.

## Actionable Recommendations

1. **Push annual/two-year contracts at signup** — offer 10–15% discount incentives to convert Monthly subscribers; expected to reduce churn by 20+ points on the affected cohort.
2. **Build a 90-day onboarding programme** — guided product walkthrough, success milestones, and a 30/60/90 day check-in. Target the 73% early-churn rate.
3. **Trigger retention outreach after 3 support calls** — proactive customer success contact, possibly with a credit or upgrade offer.
4. **Migrate Bank Transfer users to auto-pay** — campaign to switch payment method with a one-time bonus.
5. **Build a churn-risk scoring model** — combine tenure, plan, support calls, and usage hours into a daily risk score; route high-risk accounts to retention specialists.
6. **Re-engineer Basic plan value** — add at least one differentiating feature or shift unhappy Basic users to Standard with a discounted upgrade.

## Cohort Analysis Highlights

The cohort retention heatmap shows the percentage of each signup cohort still active in subsequent months. Key observations:

- Most cohorts retain 90%+ in the first month, dropping steeply to 80% by month 3 and 70% by month 6.
- Newer 2024 cohorts show slightly improved early retention vs. 2023 cohorts — possibly reflecting onboarding improvements.
- The cohort view is a powerful tool for measuring whether retention initiatives have impact over time.

## Repository Structure

```
FUTURE_DS_02/
├── data/
│   ├── customer_data.csv             # Raw customer dataset
│   ├── churn_by_contract.csv         # Aggregated churn by contract
│   ├── churn_by_plan.csv             # Aggregated churn by plan
│   └── cohort_retention.csv          # Cohort retention matrix
├── notebooks/
│   ├── churn_analysis.ipynb          # Full Jupyter notebook
│   └── analysis.py                   # Equivalent Python script
├── dashboards/
│   └── churn_dashboard.png           # Final dashboard
├── reports/
│   └── powerbi_guide.md              # Power BI build guide
├── generate_data.py                  # Synthetic data generator
└── README.md                         # This file
```

## How to Reproduce

```bash
git clone https://github.com/<your-username>/FUTURE_DS_02.git
cd FUTURE_DS_02
pip install pandas numpy matplotlib seaborn jupyter
python generate_data.py
python notebooks/analysis.py
```

## Skills Demonstrated

- Cohort analysis & retention curve construction
- Churn driver identification across multiple dimensions
- Customer lifetime value (CLV) estimation
- Survival-style tenure bucketing
- Translating churn data into retention strategy

## Power BI Version

A Power BI build guide is included in `reports/powerbi_guide.md` to recreate the cohort heatmap and KPI cards in Power BI Desktop.

---

**Author:** Rohith Venkatesh
**Internship:** Future Interns – Data Science & Analytics
**LinkedIn:** [Your LinkedIn URL]
