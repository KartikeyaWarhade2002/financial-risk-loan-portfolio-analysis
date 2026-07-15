import pandas as pd

print("=" * 60)
print("CREATING EXCEL DATASET")
print("=" * 60)

df = pd.read_csv("data/processed/loan_portfolio_powerbi.csv")

output = "excel/loan_portfolio_analysis.xlsx"

with pd.ExcelWriter(output, engine="openpyxl") as writer:
    df.to_excel(writer, index=False, sheet_name="Loan Portfolio")

print("\nExcel dataset created successfully.")
print(f"Rows    : {len(df):,}")
print(f"Columns : {len(df.columns)}")
print(f"Saved to: {output}")
print("=" * 60)