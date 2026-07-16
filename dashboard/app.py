"""
Financial Risk & Loan Portfolio Analytics Dashboard
Built with Streamlit
"""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# =====================================================
# Page Configuration
# =====================================================

st.set_page_config(
    page_title="Financial Risk & Loan Portfolio Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =====================================================
# Paths
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "loan_portfolio_clean.csv"
)

# =====================================================
# Load Data
# =====================================================

@st.cache_data(show_spinner="Loading dataset...")
def load_data(path: Path):

    return pd.read_csv(path)


if not DATA_FILE.exists():

    st.error(
        f"""
Dataset not found.

Expected location:

{DATA_FILE}

Please ensure loan_portfolio_clean.csv exists inside:

data/processed/
"""
    )

    st.stop()

df = load_data(DATA_FILE)

# =====================================================
# Sidebar
# =====================================================

st.sidebar.title("🔎 Dashboard Filters")

selected_risk = st.sidebar.multiselect(
    "High Risk",
    sorted(df["high_risk"].unique()),
    default=sorted(df["high_risk"].unique()),
)

selected_default = st.sidebar.multiselect(
    "Loan Default",
    sorted(df["loan_default"].unique()),
    default=sorted(df["loan_default"].unique()),
)

selected_estate = st.sidebar.multiselect(
    "Real Estate Loans",
    sorted(df["real_estate_loans"].unique()),
    default=sorted(df["real_estate_loans"].unique()),
)

age_range = st.sidebar.slider(
    "Age",
    int(df["age"].min()),
    int(df["age"].max()),
    (
        int(df["age"].min()),
        int(df["age"].max()),
    ),
)

income_range = st.sidebar.slider(
    "Monthly Income",
    int(df["monthly_income"].min()),
    int(df["monthly_income"].max()),
    (
        int(df["monthly_income"].min()),
        int(df["monthly_income"].max()),
    ),
)

df = df[
    (df["high_risk"].isin(selected_risk))
    &
    (df["loan_default"].isin(selected_default))
    &
    (df["real_estate_loans"].isin(selected_estate))
    &
    (df["age"].between(age_range[0], age_range[1]))
    &
    (
        df["monthly_income"].between(
            income_range[0],
            income_range[1],
        )
    )
]

if df.empty:
    st.warning(
        "No records match the selected filters."
    )
    st.stop()

# =====================================================
# KPI Calculations
# =====================================================

total_customers = len(df)

total_defaulters = df["loan_default"].sum()

default_rate = (
    total_defaulters /
    total_customers * 100
    if total_customers > 0
    else 0
)

high_risk_customers = df["high_risk"].sum()

high_risk_rate = (
    high_risk_customers /
    total_customers * 100
    if total_customers > 0
    else 0
)

average_income = df["monthly_income"].mean()

average_credit_utilization = (
    df["credit_utilization"].mean()
)

average_debt_ratio = (
    df["debt_ratio"].mean()
)

# =====================================================
# Dashboard Header
# =====================================================

st.title("🏦 Financial Risk & Loan Portfolio Analytics")

st.caption(
    "Interactive Credit Risk Dashboard built using Python, Pandas, Plotly and Streamlit"
)

# =====================================================
# KPI Cards
# =====================================================

k1, k2, k3 = st.columns(3)

k4, k5, k6 = st.columns(3)

k1.metric(
    "Total Customers",
    f"{total_customers:,}"
)

k2.metric(
    "Loan Defaults",
    f"{total_defaulters:,}"
)

k3.metric(
    "Default Rate",
    f"{default_rate:.2f}%"
)

k4.metric(
    "High Risk Customers",
    f"{high_risk_customers:,}"
)

k5.metric(
    "Average Monthly Income",
    f"${average_income:,.0f}"
)

k6.metric(
    "Average Credit Utilization",
    f"{average_credit_utilization:.2f}"
)

st.divider()

# =====================================================
# Dashboard Tabs
# =====================================================

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
    [
        "🏦 Executive Overview",
        "👥 Customer Risk",
        "💳 Credit Risk",
        "📈 Payment Behaviour",
        "🏠 Portfolio Exposure",
        "📄 Raw Data",
    ]
)

