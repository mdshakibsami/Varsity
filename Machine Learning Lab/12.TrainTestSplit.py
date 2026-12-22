import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.DataFrame({
    "hours_studied": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "attendance": [50, 55, 60, 65, 70, 75, 80, 85, 90, 95],
    "passed": [0, 0, 0, 0, 1, 1, 1, 1, 1, 1],
})


X = df[["hours_studied","attendance"]]
y = df["passed"]

X_train, X_test, y_train, y_test = train_test_split(
    X,y,test_size=0.2, random_state=42, stratify=y
)

print("X_train shape:", X_train)
print("X_test shape:", X_test)
print("y_train shape:", y_test)
print("y_test shape:", y_test)

