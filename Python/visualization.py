#  AVERAGE MARKS BY SUBJECT

import pandas as pd
import matplotlib.pyplot as plt

# Loading the marks dataset
marks = pd.read_csv("Dataset/student_marks_cleaned.csv")

# Removing invalid and missing marks
valid_marks = marks[
    marks["marks_obtained"].between(0, 100)
].copy()

# Calculating average marks by subject
subject_average = (
    valid_marks.groupby("subject")["marks_obtained"]
    .mean()
)

# Creating bar chart
plt.figure(figsize=(9, 5))

plt.bar(
    subject_average.index,
    subject_average.values
)

# Adding chart title and labels
plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

# Displaying values above bars
plt.xticks(rotation=15)
plt.tight_layout()

# Displaying chart
plt.show()