import pandas as pd

# Load the CSV files (make sure these files are in the same folder as this script)
df1 = pd.read_csv('employees_info.csv')
df2 = pd.read_csv('employees_salary.csv')

# Merge on EmployeeID
merged_df = pd.merge(df1, df2, on='EmployeeID')

# Save the merged dataset to a new CSV
merged_df.to_csv('merged_employees.csv', index=False)

print("Merge successful! File saved as merged_employees.csv")
