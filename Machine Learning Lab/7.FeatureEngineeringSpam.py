import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer,TfidfVectorizer

df = pd.DataFrame({
"text": [
        "Hey are we still meeting for lunch today?",
        "URGENT! You won a FREE prize. Claim now at http://bit.ly/win",
        "Call me back when you reach home.",
        "Congratulations! Get 50% OFF on your next recharge. Reply YES",
        "Don't forget to bring the lab notes tomorrow.",
        "Free entry in 2 weekly comp! Text WIN to 80086 now",
    ],
    "label": ["ham", "spam", "ham", "spam", "ham", "spam"],

})

# Feature Extracting
df["char_len"] = df["text"].str.len()
df["word_count"] = df["text"].str.split().str.len()
df["digit_count"] = df["text"].str.count(r"\d")
df["has_promo"] = df["text"].str.lower().str.contains(r"http|www|free|win|prize|off|claim", regex=True).astype(int)
print("=== Handcrafted Features ===")
print(
    df[["label", "char_len", "word_count", "digit_count", "has_promo"]]
)


# 2. Bag of Words (CountVectorizer with unigrams & bigrams)
bow = CountVectorizer(lowercase=True,stop_words="english",ngram_range=(1,2))
X_bow = bow.fit_transform(df["text"])
print("\nBow shape:", X_bow.shape)
print("Sample BoW features:", bow.get_feature_names_out())

# 3. TF-IDF features (ready for ML classifiers)

tfidf = TfidfVectorizer(lowercase=True, stop_words="english", ngram_range=(1,2))
X_tfidf = tfidf.fit_transform(df["text"])
print("\nTF-IDF shape: ", X_tfidf.shape)