import pandas as pd

data = {
    "Student_ID": [101, 102, 103, 104, 105, 105],
    "Study_Hours": [3.5, 6.0, 2.0, 8.5, 5.0, 5.0],
    "Attendance": [80.0, 90.0, 65.0, 95.0, None, None],
    "Department": ["CSE", "CSE", "EEE", "CSE", "ICT", "ICT"],
    "Passed": ["Yes", "Yes", "No", "Yes", "Yes", "Yes"],
}

df = pd.DataFrame(data)

print("=== 1. Shape & Columns ===")
print("Shape (rows, cols)", df.shape)
print("Columns:",list(df.columns))

print("\n=== 2. First & Last Rows ===")
print(df.head(3))
print(df.tail(2))

print("\n=== 3. Info (Data Types & Non-Nulls) ===")
print(df.info())

print("\n=== 4. Summary Statistics ===")
print(df.describe(include="all"))
print(df.describe()) 

print("\n=== 5. Unique Values & Duplicates ===")
print("Unique values per column:\n", df.nunique())
print("Duplicate rows count:", df.duplicated().sum())
print("Duplicate value counts:\n", df["Department"].value_counts())