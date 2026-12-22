import matplotlib.pyplot as plt
import pandas as pd 

df = pd.DataFrame({
    "Hours_Studied": [2, 4, 6, 8, 10, 5],
    "Attendance": [65, 75, 85, 92, 98, None],
    "Exam_Score": [50, 60, 72, 85, 95, 68],
    "Track": ["A", "A", "B", "B", "A", "B"],
})

print("=== DataFrame Head & Info ===")
print(df.head(4))
print(df.info())
print("\n")
print(df.isna().sum())

# Handle missing value & filter
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())
high_scorers = df[df["Exam_Score"]>=70]
print("\n",df["Exam_Score"],"\nHigh scorers:\n", high_scorers)

# Groupby aggregation
print("\nAverage score by Track:")
print(df.groupby("Track").size())  # make group of similar thing (A, B)
print(df.groupby("Track")["Exam_Score"].mean())


# 2. matplotlib: Line, Scatter & Histogram plots
fig, axes = plt.subplots(1,3, figsize=(13,4))

# Line plot
axes[0].plot(df["Hours_Studied"], df["Exam_Score"],marker="o", label = "Hours vs Score")
axes[0].set_title("Line Plot")
axes[0].set_xlabel("Hours Studied")
axes[0].set_ylabel("Exam Score")
axes[0].legend()
axes[0].grid(True)

# Scatter plot
axes[1].scatter(df["Attendance"], df["Exam_Score"])
axes[1].set_title("Scatter Plot")
axes[1].set_xlabel("Attendance (%)")
axes[1].set_ylabel("Exam Score")

# Histogram
axes[2].hist(df["Exam_Score"], bins=5, edgecolor="red")
axes[2].set_title("Score Distribution")
axes[2].set_xlabel("Exam Score")
axes[2].set_ylabel("Frequency")

plt.tight_layout()
plt.savefig("Matplotlib.png", dpi=150)