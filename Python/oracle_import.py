import pandas as pd

# Reading CSV files
students = pd.read_csv("Dataset/students.csv")
marks = pd.read_csv("Dataset/student_marks_cleaned.csv")
attendance = pd.read_csv("Dataset/student_attendance_cleaned.csv")

# Generating SQL for student records
with open("Oracle_SQL/insert_students.sql", "w") as file:
    for _, row in students.iterrows():
        file.write(
            "INSERT INTO students VALUES ("
            f"'{row['student_id']}', "
            f"'{row['student_name']}', "
            f"'{row['class_section']}', "
            f"'{row['gender']}', "
            f"'{row['city']}', "
            f"{int(row['admission_year'])}"
            ");\n"
        )

print("Student SQL file created successfully!")