import pandas as pd

print("=" * 60)
print("PREPARING DATA FOR POWER BI")
print("=" * 60)

df = pd.read_csv("data/processed/loan_portfolio_clean.csv")

# -------------------------------
# Income Group
# -------------------------------

df["Income Group"] = pd.cut(
    df["monthly_income"],
    bins=[0, 3000, 6000, 10000, float("inf")],
    labels=["Below 3K", "3K-6K", "6K-10K", "Above 10K"]
)

# -------------------------------
# Age Group
# -------------------------------

df["Age Group"] = pd.cut(
    df["age"],
    bins=[0, 30, 45, 60, 150],
    labels=["Below 30", "30-44", "45-59", "60+"],
    right=False
)

# -------------------------------
# Credit Utilization Group
# -------------------------------

df["Credit Utilization Group"] = pd.cut(
    df["credit_utilization"],
    bins=[-1, 0.30, 0.70, float("inf")],
    labels=["Low", "Medium", "High"]
)

# -------------------------------
# Debt Ratio Group
# -------------------------------

df["Debt Ratio Group"] = pd.cut(
    df["debt_ratio"],
    bins=[-1, 0.30, 0.60, float("inf")],
    labels=["Low", "Medium", "High"]
)

# -------------------------------
# Payment History
# -------------------------------

def payment_group(x):
    if x == 0:
        return "No Late Payments"
    elif x <= 2:
        return "1-2 Late Payments"
    elif x <= 5:
        return "3-5 Late Payments"
    else:
        return "6+ Late Payments"

df["Payment History"] = df["total_late_payments"].apply(payment_group)

# -------------------------------
# Risk Label
# -------------------------------

df["Risk Label"] = df["loan_default"].map({
    0: "Non-Default",
    1: "Default"
})

# -------------------------------
# Save
# -------------------------------

output = "data/processed/loan_portfolio_powerbi.csv"
df.to_csv(output, index=False)

print("\nPOWER BI DATASET CREATED")
print("-" * 60)
print(df.shape)
print(output)