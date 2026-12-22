from nltk.corpus import stopwords, wordnet
from nltk.tokenize import word_tokenize


sentence = "He kept money in a financial institution with a vault."
# sentence = "They walked along the sloping land beside the river water."
target = "bank"
stop_words = set(stopwords.words("english"))
tokens = word_tokenize(sentence.lower())

words=[]
for w in tokens:
    if w.isalpha() and w not in stop_words: 
        words.append(w)

best_sense = None
best_score = -1


for syn in wordnet.synsets(target):
  definition_wordsTokens = word_tokenize(syn.definition().lower())
  score = 0

  for w in words:
    if w in definition_wordsTokens:
      score += 1

  if score > best_score:
    best_score = score
    best_sense = syn


print("Best Sense:", best_sense.name())
print("Meaning:", best_sense.definition())
print("Matched Words:", best_score)
print("-" * 45)