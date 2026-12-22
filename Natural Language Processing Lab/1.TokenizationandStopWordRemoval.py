from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

text = " This is NLP. Natural Language Processing helps computers understand human language."
tokens = word_tokenize(text)

print("Tokens:", tokens)

stop_words = set(stopwords.words("english"))

clean_tokens = []
for w in tokens:
    if w.isalpha() and w.lower() not in stop_words:
        clean_tokens.append(w)
print("\n\nClean Tokens:", clean_tokens)