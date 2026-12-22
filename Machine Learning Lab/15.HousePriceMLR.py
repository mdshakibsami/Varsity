import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({
    "area_sqft": [800,1000,1200,1400,1600,1800,2000,2200,2400,2600,],
    "bedrooms": [2, 2, 3, 3, 3, 4, 4, 4, 5, 5],
    "age_years": [15, 12, 10, 8, 7, 5, 4, 3, 2, 1],
    "price": [4000000,4800000,5800000,6600000,7500000,8600000,9500000,10500000,11600000,12600000,],
})

X = df[["area_sqft", "bedrooms", "age_years"]]
y = df["price"]

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train,y_train)

pred = model.predict(X_test)

print("Coefficients: ", dict(zip(X.columns, model.coef_)))
print("Intercept: ", model.intercept_)
print("MSE: ", mean_squared_error(y_test,pred))
print("R2 score: ", r2_score(y_test,pred))

new_hour_price = model.predict(pd.DataFrame({"area_sqft":[1500], "bedrooms":[3], "age_years":[5]}))[0]
print("Predicted house price:",new_hour_price)