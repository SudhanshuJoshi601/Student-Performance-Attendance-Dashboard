
import pandas as pd

# Load attendance dataset
attendance = pd.read_csv("Dataset/student_attendance.csv")

# First five records
print("FIRST FIVE RECORDS")
print(attendance.head())

# Dataset dimensions
print("\nDATASET SIZE")
print(attendance.shape)

# Column information
print("\nDATASET INFORMATION")
print(attendance.info())

# Missing values
print("\nMISSING VALUES")
print(attendance.isnull().sum())

# Duplicate records
print("\nDUPLICATE RECORDS")
print(attendance.duplicated().sum())

# Statistical summary
print("\nATTENDANCE SUMMARY")
print(attendance.describe())

#Finding records with negative absent days
# Check negative absent days
print("\nNEGATIVE ABSENT DAYS")
print(attendance[attendance["days_absent"] < 0])

# Check missing attendance percentages
print("\nMISSING ATTENDANCE PERCENTAGES")
print(attendance[attendance["attendance_percentage"].isnull()])

# Check inconsistent attendance counts
print("\nINCONSISTENT ATTENDANCE COUNTS")

inconsistent = attendance[
    attendance["days_present"] + attendance["days_absent"]
    != attendance["total_working_days"]
]

print(inconsistent)

# Check attendance percentage differences
attendance["calculated_percentage"] = (
    attendance["days_present"] /
    attendance["total_working_days"] * 100
).round(2)

print("\nATTENDANCE PERCENTAGE MISMATCHES")

mismatch = attendance[
    attendance["attendance_percentage"].notnull() &
    (
        (attendance["attendance_percentage"] -
         attendance["calculated_percentage"]).abs() > 0.01
    )
]

print(mismatch)


#Cleaning the dataset
# Create a copy of the original dataset
cleaned_attendance = attendance.copy()

# Flag impossible attendance counts
cleaned_attendance["invalid_attendance"] = (
    (cleaned_attendance["days_present"] < 0) |
    (cleaned_attendance["days_absent"] < 0) |
    (cleaned_attendance["days_present"] >
     cleaned_attendance["total_working_days"]) |
    (cleaned_attendance["days_present"] +
     cleaned_attendance["days_absent"] !=
     cleaned_attendance["total_working_days"])
)

# Calculate missing percentages only for valid records
valid_records = ~cleaned_attendance["invalid_attendance"]

missing_percentage = (
    cleaned_attendance["attendance_percentage"].isnull()
)

cleaned_attendance.loc[
    valid_records & missing_percentage,
    "attendance_percentage"
] = (
    cleaned_attendance.loc[
        valid_records & missing_percentage, "days_present"
    ] /
    cleaned_attendance.loc[
        valid_records & missing_percentage, "total_working_days"
    ] * 100
).round(2)

# Save cleaned dataset
cleaned_attendance.to_csv(
    "Dataset/student_attendance_cleaned.csv",
    index=False
)

# Display results
print("\nCLEANED ATTENDANCE DATASET")
print(cleaned_attendance.head(10))

print("\nINVALID ATTENDANCE RECORDS")
print(cleaned_attendance[
    cleaned_attendance["invalid_attendance"]
])

print("\nMISSING PERCENTAGES AFTER CLEANING")
print(cleaned_attendance["attendance_percentage"].isnull().sum())

print("\nFINAL DATASET SIZE")
print(cleaned_attendance.shape)

print("\nCLEANED ATTENDANCE DATASET SAVED SUCCESSFULLY")
