import pandas as pd
students = pd.DataFrame({
    "Student": ["S1", "S2", "S3", "S4", "S5"],
    "Attendance": [80, 90, 65, 95, 75],
    "Assignment": [18, 20, 15, 22, 17],
    "Examination": [60, 72, 55, 80, 68]
})
print(students)

import numpy as np
print("Number of students:", len(students))
print("Mean attendance:", students["Attendance"].mean())
print("Mean examination score:", students["Examination"].mean())
print("Highest examination score:", students["Examination"].max())
print("Lowest examination score:", students["Examination"].min())
successful_students = students[
    students["Examination"] >= 70
]
print(successful_students)
# Summary statistics
print(students.describe())

#Working with tuples : A tuple is an ordered collection that can't ordinarily be modified after creation
student_info = ("Student A", 20, "Data Science")
print(student_info)
print(student_info[0])
print(student_info[1])
print(student_info[2])

#Take Note:
# 1) Numpy as np: for numerical calculations
# 2)pandas as pd: for tabular display of data, data manipulation and analysis



import pandas as pd
students = pd.DataFrame({
    "Student": ["S1", "S2", "S3", "S4", "S5"],
    "Attendance": [80, 90, 65, 95, 75],
    "Examination": [60, 72, 55, 80, 68]
})

print(students["Examination"].mean())
print(students["Attendance"].mean())
print(students.loc[
    students["Examination"].idxmax()
])
print(students.loc[
    students["Examination"] < 60
])
print(students["Attendance"].corr(
    students["Examination"]
)) 