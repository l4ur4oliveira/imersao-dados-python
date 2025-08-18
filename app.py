import streamlit as st
import pandas as pd
import plotly.express as px

# --- Page configs ---
# Set page title, icon and layout width
st.set_page_config(
    page_title="Dashboard - Salary in Data Science",
    page_icon="📊",
    layout="wide",
)

# --- Reading data ---
# Course ref: https://raw.githubusercontent.com/vqrca/dashboard_salarios_dados/refs/heads/main/dados-imersao-final.csv
df = pd.read_csv("df_clean_final.csv")

# --- Sidebar ---
# Set fiters by year, seniority, work contract and company size
st.sidebar.header("🔍 Filters")

available_years = sorted(df['year'].unique())
selected_years = st.sidebar.multiselect("Year", available_years, default=available_years)

available_seniority = sorted(df['seniority'].unique())
selected_seniority = st.sidebar.multiselect("Seniority", available_seniority, default=available_seniority)

available_contract = sorted(df['contract'].unique())
selected_contract = st.sidebar.multiselect("Contract Type", available_contract, default=available_contract)

available_company_sizes = sorted(df['company_size'].unique())
selected_company_sizes = st.sidebar.multiselect("Company Size", available_company_sizes, default=available_company_sizes)

# --- DataFrame filter based on sidebar options ---
df_filtered = df[
    (df['year'].isin(selected_years)) &
    (df['seniority'].isin(selected_seniority)) &
    (df['contract'].isin(selected_contract)) &
    (df['company_size'].isin(selected_company_sizes))
]

# --- Conteúdo Principal ---
st.title("🎲 Dashboard - Salary in Data Science")
st.markdown("Explore salary data in Data Science field over recent years. Use the filters on the left to refine your analysis.")

# --- Métricas Principais (KPIs) ---
st.subheader("General (Annual salary in USD)")

if not df_filtered.empty:
    salario_mean = df_filtered['usd'].mean()
    salario_max = df_filtered['usd'].max()
    total_records = df_filtered.shape[0]
    job_most_frequent = df_filtered["job"].mode()[0]
else:
    salario_mean, salario_max, total_records, job_most_frequent = 0, 0, 0, ""

col1, col2, col3, col4 = st.columns(4)
col1.metric("Mean salary", f"${salario_mean:,.0f}")
col2.metric("Max salary", f"${salario_max:,.0f}")
col3.metric("Total records", f"{total_records:,}")
col4.metric("Most frequent", job_most_frequent)

st.markdown("---")
