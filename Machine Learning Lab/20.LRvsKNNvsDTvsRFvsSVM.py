import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

df = pd.DataFrame({
    "study_hours": [1, 2, 2.5, 3, 4, 4.5, 5, 6, 6.5, 7, 8, 8.5, 9, 9.5, 10, 11],
    "attendance": [50, 55, 52, 60, 65, 62, 70, 75, 72, 80, 85, 82, 88, 92, 90, 95],
    "past_score": [40, 45, 48, 52, 58, 55, 64, 70, 68, 76, 82, 80, 86, 90, 88, 94],
    "passed": [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
})

X = df[["study_hours", "attendance", "past_score"]]
y = df["passed"]

X_train, X_test, y_train,y_test = train_test_split(X,y,test_size=0.25, random_state=42, stratify=y)

models = {
    "Logistic Regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
    "KNN": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=3)),
    "SVM": make_pipeline(StandardScaler(),SVC(random_state=42)),

    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=100,random_state=42)
}

for  name, model in models.items():
    model.fit(X_train,y_train)
    pred = model.predict(X_test)
    print(f"\n====== {name} ======")
    print("Accuracy: ", accuracy_score(y_test,pred))
    print(classification_report(y_test,pred))