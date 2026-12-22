import pandas as pd

df = pd.DataFrame({
    "Name": [" Rahim ", "Karim", "Karim", "Nadia", None],
    "Age": [21.0, None, 22.0, 20.0, 23.0],
    "Score": [78.0, 85.0, 85.0, None, 90.0],
    "Score": [78.0, 85.0, 85.0, None, 90.0],
    "City": ["Dhaka", "dhaka ", "dhaka ", "Sylhet", "Chattogram"],
})

print("=== Before Cleaning ===")
print(df)

print("\nMissing values:\n", df.isna().sum())

# 1. Remove exact duplicate rows (drop exact row)
df = df.drop_duplicates()
print("=== After Duplicate ===")
print(df)

# 2. Clean string whitespace/casting
df["Name"] = df["Name"].str.strip()
df["City"] = df["City"].str.strip().str.capitalize()
print("=== Cleaning whitespace/casting ===")
print(df)


# # 3. Drop rows where values are missing
# df = df.dropna()
# print("=== After Dropna ===")
# print(df)

# 3. Drop rows where critical target is missing
df = df.dropna(subset=["Score"])
print("=== After dropna with subset Score ===")
print(df)

# 4. Fill missing numeric value
df["Age"] = df["Age"].fillna(df["Age"].median())
print("=== Fill missing numeric age value ===")
print(df)


# Fill missing categorical value, 'Name' with mode (or 'Unknown')
df["Name"] = df["Name"].fillna(df["Name"].mode()[0])
print("=== Fill missing category(Name) age value ===")
print(df)

print("\nRemaining missing values:\n", df.isna().sum())
