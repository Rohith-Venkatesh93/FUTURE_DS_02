# Power BI Build Guide — Task 2: Churn & Retention Dashboard

## 1. Data Import

1. Power BI Desktop → **Get Data** → **Text/CSV**
2. Load `data/customer_data.csv`
3. In Power Query, verify types:
   - `Signup_Date`, `Last_Active`, `Churn_Date` → Date
   - `Churned` → Whole Number (0/1)
   - `Monthly_Charges`, `Total_Charges` → Decimal
4. **Close & Apply**

## 2. Calculated Columns

```dax
Tenure_Bucket =
SWITCH (
    TRUE(),
    customer_data[Tenure_Months] <= 3, "0-3m",
    customer_data[Tenure_Months] <= 6, "3-6m",
    customer_data[Tenure_Months] <= 12, "6-12m",
    customer_data[Tenure_Months] <= 24, "12-24m",
    "24m+"
)

Age_Group =
SWITCH (
    TRUE(),
    customer_data[Age] <= 25, "18-25",
    customer_data[Age] <= 35, "26-35",
    customer_data[Age] <= 45, "36-45",
    customer_data[Age] <= 55, "46-55",
    "56+"
)

Signup_Cohort = FORMAT(customer_data[Signup_Date], "YYYY-MM")
```

## 3. DAX Measures

```dax
Total Customers = COUNTROWS(customer_data)

Churned Customers = CALCULATE(COUNTROWS(customer_data), customer_data[Churned] = 1)

Retained Customers = CALCULATE(COUNTROWS(customer_data), customer_data[Churned] = 0)

Churn Rate % = DIVIDE([Churned Customers], [Total Customers]) * 100

Retention Rate % = 100 - [Churn Rate %]

Avg CLV = AVERAGE(customer_data[Total_Charges])

Avg Tenure (Months) = AVERAGE(customer_data[Tenure_Months])

Revenue Lost to Churn =
CALCULATE(SUM(customer_data[Total_Charges]), customer_data[Churned] = 1)
```

## 4. Visual Configuration

| # | Visual | Fields |
|---|---|---|
| 1 | KPI Cards (×4) | Total Customers, Churn Rate %, Retention Rate %, Avg CLV |
| 2 | Donut Chart | Legend: Churned (with custom labels Retained/Churned) · Values: Total Customers |
| 3 | Column Chart | Axis: Contract · Values: Churn Rate % | Sort: Monthly, Annual, Two-Year |
| 4 | Column Chart | Axis: Plan · Values: Churn Rate % | Sort: Basic→Enterprise |
| 5 | Column Chart | Axis: Tenure_Bucket · Values: Churn Rate % | Sort: 0-3m → 24m+ |
| 6 | Matrix (Heatmap) | Rows: Signup_Cohort · Columns: Months Since Signup · Values: Retention % | Use conditional formatting |
| 7 | Line Chart | Axis: Support_Calls · Values: Churn Rate % |
| 8 | Bar Chart | Axis: Payment_Method · Values: Churn Rate % |
| 9 | Bar Chart | Axis: Country · Values: Churn Rate % |
| 10 | Column Chart | Axis: Age_Group · Values: Churn Rate % |
| 11 | Box & Whisker (custom visual) | Category: Churned · Values: Avg_Monthly_Usage_Hrs |

## 5. Cohort Heatmap (Advanced)

The cohort heatmap requires a Months-Since-Signup measure. Create a calculated column:

```dax
Cohort_Month_Num =
DATEDIFF (
    customer_data[Signup_Date],
    IF (
        ISBLANK(customer_data[Churn_Date]),
        customer_data[Last_Active],
        customer_data[Churn_Date]
    ),
    MONTH
)
```

Build a Matrix visual with:
- **Rows:** `Signup_Cohort`
- **Columns:** `Cohort_Month_Num` (filter to 0-12)
- **Values:** Custom measure calculating % of cohort still active at each month
- Apply conditional formatting (Red 0% → Yellow 50% → Green 100%)

## 6. Slicers

- Plan, Contract, Country, Gender, Age_Group

## 7. Layout

Page size 1280×720. Place KPI cards across top. Group churn drivers (contract, plan, tenure) in middle row. Cohort heatmap should occupy a wide area. Demographics (country, age, payment) in bottom row.

## 8. Publish & Submit

- Save as `Churn_Dashboard.pbix`
- Publish to Power BI Service
- Commit `.pbix` + screenshots to your repo
