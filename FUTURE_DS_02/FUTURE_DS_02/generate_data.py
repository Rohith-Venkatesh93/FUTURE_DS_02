"""
Task 2: Customer Retention & Churn Analysis
Synthetic dataset - subscription-based business (e.g., streaming/SaaS)
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(123)
N_CUSTOMERS = 5000

# Plans
plans = ['Basic', 'Standard', 'Premium', 'Enterprise']
plan_weights = [0.40, 0.35, 0.20, 0.05]
plan_prices = {'Basic': 9.99, 'Standard': 19.99, 'Premium': 34.99, 'Enterprise': 79.99}

# Demographics
genders = ['Male', 'Female', 'Other']
gender_weights = [0.48, 0.49, 0.03]

countries = ['UK', 'USA', 'Canada', 'Germany', 'France', 'Australia', 'India']
country_weights = [0.20, 0.30, 0.10, 0.12, 0.10, 0.08, 0.10]

payment_methods = ['Credit Card', 'PayPal', 'Direct Debit', 'Bank Transfer']
contracts = ['Monthly', 'Annual', 'Two-Year']
contract_weights = [0.55, 0.35, 0.10]

records = []
signup_start = datetime(2022, 1, 1)
analysis_date = datetime(2024, 12, 31)

for i in range(N_CUSTOMERS):
    customer_id = f"CUST-{i+1:05d}"

    # Signup date — most signed up in 2022-2023
    days_since_start = np.random.randint(0, (analysis_date - signup_start).days - 30)
    signup_date = signup_start + timedelta(days=days_since_start)

    age = int(np.clip(np.random.normal(38, 12), 18, 75))
    gender = np.random.choice(genders, p=gender_weights)
    country = np.random.choice(countries, p=country_weights)
    plan = np.random.choice(plans, p=plan_weights)
    contract = np.random.choice(contracts, p=contract_weights)
    payment_method = np.random.choice(payment_methods)

    monthly_charges = plan_prices[plan] + np.random.uniform(-1, 3)

    # Churn probability factors
    churn_prob = 0.20  # base

    # Contract type huge effect
    if contract == 'Monthly': churn_prob += 0.20
    elif contract == 'Annual': churn_prob -= 0.05
    else: churn_prob -= 0.12  # Two-Year

    # Plan effect
    if plan == 'Basic': churn_prob += 0.08
    elif plan == 'Premium': churn_prob -= 0.05
    elif plan == 'Enterprise': churn_prob -= 0.10

    # Tenure effect (newer customers churn more)
    tenure_days = (analysis_date - signup_date).days
    if tenure_days < 90: churn_prob += 0.15
    elif tenure_days > 730: churn_prob -= 0.10

    # Support calls
    support_calls = max(0, int(np.random.poisson(2.5)))
    if support_calls > 5: churn_prob += 0.15
    elif support_calls > 3: churn_prob += 0.08

    # Payment method
    if payment_method == 'Bank Transfer': churn_prob += 0.05

    # Age — younger churn slightly more
    if age < 25: churn_prob += 0.05
    elif age > 55: churn_prob -= 0.04

    churn_prob = np.clip(churn_prob, 0.02, 0.85)
    churned = np.random.random() < churn_prob

    if churned:
        # Churn occurred at random point during tenure
        churn_offset = np.random.randint(30, max(31, tenure_days))
        churn_date = signup_date + timedelta(days=churn_offset)
        if churn_date > analysis_date:
            churn_date = analysis_date
        active_days = (churn_date - signup_date).days
        last_active = churn_date
    else:
        churn_date = None
        active_days = tenure_days
        last_active = analysis_date - timedelta(days=np.random.randint(0, 14))

    total_charges = round(monthly_charges * (active_days / 30), 2)

    # Engagement metrics
    avg_monthly_usage_hrs = round(np.clip(np.random.normal(45, 20), 1, 200), 1)
    if churned: avg_monthly_usage_hrs *= np.random.uniform(0.3, 0.8)

    records.append({
        'Customer_ID': customer_id,
        'Signup_Date': signup_date.strftime('%Y-%m-%d'),
        'Age': age,
        'Gender': gender,
        'Country': country,
        'Plan': plan,
        'Contract': contract,
        'Payment_Method': payment_method,
        'Monthly_Charges': round(monthly_charges, 2),
        'Total_Charges': total_charges,
        'Tenure_Days': active_days,
        'Tenure_Months': round(active_days / 30, 1),
        'Support_Calls': support_calls,
        'Avg_Monthly_Usage_Hrs': round(avg_monthly_usage_hrs, 1),
        'Last_Active': last_active.strftime('%Y-%m-%d'),
        'Churn_Date': churn_date.strftime('%Y-%m-%d') if churn_date else '',
        'Churned': 1 if churned else 0
    })

df = pd.DataFrame(records)
df.to_csv('/home/claude/FUTURE_DS_02/data/customer_data.csv', index=False)

print(f"Generated {len(df)} customers")
print(f"Overall churn rate: {df['Churned'].mean()*100:.2f}%")
print(f"Churn by contract:\n{df.groupby('Contract')['Churned'].mean().round(3)}")
print(f"Churn by plan:\n{df.groupby('Plan')['Churned'].mean().round(3)}")
