from nltk.stem import WordNetLemmatizer
from nltk.util import ngrams


# Morphological Analysis
lemmatizer = WordNetLemmatizer()
words = ["cats", "running", "played"]

print("1. Morphological Analysis (Lemma):")
for w in words:
  lemma = lemmatizer.lemmatize(w.lower(), pos="v")
  if lemma == w.lower():
    lemma = lemmatizer.lemmatize(w.lower(), pos="n")
  print(f"  {w} -> {lemma}")

# N-Gram Generation (Bigram)
tokens = ["i", "love", "nlp", "i", "love", "code"]
bigrams = list(ngrams(tokens, 2))

print("\n2. Bigrams:")
for b in bigrams:
  print(b)

# N-Gram Smoothing (Add-1 / Laplace Count)
unique_vocab_size = len(set(tokens))
pair = ("nlp", "love")  # Not in tokens (raw count = 0)

count = bigrams.count(pair)
smoothed_count = count + 1
smoothed_prob = smoothed_count / (tokens.count(pair[0]) + unique_vocab_size)

print("\n3. Smoothing for", pair)
print("Raw Count:", count)
print("Smoothed Count (+1):", smoothed_count)
print("Smoothed Probability:", round(smoothed_prob, 4))