import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,classification_report,confusion_matrix

df = pd.DataFrame({
    "age": [35, 42, 48, 50, 54, 58, 60, 63, 45, 52, 65, 39, 57, 61, 47, 55],
    "bp": [115, 125, 135, 130, 145, 150, 140, 160, 120, 138, 155, 118, 142, 148, 128, 136],
    "cholesterol": [180, 210, 240, 225, 265, 280, 255, 295, 200, 245, 290, 190, 260, 275, 220, 250],
    "max_hr": [175, 165, 150, 155, 140, 132, 138, 125, 162, 148, 122, 172, 135, 128, 158, 145],
    "heart_disease": [0, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1],
})

X = df[["age", "bp", "cholesterol", "max_hr"]]
y = df["heart_disease"]

X_train, X_test, y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42, stratify=y)

model = LogisticRegression(max_iter=1000)
model.fit(X_train,y_train)

pred = model.predict(X_test)
prob = model.predict_proba(X_test)[:,1]

print("Accuracy:", accuracy_score(y_test, pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, pred))
print("Classification Report:\n", classification_report(y_test, pred))


new_patient = pd.DataFrame({
    "age": [56],
    "bp": [142],
    "cholesterol": [250],
    "max_hr": [138],
})

print("Heart disease probability: ", model.predict_proba(new_patient)[0,1])
print("Predicted class (0=No, 1=Yes):", model.predict(new_patient)[0])
