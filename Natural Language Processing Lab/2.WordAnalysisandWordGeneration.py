from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize


stemmer = PorterStemmer()

# ---  Word Analysis ---
text = "Playing players played nicely."
tokens = word_tokenize(text)

print("Word Analysis:")
for w in tokens:
  if w.isalpha():
    print(w, "->", stemmer.stem(w.lower()))

# --- Word Generation ---
root = stemmer.stem("Playing")
suffixes = ["", "s", "ing", "ed", "er"]

print("\nWord Generation for root:", root)
for s in suffixes:
  print(root + s)