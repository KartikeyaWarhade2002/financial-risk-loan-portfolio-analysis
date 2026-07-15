import sqlite3
import pandas as pd

# =====================================================
# Database Connection
# =====================================================

DATABASE = "data/loan_portfolio.db"

conn = sqlite3.connect(DATABASE)

print("=" * 100)
print("FINANCIAL RISK & LOAN PORTFOLIO ANALYSIS")
print("=" * 100)

# =====================================================
# Query 1
# Overall Portfolio KPIs
# =====================================================

query_1 = """
SELECT
    COUNT(*) AS total_customers,
    SUM(loan_default) AS defaulters,
    ROUND(100.0 * SUM(loan_default) / COUNT(*), 2) AS default_rate,
    ROUND(AVG(monthly_income), 2) AS average_income
FROM loan_portfolio;
"""

df = pd.read_sql_query(query_1, conn)

print("\nOVERALL PORTFOLIO")
print("-" * 80)
print(df)

# =====================================================
# Query 2
# Default Rate by Income Group
# =====================================================

query_2 = """
SELECT
    CASE
        WHEN monthly_income < 3000 THEN 'Below 3K'
        WHEN monthly_income < 6000 THEN '3K-6K'
        WHEN monthly_income < 10000 THEN '6K-10K'
        ELSE 'Above 10K'
    END AS income_group,

    COUNT(*) AS customers,
    SUM(loan_default) AS defaulters,

    ROUND(
        100.0 * SUM(loan_default) / COUNT(*),
        2
    ) AS default_rate

FROM loan_portfolio

GROUP BY income_group

ORDER BY default_rate DESC;
"""

df = pd.read_sql_query(query_2, conn)

print("\nDEFAULT RATE BY INCOME")
print("-" * 80)
print(df)

# =====================================================
# Query 3
# Default Rate by Age Group
# =====================================================

query_3 = """
SELECT

    CASE
        WHEN age < 30 THEN 'Below 30'
        WHEN age < 45 THEN '30-44'
        WHEN age < 60 THEN '45-59'
        ELSE '60+'
    END AS age_group,

    COUNT(*) AS customers,

    SUM(loan_default) AS defaulters,

    ROUND(
        100.0 * SUM(loan_default) / COUNT(*),
        2
    ) AS default_rate

FROM loan_portfolio

GROUP BY age_group

ORDER BY default_rate DESC;
"""

df = pd.read_sql_query(query_3, conn)

print("\nDEFAULT RATE BY AGE")
print("-" * 80)
print(df)

# =====================================================
# Query 4
# Credit Utilization Risk
# =====================================================

query_4 = """
SELECT

    CASE
        WHEN credit_utilization < 0.30 THEN 'Low'
        WHEN credit_utilization < 0.70 THEN 'Medium'
        ELSE 'High'
    END AS utilization,

    COUNT(*) AS customers,

    SUM(loan_default) AS defaulters,

    ROUND(
        100.0 * SUM(loan_default) / COUNT(*),
        2
    ) AS default_rate

FROM loan_portfolio

GROUP BY utilization

ORDER BY default_rate DESC;
"""

df = pd.read_sql_query(query_4, conn)

print("\nCREDIT UTILIZATION")
print("-" * 80)
print(df)

# =====================================================
# Query 5
# Debt Ratio Risk
# =====================================================

query_5 = """
SELECT

    CASE
        WHEN debt_ratio < 0.30 THEN 'Low'
        WHEN debt_ratio < 0.60 THEN 'Medium'
        ELSE 'High'
    END AS debt_group,

    COUNT(*) AS customers,

    SUM(loan_default) AS defaulters,

    ROUND(
        100.0 * SUM(loan_default) / COUNT(*),
        2
    ) AS default_rate

FROM loan_portfolio

GROUP BY debt_group

ORDER BY default_rate DESC;
"""

df = pd.read_sql_query(query_5, conn)

print("\nDEBT RATIO RISK")
print("-" * 80)
print(df)

# =====================================================
# Query 6
# Late Payment Analysis
# =====================================================

query_6 = """
SELECT

    CASE
        WHEN total_late_payments = 0 THEN 'No Late Payments'
        WHEN total_late_payments <= 2 THEN '1-2 Late Payments'
        WHEN total_late_payments <= 5 THEN '3-5 Late Payments'
        ELSE '6+ Late Payments'
    END AS payment_history,

    COUNT(*) AS customers,

    SUM(loan_default) AS defaulters,

    ROUND(
        100.0 * SUM(loan_default) / COUNT(*),
        2
    ) AS default_rate

FROM loan_portfolio

GROUP BY payment_history

ORDER BY default_rate DESC;
"""

df = pd.read_sql_query(query_6, conn)

print("\nPAYMENT HISTORY")
print("-" * 80)
print(df)

# =====================================================
# Query 7
# Open Credit Lines
# =====================================================

query_7 = """
SELECT

    open_credit_lines,

    COUNT(*) AS customers,

    SUM(loan_default) AS defaulters,

    ROUND(
        100.0 * SUM(loan_default) / COUNT(*),
        2
    ) AS default_rate

FROM loan_portfolio

GROUP BY open_credit_lines

HAVING COUNT(*) >= 500

ORDER BY default_rate DESC;
"""

df = pd.read_sql_query(query_7, conn)

print("\nOPEN CREDIT LINES")
print("-" * 80)
print(df)

# =====================================================
# Query 8
# Real Estate Loans
# =====================================================

query_8 = """
SELECT

    real_estate_loans,

    COUNT(*) AS customers,

    SUM(loan_default) AS defaulters,

    ROUND(
        100.0 * SUM(loan_default) / COUNT(*),
        2
    ) AS default_rate

FROM loan_portfolio

GROUP BY real_estate_loans

HAVING COUNT(*) >= 100

ORDER BY default_rate DESC;
"""

df = pd.read_sql_query(query_8, conn)

print("\nREAL ESTATE LOANS")
print("-" * 80)
print(df)

print("\nAnalysis Complete.")

conn.close()