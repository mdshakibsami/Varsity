import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


df = pd.DataFrame({
    "study_hours": [1, 1.5, 2, 2.5, 3, 4, 4.5, 5, 6, 7, 8, 9],
    "attendance": [50, 55, 52, 60, 58, 65, 70, 68, 78, 82, 88, 92],
    "passed": [0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1],
})

X = df[["study_hours", "attendance"]]
y = df["passed"]

X_train, X_test, y_train, y_test = train_test_split(X,y, train_size=0.2, random_state=42,stratify=y)

model = LogisticRegression()
model.fit(X_train,y_train)

pred = model.predict(X_test)
probs = model.predict_proba(X_test)[:,1]

print("Accuracy:", accuracy_score(y_test, pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, pred))
print("Classification Report:\n", classification_report(y_test, pred))

new_student = pd.DataFrame({"study_hours": [5.5], "attendance": [75]})
print("Pass probability: ", model.predict_proba(new_student)[0,1])
print("Predicted class: ", model.predict(new_student)[0])