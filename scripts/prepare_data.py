from pathlib import Path
import sqlite3
import pandas as pd

# =====================================================
# Paths
# =====================================================

RAW_FILE = Path("data/raw/cs-training.csv")
PROCESSED_DIR = Path("data/processed")
PROCESSED_FILE = PROCESSED_DIR / "loan_portfolio_clean.csv"
DATABASE_FILE = Path("data/loan_portfolio.db")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# =====================================================
# Read Dataset
# =====================================================

df = pd.read_csv(RAW_FILE)

print("=" * 100)
print("LOAN PORTFOLIO ETL")
print("=" * 100)

# =====================================================
# Drop Unnecessary Column
# =====================================================

if "Unnamed: 0" in df.columns:
    df = df.drop(columns=["Unnamed: 0"])

# =====================================================
# Rename Columns
# =====================================================

df = df.rename(columns={
    "SeriousDlqin2yrs": "loan_default",
    "RevolvingUtilizationOfUnsecuredLines": "credit_utilization",
    "age": "age",
    "NumberOfTime30-59DaysPastDueNotWorse": "late_30_59",
    "DebtRatio": "debt_ratio",
    "MonthlyIncome": "monthly_income",
    "NumberOfOpenCreditLinesAndLoans": "open_credit_lines",
    "NumberOfTimes90DaysLate": "late_90_days",
    "NumberRealEstateLoansOrLines": "real_estate_loans",
    "NumberOfTime60-89DaysPastDueNotWorse": "late_60_89",
    "NumberOfDependents": "dependents"
})

# =====================================================
# Missing Value Treatment
# =====================================================

df["monthly_income"] = df["monthly_income"].fillna(
    df["monthly_income"].median()
)

df["dependents"] = df["dependents"].fillna(
    df["dependents"].median()
)

# =====================================================
# Convert Data Types
# =====================================================

df["loan_default"] = df["loan_default"].astype(int)
df["age"] = df["age"].astype(int)
df["open_credit_lines"] = df["open_credit_lines"].astype(int)
df["real_estate_loans"] = df["real_estate_loans"].astype(int)

df["dependents"] = df["dependents"].astype(int)

# =====================================================
# Derived Columns
# =====================================================

df["high_risk"] = (
    (df["loan_default"] == 1)
).astype(int)

df["total_late_payments"] = (
    df["late_30_59"] +
    df["late_60_89"] +
    df["late_90_days"]
)

# =====================================================
# Save Clean Dataset
# =====================================================

df.to_csv(
    PROCESSED_FILE,
    index=False
)

# =====================================================
# SQLite Database
# =====================================================

conn = sqlite3.connect(DATABASE_FILE)

df.to_sql(
    "loan_portfolio",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

# =====================================================
# Summary
# =====================================================

print("\nDataset Summary")
print("-" * 40)

print(f"Rows                 : {len(df):,}")
print(f"Columns              : {len(df.columns)}")
print(f"Loan Defaults             : {df['loan_default'].sum():,}")
print(f"Unique Customers     : {len(df):,}")

print("\nMissing Values")
print("-" * 40)
print(df.isnull().sum())

print("\nFiles Created")
print("-" * 40)

print(PROCESSED_FILE)
print(DATABASE_FILE)

print("\nETL Completed Successfully.")