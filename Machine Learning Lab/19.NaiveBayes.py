import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB

df = pd.DataFrame({
    "email": [
        "Win a free iPhone and cash prize now",
        "Limited offer claim your lottery reward today",
        "Urgent account suspended click link to verify",
        "Earn money fast from home guaranteed",
        "Get cheap meds and special discount offer",
        "Exclusive deal buy now and save big",
        "Meeting scheduled at 10 AM in lab",
        "Please find attached the project report",
        "Can we review the pull request today",
        "Lunch together after the lecture",
        "Reminder about tomorrow team sync",
        "Shared the dataset link for our assignment",
    ],
    "spam": [1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
})

X = df["email"] 
y = df["spam"]

X_train_text, X_test_text, y_train, y_test = train_test_split(
    X,y,test_size=0.25, random_state=42, stratify=y
)

vectorizer = CountVectorizer()
X_train = vectorizer.fit_transform(X_train_text)
X_test = vectorizer.transform(X_test_text)

model = MultinomialNB()
model.fit(X_train,y_train)

pred = model.predict(X_test)
probs = model.predict_proba(X_test)[:,1]

print("Accuracy:", accuracy_score(y_test, pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, pred))
print("Classification Report:\n", classification_report(y_test, pred))

new_email = ["Claim free cash prize and special offer now"]
new_vec = vectorizer.transform(new_email)

print("Spam probability: ", model.predict_proba(new_vec)[0,1])
print("Predicted class: ", model.predict(new_vec)[0])
