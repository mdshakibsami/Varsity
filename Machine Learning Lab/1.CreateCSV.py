import csv
import pandas as pd


rows = [
    ["Name","Department", "CGPA"],
    ["Rahim", "CSE", 3.75],
    ["Karim", "CSE", 3.60],
    ["Nadia", "ICT", 3.85],
]

with open("students.csv","w", newline="") as file:
    csv.writer(file).writerows(rows)

print("CSV file is created using the csv module!")


data = {
    "Name": ["Rahim", "Karim", "Nadia"],
    "Department": ["CSE", "CSE", "ICT"],
    "CGPA": [3.75, 3.60, 3.85],
}

df = pd.DataFrame(data)
df.to_csv("studentsPd.csv", index=False)

print("CSV file is created using the pandas module!")