# =====================================================
# Executive Overview
# =====================================================

with tab1:

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Loan Portfolio Overview")

        portfolio = pd.DataFrame({
            "Category": [
                "Performing Loans",
                "Defaulted Loans"
            ],
            "Customers": [
                total_customers - total_defaulters,
                total_defaulters
            ]
        })

        fig = px.pie(
            portfolio,
            names="Category",
            values="Customers",
            hole=0.45,
            title="Loan Portfolio Composition"
        )

        fig.update_layout(
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader("High Risk Distribution")

        risk = (
            df.groupby("high_risk")
            .size()
            .reset_index(name="Customers")
        )

        risk["high_risk"] = risk["high_risk"].map({
            0: "Low Risk",
            1: "High Risk"
        })

        fig = px.bar(
            risk,
            x="high_risk",
            y="Customers",
            color="high_risk",
            title="Customer Risk Distribution"
        )

        fig.update_layout(
            template="plotly_white",
            showlegend=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("Default Rate by Age Group")

    age_df = df.copy()

    age_df["Age Group"] = pd.cut(
        age_df["age"],
        bins=[20,30,40,50,60,70,120],
        labels=[
            "20-30",
            "31-40",
            "41-50",
            "51-60",
            "61-70",
            "70+"
        ]
    )

    age_summary = (
        age_df.groupby("Age Group")
        .agg(
            Customers=("loan_default","count"),
            Defaults=("loan_default","sum")
        )
        .reset_index()
    )

    age_summary["Default Rate"] = (
        age_summary["Defaults"]
        /
        age_summary["Customers"]
        *100
    )

    fig = px.bar(
        age_summary,
        x="Age Group",
        y="Default Rate",
        color="Age Group",
        title="Default Rate by Age Group"
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Default Rate by Income Group")

    income_df = df.copy()

    income_df["Income Group"] = pd.qcut(
    income_df["monthly_income"],
    q=5,
    duplicates="drop"
    )

    income_summary = (
        income_df.groupby("Income Group")
        .agg(
            Customers=("loan_default","count"),
            Defaults=("loan_default","sum")
        )
        .reset_index()
    )

    income_summary["Default Rate"] = (
        income_summary["Defaults"]
        /
        income_summary["Customers"]
        *100
    )

    fig = px.bar(
    income_summary,
    x=income_summary["Income Group"].astype(str),
    y="Default Rate",
    color=income_summary["Income Group"].astype(str),
    title="Default Rate by Income Group"
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================================
# Customer Risk
# =====================================================

with tab2:

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Customer Distribution by Risk")

        risk_customers = (
            df.groupby("high_risk")
            .size()
            .reset_index(name="Customers")
        )

        risk_customers["high_risk"] = risk_customers[
            "high_risk"
        ].map({
            0: "Low Risk",
            1: "High Risk"
        })

        fig = px.bar(
            risk_customers,
            x="high_risk",
            y="Customers",
            color="high_risk",
            title="Customers by Risk Level"
        )

        fig.update_layout(
            template="plotly_white",
            showlegend=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader("Average Monthly Income")

        income = (
            df.groupby("high_risk")
            .agg(
                Income=("monthly_income", "mean")
            )
            .reset_index()
        )

        income["high_risk"] = income[
            "high_risk"
        ].map({
            0: "Low Risk",
            1: "High Risk"
        })

        fig = px.bar(
            income,
            x="high_risk",
            y="Income",
            color="high_risk",
            title="Average Income by Risk"
        )

        fig.update_layout(
            template="plotly_white",
            showlegend=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("Age Distribution")

    fig = px.histogram(
        df,
        x="age",
        nbins=25,
        color="loan_default",
        title="Age Distribution by Loan Default",
        labels={
            "loan_default": "Loan Default"
        }
    )

    fig.update_layout(
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================================
# Credit Risk
# =====================================================

with tab3:

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Credit Utilization")

        fig = px.histogram(
            df,
            x="credit_utilization",
            nbins=30,
            color="loan_default",
            title="Credit Utilization Distribution"
        )

        fig.update_layout(
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader("Debt Ratio")

        fig = px.histogram(
            df,
            x="debt_ratio",
            nbins=30,
            color="loan_default",
            title="Debt Ratio Distribution"
        )

        fig.update_layout(
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("Credit Utilization vs Debt Ratio")

    sample = df.copy()

    if len(sample) > 5000:
        sample = sample.sample(
            5000,
            random_state=42
        )

    fig = px.scatter(
        sample,
        x="credit_utilization",
        y="debt_ratio",
        color="loan_default",
        opacity=0.6,
        title="Credit Utilization vs Debt Ratio"
    )

    fig.update_layout(
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Average Open Credit Lines")

    credit_lines = (
        df.groupby("loan_default")
        .agg(
            Open_Credit_Lines=("open_credit_lines", "mean")
        )
        .reset_index()
    )

    credit_lines["loan_default"] = credit_lines[
        "loan_default"
    ].map({
        0: "No Default",
        1: "Default"
    })

    fig = px.bar(
        credit_lines,
        x="loan_default",
        y="Open_Credit_Lines",
        color="loan_default",
        title="Average Open Credit Lines"
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================================
# Payment Behaviour
# =====================================================

with tab4:

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Late Payment Distribution")

        late = pd.DataFrame({
            "Category": [
                "30-59 Days",
                "60-89 Days",
                "90+ Days"
            ],
            "Late Payments": [
                df["late_30_59"].sum(),
                df["late_60_89"].sum(),
                df["late_90_days"].sum()
            ]
        })

        fig = px.bar(
            late,
            x="Category",
            y="Late Payments",
            color="Category",
            title="Late Payment Frequency"
        )

        fig.update_layout(
            template="plotly_white",
            showlegend=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader("Average Late Payments")

        payment = (
            df.groupby("loan_default")
            .agg(
                Late_Payments=("total_late_payments", "mean")
            )
            .reset_index()
        )

        payment["loan_default"] = payment[
            "loan_default"
        ].map({
            0: "No Default",
            1: "Default"
        })

        fig = px.bar(
            payment,
            x="loan_default",
            y="Late_Payments",
            color="loan_default",
            title="Average Late Payments"
        )

        fig.update_layout(
            template="plotly_white",
            showlegend=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("Late Payments vs Loan Default")

    fig = px.box(
        df,
        x="loan_default",
        y="total_late_payments",
        color="loan_default",
        labels={
            "loan_default": "Loan Default",
            "total_late_payments": "Total Late Payments"
        }
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================================
# Portfolio Exposure
# =====================================================

with tab5:

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Real Estate Loans")

        estate = (
            df.groupby("real_estate_loans")
            .size()
            .reset_index(name="Customers")
        )

        fig = px.bar(
            estate,
            x="real_estate_loans",
            y="Customers",
            color="real_estate_loans",
            title="Customers by Real Estate Loans"
        )

        fig.update_layout(
            template="plotly_white",
            showlegend=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader("Dependents")

        dep = (
            df.groupby("dependents")
            .size()
            .reset_index(name="Customers")
        )

        fig = px.bar(
            dep,
            x="dependents",
            y="Customers",
            color="dependents",
            title="Customer Dependents"
        )

        fig.update_layout(
            template="plotly_white",
            showlegend=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("High Risk Portfolio")

    portfolio = (
        df.groupby("high_risk")
        .agg(
            Customers=("loan_default", "count")
        )
        .reset_index()
    )

    portfolio["high_risk"] = portfolio[
        "high_risk"
    ].map({
        0: "Low Risk",
        1: "High Risk"
    })

    fig = px.pie(
        portfolio,
        names="high_risk",
        values="Customers",
        hole=0.45,
        title="High Risk Portfolio"
    )

    fig.update_layout(
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================================
# Raw Data
# =====================================================

with tab6:

    st.subheader("Filtered Dataset")

    st.dataframe(
        df,
        use_container_width=True,
        height=550
    )

    st.caption(
        f"{len(df):,} records displayed."
    )

    @st.cache_data
    def convert_csv(dataframe):
        return dataframe.to_csv(
            index=False
        ).encode("utf-8")

    csv = convert_csv(df)

    st.download_button(
        "⬇️ Download Filtered Data",
        data=csv,
        file_name="loan_portfolio_filtered.csv",
        mime="text/csv"
    )