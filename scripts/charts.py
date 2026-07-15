from pathlib import Path

import pandas as pd
import plotly.express as px

# =====================================================
# Paths
# =====================================================

INPUT_FILE = Path("data/processed/loan_portfolio_clean.csv")
OUTPUT_DIR = Path("charts")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# =====================================================
# Read Dataset
# =====================================================

df = pd.read_csv(INPUT_FILE)

LAYOUT = dict(
    template="plotly_white",
    font=dict(size=16),
    title_x=0.5
)

# =====================================================
# Chart 1
# Default Distribution
# =====================================================

default_df = (
    df["loan_default"]
    .value_counts()
    .rename_axis("Loan Status")
    .reset_index(name="Customers")
)

default_df["Loan Status"] = default_df["Loan Status"].map({
    0: "Non-Default",
    1: "Default"
})

fig = px.pie(
    default_df,
    names="Loan Status",
    values="Customers",
    title="Loan Default Distribution"
)

fig.update_layout(**LAYOUT)

fig.write_image(
    OUTPUT_DIR / "01_default_distribution.png",
    width=1400,
    height=800
)

# =====================================================
# Chart 2
# Income Groups
# =====================================================

df["Income Group"] = pd.cut(
    df["monthly_income"],
    bins=[0,3000,6000,10000,1000000],
    labels=[
        "Below 3K",
        "3K-6K",
        "6K-10K",
        "Above 10K"
    ]
)

income = (
    df.groupby("Income Group", observed=True)
      .agg(
          Customers=("loan_default","count"),
          Defaulters=("loan_default","sum")
      )
      .reset_index()
)

income["Default Rate"] = (
    income["Defaulters"] /
    income["Customers"] * 100
).round(2)

fig = px.bar(
    income,
    x="Income Group",
    y="Default Rate",
    color="Income Group",
    text="Default Rate",
    title="Default Rate by Income Group"
)

fig.update_layout(**LAYOUT)

fig.write_image(
    OUTPUT_DIR / "02_income_default.png",
    width=1400,
    height=800
)

# =====================================================
# Chart 3
# Age Groups
# =====================================================

df["Age Group"] = pd.cut(
    df["age"],
    bins=[20,30,45,60,120],
    labels=[
        "Below 30",
        "30-44",
        "45-59",
        "60+"
    ]
)

age = (
    df.groupby("Age Group", observed=True)
      .agg(
          Customers=("loan_default","count"),
          Defaulters=("loan_default","sum")
      )
      .reset_index()
)

age["Default Rate"] = (
    age["Defaulters"] /
    age["Customers"] * 100
).round(2)

fig = px.bar(
    age,
    x="Age Group",
    y="Default Rate",
    color="Age Group",
    text="Default Rate",
    title="Default Rate by Age Group"
)

fig.update_layout(**LAYOUT)

fig.write_image(
    OUTPUT_DIR / "03_age_default.png",
    width=1400,
    height=800
)

# =====================================================
# Chart 4
# Credit Utilization
# =====================================================

util = (
    df.assign(
        Utilization=pd.cut(
            df["credit_utilization"],
            bins=[-1,0.3,0.7,100000],
            labels=["Low","Medium","High"]
        )
    )
    .groupby("Utilization", observed=True)
    .agg(
        Customers=("loan_default","count"),
        Defaulters=("loan_default","sum")
    )
    .reset_index()
)

util["Default Rate"] = (
    util["Defaulters"] /
    util["Customers"] * 100
).round(2)

fig = px.bar(
    util,
    x="Utilization",
    y="Default Rate",
    color="Utilization",
    text="Default Rate",
    title="Default Rate by Credit Utilization"
)

fig.update_layout(**LAYOUT)

fig.write_image(
    OUTPUT_DIR / "04_credit_utilization.png",
    width=1400,
    height=800
)

# =====================================================
# Chart 5
# Debt Ratio
# =====================================================

debt = (
    df.assign(
        Debt=pd.cut(
            df["debt_ratio"],
            bins=[-1,0.3,0.6,100000],
            labels=["Low","Medium","High"]
        )
    )
    .groupby("Debt", observed=True)
    .agg(
        Customers=("loan_default","count"),
        Defaulters=("loan_default","sum")
    )
    .reset_index()
)

debt["Default Rate"] = (
    debt["Defaulters"] /
    debt["Customers"] * 100
).round(2)

fig = px.bar(
    debt,
    x="Debt",
    y="Default Rate",
    color="Debt",
    text="Default Rate",
    title="Default Rate by Debt Ratio"
)

fig.update_layout(**LAYOUT)

fig.write_image(
    OUTPUT_DIR / "05_debt_ratio.png",
    width=1400,
    height=800
)

# =====================================================
# Chart 6
# Payment History
# =====================================================

history = (
    df.assign(
        History=pd.cut(
            df["total_late_payments"],
            bins=[-1,0,2,5,1000],
            labels=[
                "No Late",
                "1-2",
                "3-5",
                "6+"
            ]
        )
    )
    .groupby("History", observed=True)
    .agg(
        Customers=("loan_default","count"),
        Defaulters=("loan_default","sum")
    )
    .reset_index()
)

history["Default Rate"] = (
    history["Defaulters"] /
    history["Customers"] * 100
).round(2)

fig = px.bar(
    history,
    x="History",
    y="Default Rate",
    color="History",
    text="Default Rate",
    title="Default Rate by Payment History"
)

fig.update_layout(**LAYOUT)

fig.write_image(
    OUTPUT_DIR / "06_payment_history.png",
    width=1400,
    height=800
)

print("=" * 70)
print("PLOTLY CHARTS CREATED SUCCESSFULLY")
print("=" * 70)

for file in sorted(OUTPUT_DIR.glob("*.png")):
    print(file.name)