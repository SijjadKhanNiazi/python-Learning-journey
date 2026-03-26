import pandas as pd

# Use full paths if running in this environment
df1 = pd.read_csv('/mnt/data/employees_info.csv')
df2 = pd.read_csv('/mnt/data/employees_salary.csv')

# Merge on EmployeeID
merged_df = pd.merge(df1, df2, on='EmployeeID')

# Save the merged dataset
merged_df.to_csv('/C:\Users\PMLS\Desktop\assignments\sir asif assignentt\merged_employees.csv', index=False)

print("Merge successful!")
