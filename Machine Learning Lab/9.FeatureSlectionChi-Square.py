import pandas as pd
from sklearn.feature_selection import SelectKBest, chi2

df = pd.DataFrame({
    "has_link": [1, 1, 0, 0, 1, 0],
    "free_word": [1, 0, 0, 0, 1, 0],
    "random_flag": [0, 1, 1, 0, 0, 1],
    "spam": [1, 1, 0, 0, 1, 0],
})

X = df[["has_link", "free_word", "random_flag"]]
y = df["spam"]

selector = SelectKBest(score_func=chi2,k=2)
X_selected = selector.fit_transform(X,y)
print(X_selected.shape,"\n", X_selected)

selected_features = X.columns[selector.get_support()].tolist()

scores = pd.Series(selector.scores_, index=X.columns).sort_values(ascending=True)

print("Chi-Square Scores:\n", scores)
print("\nSelected Top 2 Features:", selected_features)

