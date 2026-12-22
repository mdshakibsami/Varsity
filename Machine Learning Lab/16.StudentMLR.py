import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

df = pd.DataFrame({
    "study_hours": [2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
    "attendance": [60, 65, 70, 72, 78, 82, 85, 90, 92, 95],
    "sleep_hours": [5, 6, 6, 7, 7, 8, 8, 7, 8, 8],
    "practice_tests": [1, 1, 2, 2, 3, 3, 4, 4, 5, 5],
    "exam_score": [52, 58, 65, 70, 76, 82, 87, 91, 94, 98],
})

X = df[["study_hours", "attendance", "sleep_hours", "practice_tests"]]
y = df["exam_score"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

pred = model.predict(X_test)

print("Coefficients:", dict(zip(X.columns, model.coef_)))
print("Intercept:", model.intercept_)
print("MSE:", mean_squared_error(y_test, pred))
print("R2 score:", r2_score(y_test, pred))

new_student = pd.DataFrame({
    "study_hours": [6.5],
    "attendance": [80],
    "sleep_hours": [7.5],
    "practice_tests": [3],
})
print("Predicted exam score:", model.predict(new_student)[0])