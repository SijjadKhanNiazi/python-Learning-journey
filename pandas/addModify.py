import pandas as pd
student = pd.read_csv("students.csv")

#student['year'] = 2025
student['GpaStatus'] = student['Gpa'].apply(lambda x: 'excelent' if x>3.65 else 'good')

print(student)