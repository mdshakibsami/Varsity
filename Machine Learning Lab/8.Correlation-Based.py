import pandas as pd

df = pd.DataFrame({
    "study_hours": [1, 2, 3, 4, 5, 6],
    "sleep_hours": [8, 7, 7, 6, 6, 5],
    "random_noise": [12, 4, 19, 2, 15, 8],
    "score": [50, 55, 65, 75, 85, 95],
})


# Find Correlation
corr_with_target = df.corr()["score"].drop("score")
print("Correlation with score:\n", corr_with_target)

# Feature selection |corr| >= 0.5
selected_features = corr_with_target[corr_with_target.abs()>=0.5].index.to_list()
print("\nSelected features:", selected_features)