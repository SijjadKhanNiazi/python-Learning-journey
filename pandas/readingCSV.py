import pandas as pd

df_students = pd.read_csv('students.csv')
names = df_students['Name']
major = df_students.Major

first_row = df_students.loc[0,'Gpa']
print(first_row)