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
