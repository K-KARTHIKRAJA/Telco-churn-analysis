"""
Telco Customer Churn Analysis
Day 3 of #6Days6Skills6Creations
Clean data -> business KPIs -> segment analysis -> dashboard image + insights
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# ---------- 1. SETTINGS ----------
DATA_FILE = Path("data") / "Telco-Customer-Churn.csv"
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

# Flat colour palette (matches the Day 2 style)
BLUE = "#2F80ED"
RED = "#EB5757"
DARK = "#333333"

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["text.color"] = DARK
plt.rcParams["axes.labelcolor"] = DARK
plt.rcParams["xtick.color"] = DARK
plt.rcParams["ytick.color"] = DARK

# ---------- 2. LOAD DATA ----------
df = pd.read_csv(DATA_FILE)
df.columns = df.columns.str.strip()
print(f"Loaded {df.shape[0]} rows and {df.shape[1]} columns")

# ---------- 3. CLEAN DATA ----------
# TotalCharges is stored as text because a few rows contain a blank space.
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
blank_count = df["TotalCharges"].isna().sum()
print(f"Blank TotalCharges found: {blank_count}")

# These customers have tenure = 0 (brand new), so they have not been billed yet.
df["TotalCharges"] = df["TotalCharges"].fillna(0)

# Check duplicates
dup_count = df.duplicated(subset="customerID").sum()
print(f"Duplicate customers: {dup_count}")

# Helpful new columns
df["Churn_flag"] = (df["Churn"] == "Yes").astype(int)
df["SeniorCitizen"] = df["SeniorCitizen"].map({0: "No", 1: "Yes"})
df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=["0-12 mo", "13-24 mo", "25-48 mo", "49-72 mo"],
)

# ---------- 4. KPIs ----------
total_customers = len(df)
churned = int(df["Churn_flag"].sum())
churn_rate = churned / total_customers * 100
avg_monthly = df["MonthlyCharges"].mean()
monthly_revenue_lost = df.loc[df["Churn_flag"] == 1, "MonthlyCharges"].sum()

print("\n--- KPIs ---")
print(f"Customers:             {total_customers:,}")
print(f"Churned:               {churned:,} ({churn_rate:.1f}%)")
print(f"Avg monthly charge:    ${avg_monthly:.2f}")
print(f"Monthly revenue lost:  ${monthly_revenue_lost:,.0f}")


# ---------- 5. SEGMENT ANALYSIS ----------
def churn_by(column):
    """Churn rate (%) for each group in a column."""
    return (df.groupby(column, observed=True)["Churn_flag"].mean() * 100).round(1)


by_contract = churn_by("Contract")
by_tenure = churn_by("TenureGroup")
by_internet = churn_by("InternetService")
by_payment = churn_by("PaymentMethod").sort_values()
by_senior = churn_by("SeniorCitizen")

for name, series in [
    ("Contract", by_contract),
    ("Tenure", by_tenure),
    ("Internet service", by_internet),
    ("Payment method", by_payment),
    ("Senior citizen", by_senior),
]:
    print(f"\nChurn rate by {name}:")
    print(series.to_string())


# ---------- 6. DASHBOARD ----------
def style_axis(ax, title):
    ax.set_title(title, loc="left", fontweight="bold", fontsize=11)
    ax.spines[["top", "right"]].set_visible(False)


def bar_chart(ax, series, title, horizontal=False):
    colors = [RED if v == series.max() else BLUE for v in series.values]
    labels = series.index.astype(str)
    if horizontal:
        bars = ax.barh(labels, series.values, color=colors)
        ax.set_xlabel("Churn rate (%)")
    else:
        bars = ax.bar(labels, series.values, color=colors)
        ax.set_ylabel("Churn rate (%)")
    ax.bar_label(bars, fmt="%.1f%%", padding=3, fontsize=9)
    style_axis(ax, title)
    # Leave room so labels don't get cut off
    limit = series.max() * 1.2
    if horizontal:
        ax.set_xlim(0, limit)
    else:
        ax.set_ylim(0, limit)


fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle(
    f"Telco Customer Churn Dashboard  |  {total_customers:,} customers  |  "
    f"Churn rate {churn_rate:.1f}%  |  Monthly revenue lost ${monthly_revenue_lost:,.0f}",
    fontsize=15,
    fontweight="bold",
)

# Chart 1: overall churn (donut)
ax = axes[0, 0]
ax.pie(
    [total_customers - churned, churned],
    labels=["Stayed", "Churned"],
    colors=[BLUE, RED],
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops=dict(width=0.4, edgecolor="white"),
)
ax.set_title("Overall churn", loc="left", fontweight="bold", fontsize=11)

# Charts 2-5: churn rate by segment
bar_chart(axes[0, 1], by_contract, "Churn by contract type")
bar_chart(axes[0, 2], by_tenure, "Churn by customer tenure")
bar_chart(axes[1, 0], by_internet, "Churn by internet service")
bar_chart(axes[1, 1], by_payment, "Churn by payment method", horizontal=True)

# Chart 6: monthly charges, stayed vs churned
ax = axes[1, 2]
ax.hist(
    df.loc[df["Churn_flag"] == 0, "MonthlyCharges"],
    bins=30, alpha=0.7, color=BLUE, label="Stayed", density=True,
)
ax.hist(
    df.loc[df["Churn_flag"] == 1, "MonthlyCharges"],
    bins=30, alpha=0.7, color=RED, label="Churned", density=True,
)
ax.set_xlabel("Monthly charges ($)")
ax.set_ylabel("Share of customers")
ax.legend(frameon=False)
style_axis(ax, "Monthly charges: stayed vs churned")

fig.tight_layout(rect=[0, 0, 1, 0.95])
dashboard_path = OUTPUT_DIR / "churn_dashboard.png"
fig.savefig(dashboard_path, dpi=150, bbox_inches="tight")
print(f"\nDashboard saved to {dashboard_path}")

# ---------- 7. AUTO-GENERATED INSIGHTS ----------
insights = [
    f"1. Overall churn is {churn_rate:.1f}% ({churned:,} of {total_customers:,} customers), "
    f"costing about ${monthly_revenue_lost:,.0f} in monthly revenue.",
    f"2. {by_contract.idxmax()} contracts churn the most ({by_contract.max()}%), "
    f"versus {by_contract.min()}% for {by_contract.idxmin()} contracts.",
    f"3. Customers in their first year ({by_tenure.index[0]}) churn at {by_tenure.iloc[0]}%, "
    f"versus {by_tenure.iloc[-1]}% after four years.",
    f"4. {by_internet.idxmax()} internet users churn the most ({by_internet.max()}%).",
    f"5. {by_payment.idxmax()} users churn at {by_payment.max()}%, "
    f"the highest of any payment method.",
    f"6. Senior citizens churn at {by_senior['Yes']}% versus {by_senior['No']}% for others.",
]

print("\n--- KEY INSIGHTS ---")
for line in insights:
    print(line)

(OUTPUT_DIR / "insights.txt").write_text("\n".join(insights), encoding="utf-8")
print(f"Insights saved to {OUTPUT_DIR / 'insights.txt'}")

plt.show()