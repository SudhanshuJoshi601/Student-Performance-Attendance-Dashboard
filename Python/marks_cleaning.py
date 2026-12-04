
import pandas as pd

# Loading marks dataset
marks = pd.read_csv("Dataset/student_marks.csv")

# Displaying first 5 records
print("FIRST FIVE RECORDS")
print(marks.head())

# Checking dataset dimension
print("\nDATASET SIZE")
print(marks.shape)

# Checking missing values
print("\nMISSING VALUES")
print(marks.isnull().sum())

# Checking duplicate records
print("\nDUPLICATE RECORDS")
print(marks.duplicated().sum())

# Checking statistical summary
print("\nMARKS SUMMARY")
print(marks.describe())

# Finding records with invalid marks
print("\nINVALID MARKS")
print(marks[marks["marks_obtained"] > marks["total_marks"]])

# Finding records with missing marks
print("\nRECORDS WITH MISSING MARKS")
print(marks[marks["marks_obtained"].isnull()])


#Cleaning the dataset
# Make a copy so the original dataset remains unchanged
cleaned_marks = marks.copy()

# 1. Remove exact duplicate records
cleaned_marks = cleaned_marks.drop_duplicates()

# 2. Flag marks outside the valid range
cleaned_marks["invalid_marks"] = (
    (cleaned_marks["marks_obtained"] < 0) |
    (cleaned_marks["marks_obtained"] > cleaned_marks["total_marks"])
)

# 3. Report missing marks
print("\nMISSING MARKS AFTER CLEANING")
print(cleaned_marks["marks_obtained"].isnull().sum())

# 4. Report invalid marks
print("\nINVALID MARKS AFTER CLEANING")
print(cleaned_marks[cleaned_marks["invalid_marks"]])

# 5. Save cleaned dataset
cleaned_marks.to_csv(
    "Dataset/student_marks_cleaned.csv",
    index=False
)

print("\nCLEANED DATASET SAVED SUCCESSFULLY")
print("Final dataset size:", cleaned_marks.shape)
