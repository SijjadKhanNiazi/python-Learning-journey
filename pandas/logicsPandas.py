import pandas as pd
students = pd.read_csv("students.csv")
laiqbachy = students[students['Gpa'] >3.5 ]

'''print(laiqbachy)
'''
seMajor = students[students.Major=='se']
'''print(seMajor)'''

eliteStudents = students[(students.Major=='se') & (students['Gpa']>3.6)]
#print(eliteStudents)
