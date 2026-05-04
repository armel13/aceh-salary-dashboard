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
    df = pd.read_csv("indonesia_salary_data.csv")

    # Handle missing values: Fill NaN in 'Average Salary' with the median salary
    if df['Average Salary'].isnull().any():
        median_salary = df['Average Salary'].median()
        df['Average Salary'] = df['Average Salary'].fillna(median_salary)

    # Format columns: Ensure Year is integer
    df['Year'] = df['Year'].astype(int)

    return df

# Main app
def main():
    st.title("Indonesia Salary Data Analysis 🇮🇩")
    st.markdown("A professional dashboard analyzing average salary data by region and job sector in Indonesia.")

    # Load data
    try:
        df = load_data()
    except FileNotFoundError:
        st.error("Dataset 'indonesia_salary_data.csv' not found. Please ensure the file exists in the directory.")
        return

    # Sidebar Filters
    st.sidebar.header("Dashboard Filters")

    # Region filter
    regions = ["All"] + sorted(df['Region'].unique().tolist())
    selected_region = st.sidebar.selectbox("Select Region", regions)

    # Year filter
    years = ["All"] + sorted(df['Year'].unique().tolist())
    selected_year = st.sidebar.selectbox("Select Year", years)

    # Job Sector filter
    sectors = ["All"] + sorted(df['Job Sector'].unique().tolist())
    selected_sector = st.sidebar.selectbox("Select Job Sector", sectors)

    # Apply filters
    filtered_df = df.copy()
    if selected_region != "All":
        filtered_df = filtered_df[filtered_df['Region'] == selected_region]
    if selected_year != "All":
        filtered_df = filtered_df[filtered_df['Year'] == selected_year]
    if selected_sector != "All":
        filtered_df = filtered_df[filtered_df['Job Sector'] == selected_sector]

    # Display KPI Cards
    if not filtered_df.empty:
        avg_salary = filtered_df['Average Salary'].mean()
        max_salary = filtered_df['Average Salary'].max()
        min_salary = filtered_df['Average Salary'].min()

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
            salary_by_region = filtered_df.groupby('Region')['Average Salary'].mean().reset_index()
            fig_region = px.bar(salary_by_region, x='Region', y='Average Salary',
                                title="Salary Comparison Across Regions",
                                labels={'Average Salary': 'Average Salary (Rp)'},
                                color='Region')
            st.plotly_chart(fig_region, use_container_width=True)

        # Sector Comparison
        with col_charts_2:
            st.subheader("Average Salary by Job Sector")
            salary_by_sector = filtered_df.groupby('Job Sector')['Average Salary'].mean().reset_index()
            fig_sector = px.bar(salary_by_sector, x='Job Sector', y='Average Salary',
                                title="Salary Comparison Across Job Sectors",
                                labels={'Average Salary': 'Average Salary (Rp)'},
                                color='Job Sector')
            st.plotly_chart(fig_sector, use_container_width=True)

        # Line chart: Trends over time
        st.subheader("Salary Trends Over Time")
        salary_trend = filtered_df.groupby('Year')['Average Salary'].mean().reset_index()
        fig_trend = px.line(salary_trend, x='Year', y='Average Salary', markers=True,
                            title="Average Salary Trend",
                            labels={'Average Salary': 'Average Salary (Rp)'})
        st.plotly_chart(fig_trend, use_container_width=True)

        st.markdown("---")

        # Insights Section
        st.header("Key Insights")

        if len(salary_by_region) > 0:
            highest_region = salary_by_region.loc[salary_by_region['Average Salary'].idxmax()]
            lowest_region = salary_by_region.loc[salary_by_region['Average Salary'].idxmin()]

            st.markdown(f"**Highest Average Salary Region**: {highest_region['Region']} (Rp {highest_region['Average Salary']:,.0f})")
            st.markdown(f"**Lowest Average Salary Region**: {lowest_region['Region']} (Rp {lowest_region['Average Salary']:,.0f})")

        if len(salary_trend) > 1:
            first_year = salary_trend.iloc[0]['Average Salary']
            last_year = salary_trend.iloc[-1]['Average Salary']
            trend_diff = last_year - first_year
            trend_dir = "increased" if trend_diff > 0 else "decreased"
            st.markdown(f"**Overall Trend**: The average salary has **{trend_dir}** by Rp {abs(trend_diff):,.0f} from {salary_trend.iloc[0]['Year']} to {salary_trend.iloc[-1]['Year']}.")

    else:
        st.warning("No data available for the selected filters.")

if __name__ == "__main__":
    main()
