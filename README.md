# Indonesia Salary Data Dashboard

This project is a professional data analysis dashboard built with Streamlit. It visualizes the average salary data across different regions and job sectors in Indonesia over multiple years.

## Features

- **KPI Cards**: Displays average, highest, and lowest salaries based on filtered data.
- **Interactive Visualizations**:
  - Bar charts comparing salaries by region and job sector.
  - Line charts showing salary trends over time.
- **Sidebar Filters**: Easily filter the data by Region, Year, and Job Sector.
- **Key Insights**: Automatically highlights trends and top/bottom regions based on the selected filters.
- **Clean UI**: Uses Streamlit for a minimal, professional, and responsive layout.

## Project Structure

- `app.py`: The main Streamlit dashboard application.
- `indonesia_salary_data.csv`: The dataset containing salary information.
- `requirements.txt`: The list of Python dependencies.
- `generate_data.py` (optional): A script that was used to generate the sample dataset.

## Installation and Setup

1. **Clone the repository** or download the files.
2. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the application**:
   ```bash
   streamlit run app.py
   ```
4. **Access the dashboard**: Open the local URL provided by Streamlit in your web browser.