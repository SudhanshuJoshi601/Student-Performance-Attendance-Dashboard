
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
