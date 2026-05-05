import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Set page config
st.set_page_config(
    page_title="Indonesia Salary Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_data
def load_data():
    """Load and clean the dataset."""
    df = pd.read_csv("dataset.csv")

    # Handle missing values: Fill NaN in 'salary' with the median salary
    if 'salary' in df.columns:
        df['salary'] = pd.to_numeric(df['salary'], errors='coerce')
        if df['salary'].isnull().any():
            median_salary = df['salary'].median()
            df['salary'] = df['salary'].fillna(median_salary)

    # Clean text columns
    if 'region' in df.columns:
        df['region'] = df['region'].astype(str).str.strip()
    if 'sector' in df.columns:
        df['sector'] = df['sector'].astype(str).str.strip()

    # Format columns: Ensure Year is integer
    df['year'] = pd.to_numeric(df['year'], errors='coerce').fillna(0).astype(int)

    return df

# Main app
def main():
    st.title("Indonesia Salary Data Analysis 🇮🇩")
    st.markdown("A professional dashboard analyzing average salary data by region and job sector in Indonesia.")

    # Load data
    try:
        df = load_data()
    except FileNotFoundError:
        st.error("Dataset 'dataset.csv' not found. Please ensure the file exists in the directory.")
        return

    # Sidebar Filters
    st.sidebar.header("Dashboard Filters")

    # Region filter
    regions = ["All"] + sorted(df['region'].unique().tolist())
    selected_region = st.sidebar.selectbox("Select Region", regions)

    # Year filter
    years = ["All"] + sorted(df['year'].unique().tolist())
    selected_year = st.sidebar.selectbox("Select Year", years)

    # Job Sector filter
    sectors = ["All"] + sorted(df['sector'].unique().tolist())
    selected_sector = st.sidebar.selectbox("Select Job Sector", sectors)

    # Apply filters
    filtered_df = df.copy()
    if selected_region != "All":
        filtered_df = filtered_df[filtered_df['region'] == selected_region]
    if selected_year != "All":
        filtered_df = filtered_df[filtered_df['year'] == selected_year]
    if selected_sector != "All":
        filtered_df = filtered_df[filtered_df['sector'] == selected_sector]

    # Display KPI Cards
    if not filtered_df.empty:
        avg_salary = filtered_df['salary'].mean()
        max_salary = filtered_df['salary'].max()
        min_salary = filtered_df['salary'].min()

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(label="Average Salary", value=f"Rp {avg_salary:,.0f}")
        with col2:
            st.metric(label="Highest Salary", value=f"Rp {max_salary:,.0f}")
        with col3:
            st.metric(label="Lowest Salary", value=f"Rp {min_salary:,.0f}")

        st.markdown("---")

        # Visualizations
        st.header("Visualizations")

        col_charts_1, col_charts_2 = st.columns(2)

        # Bar chart: Salary by Region
        with col_charts_1:
            st.subheader("Average Salary by Region")
            salary_by_region = filtered_df.groupby('region')['salary'].mean().reset_index()
            fig_region = px.bar(salary_by_region, x='region', y='salary',
                                title="Salary Comparison Across Regions",
                                labels={'salary': 'Average Salary (Rp)'},
                                color='region')
            st.plotly_chart(fig_region, use_container_width=True)

        # Sector Comparison
        with col_charts_2:
            st.subheader("Average Salary by Job Sector")
            salary_by_sector = filtered_df.groupby('sector')['salary'].mean().reset_index()
            fig_sector = px.bar(salary_by_sector, x='sector', y='salary',
                                title="Salary Comparison Across Job Sectors",
                                labels={'salary': 'Average Salary (Rp)'},
                                color='sector')
            st.plotly_chart(fig_sector, use_container_width=True)

        # Line chart: Trends over time
        st.subheader("Salary Trends Over Time")
        salary_trend = filtered_df.groupby('year')['salary'].mean().reset_index()
        fig_trend = px.line(salary_trend, x='year', y='salary', markers=True,
                            title="Average Salary Trend",
                            labels={'salary': 'Average Salary (Rp)'})
        st.plotly_chart(fig_trend, use_container_width=True)

        st.markdown("---")

        # Insights Section
        st.header("Key Insights")

        if len(salary_by_region) > 0:
            highest_region = salary_by_region.loc[salary_by_region['salary'].idxmax()]
            lowest_region = salary_by_region.loc[salary_by_region['salary'].idxmin()]

            st.markdown(f"**Highest Average Salary Region**: {highest_region['region']} (Rp {highest_region['salary']:,.0f})")
            st.markdown(f"**Lowest Average Salary Region**: {lowest_region['region']} (Rp {lowest_region['salary']:,.0f})")

        if len(salary_trend) > 1:
            first_year = salary_trend.iloc[0]['salary']
            last_year = salary_trend.iloc[-1]['salary']
            trend_diff = last_year - first_year
            trend_dir = "increased" if trend_diff > 0 else "decreased"
            st.markdown(f"**Overall Trend**: The average salary has **{trend_dir}** by Rp {abs(trend_diff):,.0f} from {salary_trend.iloc[0]['year']} to {salary_trend.iloc[-1]['year']}.")

    else:
        st.warning("No data available for the selected filters.")

if __name__ == "__main__":
    main()
