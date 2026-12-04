
import pandas as pd

# Load the student dataset
students = pd.read_csv("Dataset/students.csv")

# Display the first 5 records
print("FIRST FIVE STUDENTS")
print(students.head())

# Display total rows and columns
print("\nDATASET SHAPE")
print(students.shape)

# Display column names
print("\nCOLUMN NAMES")
print(students.columns)

# Display information about the dataset
print("\nDATASET INFORMATION")
students.info()

# Display statistical summary
print("\nSTATISTICAL SUMMARY")
print(students.describe())