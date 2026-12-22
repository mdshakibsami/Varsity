import pandas as pd
from sklearn.preprocessing import MinMaxScaler

df  = pd.DataFrame({
    "age": [18, 22, 25, 30, 35],
    "salary": [20000, 35000, 50000, 80000, 100000],
})

scaler_array = MinMaxScaler().fit_transform(df)
print(scaler_array)

df_scaled = pd.DataFrame(scaler_array, columns=df.columns)
print(df_scaled)