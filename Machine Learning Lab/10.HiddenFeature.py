import pandas as pd
from sklearn.feature_selection import SelectKBest, mutual_info_regression

df = pd.DataFrame({
    "x_squared": [-3, -2, -1, 0, 1, 2, 3],
    "linear_x": [1, 2, 3, 4, 5, 6, 7],
    "noise": [14, 3, 19, 7, 11, 2, 16],
    "target": [9, 4, 1, 0, 1, 4, 9],
})

X = df[["x_squared", "linear_x", "noise"]]
y = df["target"]

selector = SelectKBest(score_func=mutual_info_regression, k=2)
X_selected = selector.fit_transform(X,y)
print("New X shape: ", X_selected.shape)

mi_scores = pd.Series(selector.scores_, index=X.columns).sort_values(ascending=False)
print("Mutual Information Scores:\n", mi_scores)

selected_features = X.columns[selector.get_support()].tolist()
print("\nSelected Top 2 Features:", selected_features)