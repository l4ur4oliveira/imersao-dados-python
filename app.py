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

# --- Main content ---
st.title("🎲 Dashboard - Salary in Data Science")
st.markdown("Explore salary data in Data Science field over recent years. Use the filters on the left to refine your analysis.")

# --- Main KPIs ---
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

# --- Plotly - Visual Analysis ---
st.subheader("Visual Analysis")

col_graf1, col_graf2 = st.columns(2)

with col_graf1:
    if not df_filtered.empty:
        top_jobs = df_filtered.groupby('job')['usd'].mean().nlargest(10).sort_values(ascending=True).reset_index()
        graphic_jobs = px.bar(
            top_jobs,
            x='usd',
            y='job',
            orientation='h',
            title="Top 10 jobs by average salary",
            labels={'usd': 'Annual average salary (USD)', 'job': ''}
        )
        graphic_jobs.update_layout(title_x=0.1, yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(graphic_jobs, use_container_width=True)
    else:
        st.warning("No data.")

with col_graf2:
    if not df_filtered.empty:
        graphic_hist = px.histogram(
            df_filtered,
            x='usd',
            nbins=30,
            title="Annual salary distribution",
            labels={'usd': 'Salary (USD)', 'count': ''}
        )
        graphic_hist.update_layout(title_x=0.1)
        st.plotly_chart(graphic_hist, use_container_width=True)
    else:
        st.warning("No data.")

col_graf3, col_graf4 = st.columns(2)

with col_graf3:
    if not df_filtered.empty:
        remote_count = df_filtered['remote'].value_counts().reset_index()
        remote_count.columns = ['job_type', 'count']
        graphic_remote = px.pie(
            remote_count,
            names='job_type',
            values='count',
            title='Proportion of types of work',
            hole=0.5
        )
        graphic_remote.update_traces(textinfo='percent+label')
        graphic_remote.update_layout(title_x=0.1)
        st.plotly_chart(graphic_remote, use_container_width=True)
    else:
        st.warning("No data.")

with col_graf4:
    if not df_filtered.empty:
        df_ds = df_filtered[df_filtered['job'] == 'Data Scientist']
        mean_ds_country = df_ds.groupby('residence_iso3')['usd'].mean().reset_index()
        graphic_country = px.choropleth(mean_ds_country,
            locations='residence_iso3',
            color='usd',
            color_continuous_scale='rdylgn',
            title='Average salary for a Data Scientist by country',
            labels={'usd': 'Average salary (USD)', 'residence_iso3': 'Country'})
        graphic_country.update_layout(title_x=0.1)
        st.plotly_chart(graphic_country, use_container_width=True)
    else:
        st.warning("No data.")

# --- Detailed data table ---
st.subheader("Detailed data table")
st.dataframe(df_filtered)
 