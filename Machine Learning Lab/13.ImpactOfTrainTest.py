import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.linear_model import LogisticRegression

df = pd.DataFrame({
    "hours_studied": [
        1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5,
        6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5, 10, 11,
    ],
    "attendance": [
        45, 60, 50, 52, 68, 48, 55, 74, 58, 70,
        62, 78, 65, 82, 72, 85, 76, 88, 84, 92,
    ],
    "passed": [
        0, 0, 0, 1, 0, 0, 1, 1, 0, 1,
        0, 1, 1, 1, 1, 1, 1, 1, 1, 1,
    ],
})

X = df[["hours_studied","attendance"]]
y = df["passed"]

for test_size in [0.5,0.3,0.2]:
    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=test_size,random_state=42,stratify=y)

    model = LogisticRegression()
    model.fit(X_train,y_train)
    pred = model.predict(X_test)
    acc = accuracy_score(y_test,pred)
    print(
        f"test_size={test_size} (train={len(X_train)}, test={len(X_test)}) ->"
        f" Accuracy: {acc:.2f}"
        )