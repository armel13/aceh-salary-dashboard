import pandas as pd
import numpy as np

# Regions in Indonesia
regions = ['Jakarta', 'West Java', 'East Java', 'Central Java', 'Bali', 'Sumatra', 'Kalimantan', 'Sulawesi']
# Job Sectors
sectors = ['Technology', 'Finance', 'Healthcare', 'Education', 'Manufacturing', 'Retail', 'Agriculture']
# Years
years = [2019, 2020, 2021, 2022, 2023]

np.random.seed(42)

data = []
for year in years:
    for region in regions:
        for sector in sectors:
            # Base salary in IDR (Rp)
            base_salary = np.random.randint(3000000, 15000000)

            # Add some logic
            if region == 'Jakarta':
                base_salary += 3000000
            if sector == 'Technology':
                base_salary += 2000000
            if sector == 'Finance':
                base_salary += 1500000

            # Increase over years
            base_salary = int(base_salary * (1 + (year - 2019) * 0.05))

            data.append([year, region, sector, base_salary])

df = pd.DataFrame(data, columns=['Year', 'Region', 'Job Sector', 'Average Salary'])

# Introduce some missing values to satisfy "Handle missing values"
missing_indices = np.random.choice(df.index, size=15, replace=False)
df.loc[missing_indices, 'Average Salary'] = np.nan

df.to_csv('indonesia_salary_data.csv', index=False)
