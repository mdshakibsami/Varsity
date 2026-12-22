import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# y = mx+c

df = pd.DataFrame({
    "years_exp": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "salary": [25000,30000,36000,42000,48000,55000,61000,68000,74000,82000]
})

X = df[["years_exp"]]
y = df["salary"]

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = LinearRegression()
model.fit(X_train,y_train)

pred = model.predict(X_test)

print("Slope (m): ", model.coef_[0])
print("Intercept (c):", model.intercept_)
print("MSE: ",mean_squared_error(y_test,pred))
print("R2 score:", r2_score(y_test,pred))
print("Predicted salary for 5.5 years:", model.predict(pd.DataFrame({"years_exp":[5.5]}))[0])