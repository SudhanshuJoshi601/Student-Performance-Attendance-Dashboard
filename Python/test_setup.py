
import pandas as pd
import numpy as np

print("Project setup successful!")

# Loading student dataset
students = pd.read_csv("Dataset/students.csv")

print("\nFirst five student records:")
print(students.head())

print("\nDataset information:")
print(students.info())

print("\nTotal students:", len(students))
