
import pandas as pd

# Loading the cleaned marks dataset
marks = pd.read_csv("Dataset/student_marks_cleaned.csv")

# Displaying total records
print("TOTAL MARKS RECORDS")
print(marks.shape)

# Calculating average marks for each subject
print("\nAVERAGE MARKS BY SUBJECT")

subject_average = marks.groupby("subject")["marks_obtained"].mean()

print(subject_average.round(2))

# Finding the highest average scoring subject
print("\nHIGHEST SCORING SUBJECT")

print(subject_average.idxmax())

# Finding the lowest average scoring subject
print("\nLOWEST SCORING SUBJECT")

print(subject_average.idxmin())


#PASS AND FAIL ANALYSIS

# Removing records with missing or invalid marks
valid_marks = marks[
    marks["marks_obtained"].between(0, 100)
].copy()

# Identifying pass and fail records
valid_marks["result"] = valid_marks["marks_obtained"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

# Counting pass and fail records
print("\nPASS AND FAIL COUNTS")
print(valid_marks["result"].value_counts())

# Calculating pass and fail percentages
print("\nPASS AND FAIL PERCENTAGES")
print(
    (valid_marks["result"].value_counts(normalize=True) * 100)
    .round(2)
)

# Overall average marks
print("\nOVERALL AVERAGE MARKS")
print(round(valid_marks["marks_obtained"].mean(), 2))


# LOW ATTENDANCE ANALYSIS

# Loading the cleaned attendance dataset
attendance = pd.read_csv(
    "Dataset/student_attendance_cleaned.csv"
)

# Selecting valid attendance records
valid_attendance = attendance[
    ~attendance["invalid_attendance"]
].copy()

# Finding students with attendance below 75%
low_attendance = valid_attendance[
    valid_attendance["attendance_percentage"] < 75
]

print("\nTOTAL STUDENTS WITH VALID ATTENDANCE")
print(valid_attendance["student_id"].nunique())

print("\nSTUDENTS WITH LOW ATTENDANCE")
print(low_attendance[
    ["student_id", "days_present",
     "days_absent", "attendance_percentage"]
])

print("\nNUMBER OF STUDENTS WITH LOW ATTENDANCE")
print(low_attendance["student_id"].nunique())

print("\nAVERAGE ATTENDANCE")
print(
    round(
        valid_attendance["attendance_percentage"].mean(),
        2
    )
)

# COMBINED DATASET

students = pd.read_csv("Dataset/students.csv")

# Removing invalid attendance records
valid_attendance = attendance[
    ~attendance["invalid_attendance"]
].copy()

attendance_final = valid_attendance[
    ["student_id", "attendance_percentage"]
]

# Removing invalid and missing marks
valid_marks = marks[
    marks["marks_obtained"].between(0, 100)
].copy()

# Calculating average marks for each student
student_average = (
    valid_marks.groupby("student_id")["marks_obtained"]
    .mean()
    .reset_index()
)

# Renaming the column
student_average = student_average.rename(
    columns={"marks_obtained": "average_marks"}
)

# Combining student details and average marks
student_analysis = pd.merge(
    students,
    student_average,
    on="student_id",
    how="left"
)

# Adding attendance information
student_analysis = pd.merge(
    student_analysis,
    attendance_final,
    on="student_id",
    how="left"
)

# Displaying combined dataset
print("\nCOMBINED STUDENT DATA")
print(student_analysis.head())

print("\nCOMBINED DATASET SIZE")
print(student_analysis.shape)

# Saving final dataset
student_analysis.to_csv(
    "Dataset/student_analysis_final.csv",
    index=False
)

print("\nCOMBINED DATASET SAVED SUCCESSFULLY")