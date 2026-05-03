"""
Task 2: Customer Retention & Churn Analysis
Cohort + churn driver analysis + retention dashboard
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.gridspec import GridSpec

sns.set_style("whitegrid")
plt.rcParams['axes.titleweight'] = 'bold'

df = pd.read_csv('/home/claude/FUTURE_DS_02/data/customer_data.csv')
df['Signup_Date'] = pd.to_datetime(df['Signup_Date'])
df['Last_Active'] = pd.to_datetime(df['Last_Active'])
df['Churn_Date'] = pd.to_datetime(df['Churn_Date'], errors='coerce')
df['Signup_Cohort'] = df['Signup_Date'].dt.to_period('M').astype(str)

# ---------- KPIs ----------
total_customers = len(df)
churned = df['Churned'].sum()
retained = total_customers - churned
churn_rate = (churned / total_customers) * 100
retention_rate = 100 - churn_rate

# Customer lifetime value (proxy)
avg_clv = df['Total_Charges'].mean()
avg_tenure = df['Tenure_Months'].mean()
total_revenue_lost = df[df['Churned']==1]['Total_Charges'].sum()

print("=" * 60)
print("RETENTION & CHURN KPIs")
print("=" * 60)
print(f"Total Customers:          {total_customers:,}")
print(f"Churned Customers:        {churned:,}")
print(f"Retained Customers:       {retained:,}")
print(f"Churn Rate:               {churn_rate:.2f}%")
print(f"Retention Rate:           {retention_rate:.2f}%")
print(f"Avg Customer Lifetime:    {avg_tenure:.1f} months")
print(f"Avg CLV (Total Charges):  ${avg_clv:.2f}")
print(f"Revenue lost to churn:    ${total_revenue_lost:,.2f}")

# ---------- Cohort Analysis ----------
# Cohort retention: % of each signup-month cohort still active each month after signup
df['Activity_End'] = df.apply(lambda r: r['Churn_Date'] if pd.notna(r['Churn_Date']) else r['Last_Active'], axis=1)
df['Cohort_Month_Num'] = ((df['Activity_End'].dt.year - df['Signup_Date'].dt.year) * 12 +
                          (df['Activity_End'].dt.month - df['Signup_Date'].dt.month))

cohort_sizes = df.groupby('Signup_Cohort').size()
# Build retention matrix
cohort_data = []
for cohort in df['Signup_Cohort'].unique():
    cohort_customers = df[df['Signup_Cohort'] == cohort]
    size = len(cohort_customers)
    for m in range(0, 13):
        retained_m = (cohort_customers['Cohort_Month_Num'] >= m).sum()
        cohort_data.append({'Cohort': cohort, 'Month_Number': m, 'Retention_Rate': retained_m/size*100})

cohort_df = pd.DataFrame(cohort_data)
cohort_pivot = cohort_df.pivot(index='Cohort', columns='Month_Number', values='Retention_Rate')
# Keep only cohorts with enough history
cohort_pivot = cohort_pivot.tail(15)

# ---------- Churn drivers ----------
churn_by_contract = df.groupby('Contract')['Churned'].agg(['mean', 'count']).reset_index()
churn_by_contract['Churn_Rate'] = churn_by_contract['mean'] * 100

churn_by_plan = df.groupby('Plan')['Churned'].agg(['mean', 'count']).reset_index()
churn_by_plan['Churn_Rate'] = churn_by_plan['mean'] * 100

churn_by_payment = df.groupby('Payment_Method')['Churned'].agg(['mean', 'count']).reset_index()
churn_by_payment['Churn_Rate'] = churn_by_payment['mean'] * 100

churn_by_country = df.groupby('Country')['Churned'].agg(['mean', 'count']).reset_index()
churn_by_country['Churn_Rate'] = churn_by_country['mean'] * 100
churn_by_country = churn_by_country.sort_values('Churn_Rate', ascending=False)

# Tenure buckets
df['Tenure_Bucket'] = pd.cut(df['Tenure_Months'], bins=[0, 3, 6, 12, 24, 100],
                              labels=['0-3m', '3-6m', '6-12m', '12-24m', '24m+'])
churn_by_tenure = df.groupby('Tenure_Bucket', observed=True)['Churned'].mean().reset_index()
churn_by_tenure['Churn_Rate'] = churn_by_tenure['Churned'] * 100

# Support calls effect
churn_by_support = df.groupby('Support_Calls')['Churned'].mean().reset_index()
churn_by_support['Churn_Rate'] = churn_by_support['Churned'] * 100
churn_by_support = churn_by_support[churn_by_support['Support_Calls'] <= 8]

# Age groups
df['Age_Group'] = pd.cut(df['Age'], bins=[0, 25, 35, 45, 55, 100],
                          labels=['18-25', '26-35', '36-45', '46-55', '56+'])
churn_by_age = df.groupby('Age_Group', observed=True)['Churned'].mean().reset_index()
churn_by_age['Churn_Rate'] = churn_by_age['Churned'] * 100

# ============================================================
# DASHBOARD
# ============================================================
fig = plt.figure(figsize=(20, 14))
gs = GridSpec(4, 4, figure=fig, hspace=0.6, wspace=0.4)

fig.suptitle('Customer Retention & Churn Analysis Dashboard',
             fontsize=22, fontweight='bold', y=0.98)

# KPI row
kpi_data = [
    ('Total Customers', f'{total_customers:,}', '#1f77b4'),
    ('Churn Rate', f'{churn_rate:.1f}%', '#d62728'),
    ('Retention Rate', f'{retention_rate:.1f}%', '#2ca02c'),
    ('Avg CLV', f'${avg_clv:.0f}', '#9467bd'),
]
for i, (label, value, color) in enumerate(kpi_data):
    ax = fig.add_subplot(gs[0, i])
    ax.text(0.5, 0.65, value, ha='center', va='center', fontsize=26, fontweight='bold', color=color)
    ax.text(0.5, 0.25, label, ha='center', va='center', fontsize=12, color='#444')
    ax.set_xticks([]); ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_edgecolor(color); spine.set_linewidth(2)

# Churn vs retained pie
ax1 = fig.add_subplot(gs[1, 0])
ax1.pie([retained, churned], labels=['Retained', 'Churned'], autopct='%1.1f%%',
        colors=['#2ca02c', '#d62728'], startangle=90, textprops={'fontsize': 11},
        wedgeprops={'width': 0.5, 'edgecolor': 'white'})
ax1.set_title('Customer Status', fontsize=13)

# Churn by contract
ax2 = fig.add_subplot(gs[1, 1])
colors_c = ['#d62728', '#ff7f0e', '#2ca02c']
bars = ax2.bar(churn_by_contract['Contract'], churn_by_contract['Churn_Rate'], color=colors_c)
ax2.set_title('Churn Rate by Contract Type', fontsize=13)
ax2.set_ylabel('Churn Rate (%)')
for bar, val in zip(bars, churn_by_contract['Churn_Rate']):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, f'{val:.1f}%',
             ha='center', fontsize=10, fontweight='bold')

# Churn by plan
ax3 = fig.add_subplot(gs[1, 2])
plan_order = ['Basic', 'Standard', 'Premium', 'Enterprise']
churn_by_plan_sorted = churn_by_plan.set_index('Plan').loc[plan_order].reset_index()
colors_p = sns.color_palette("RdYlGn_r", len(plan_order))
bars = ax3.bar(churn_by_plan_sorted['Plan'], churn_by_plan_sorted['Churn_Rate'], color=colors_p)
ax3.set_title('Churn Rate by Plan', fontsize=13)
ax3.set_ylabel('Churn Rate (%)')
for bar, val in zip(bars, churn_by_plan_sorted['Churn_Rate']):
    ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, f'{val:.1f}%',
             ha='center', fontsize=10, fontweight='bold')

# Churn by tenure
ax4 = fig.add_subplot(gs[1, 3])
colors_t = sns.color_palette("RdYlGn", len(churn_by_tenure))
bars = ax4.bar(churn_by_tenure['Tenure_Bucket'].astype(str), churn_by_tenure['Churn_Rate'], color=colors_t)
ax4.set_title('Churn Rate by Tenure', fontsize=13)
ax4.set_ylabel('Churn Rate (%)')
for bar, val in zip(bars, churn_by_tenure['Churn_Rate']):
    ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, f'{val:.1f}%',
             ha='center', fontsize=10, fontweight='bold')

# Cohort heatmap
ax5 = fig.add_subplot(gs[2, :3])
sns.heatmap(cohort_pivot, annot=True, fmt='.0f', cmap='RdYlGn', vmin=0, vmax=100,
            ax=ax5, cbar_kws={'label': 'Retention %'}, annot_kws={'size': 8})
ax5.set_title('Cohort Retention Heatmap (% retained N months after signup)', fontsize=13)
ax5.set_xlabel('Months Since Signup')
ax5.set_ylabel('Signup Cohort')

# Support calls vs churn
ax6 = fig.add_subplot(gs[2, 3])
ax6.plot(churn_by_support['Support_Calls'], churn_by_support['Churn_Rate'],
         marker='o', linewidth=2.5, color='#d62728', markersize=8)
ax6.fill_between(churn_by_support['Support_Calls'], churn_by_support['Churn_Rate'], alpha=0.2, color='#d62728')
ax6.set_title('Churn Rate vs Support Calls', fontsize=13)
ax6.set_xlabel('Number of Support Calls')
ax6.set_ylabel('Churn Rate (%)')
ax6.grid(alpha=0.3)

# Churn by payment
ax7 = fig.add_subplot(gs[3, 0])
colors_pm = sns.color_palette("Set2", len(churn_by_payment))
ax7.barh(churn_by_payment['Payment_Method'], churn_by_payment['Churn_Rate'], color=colors_pm)
ax7.set_title('Churn by Payment Method', fontsize=13)
ax7.set_xlabel('Churn Rate (%)')

# Churn by country
ax8 = fig.add_subplot(gs[3, 1])
colors_co = sns.color_palette("rocket_r", len(churn_by_country))
ax8.barh(churn_by_country['Country'], churn_by_country['Churn_Rate'], color=colors_co)
ax8.set_title('Churn Rate by Country', fontsize=13)
ax8.set_xlabel('Churn Rate (%)')
ax8.invert_yaxis()

# Churn by age
ax9 = fig.add_subplot(gs[3, 2])
colors_a = sns.color_palette("crest", len(churn_by_age))
bars = ax9.bar(churn_by_age['Age_Group'].astype(str), churn_by_age['Churn_Rate'], color=colors_a)
ax9.set_title('Churn Rate by Age Group', fontsize=13)
ax9.set_ylabel('Churn Rate (%)')
for bar, val in zip(bars, churn_by_age['Churn_Rate']):
    ax9.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, f'{val:.1f}%',
             ha='center', fontsize=9, fontweight='bold')

# Usage hours: churned vs retained
ax10 = fig.add_subplot(gs[3, 3])
data_box = [df[df['Churned']==0]['Avg_Monthly_Usage_Hrs'], df[df['Churned']==1]['Avg_Monthly_Usage_Hrs']]
bp = ax10.boxplot(data_box, labels=['Retained', 'Churned'], patch_artist=True)
for patch, color in zip(bp['boxes'], ['#2ca02c', '#d62728']):
    patch.set_facecolor(color); patch.set_alpha(0.7)
ax10.set_title('Usage Hours: Retained vs Churned', fontsize=13)
ax10.set_ylabel('Avg Monthly Hours')

plt.savefig('/home/claude/FUTURE_DS_02/dashboards/churn_dashboard.png', dpi=130, bbox_inches='tight', facecolor='white')
plt.close()

# Save aggregations
churn_by_contract.to_csv('/home/claude/FUTURE_DS_02/data/churn_by_contract.csv', index=False)
churn_by_plan.to_csv('/home/claude/FUTURE_DS_02/data/churn_by_plan.csv', index=False)
cohort_pivot.to_csv('/home/claude/FUTURE_DS_02/data/cohort_retention.csv')

print("\n✓ Churn dashboard saved")
print("✓ Aggregations exported")
