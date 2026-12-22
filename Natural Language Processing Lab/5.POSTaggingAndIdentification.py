from nltk import pos_tag
from nltk.tokenize import word_tokenize

sentence = "Cats run fast in the garden."
tokens = word_tokenize(sentence)

# Full sentence
pos_tags = pos_tag(tokens)
print(pos_tags)

print("POS Tags for sentence:")
for word, tag in pos_tags:
  print(f"{word:10} -> {tag}")

# For a word
target_word = "garden"
found_tags = []

for word, tag in pos_tags:
  if word.lower() == target_word.lower():
    found_tags.append(tag)

print(f"\nPOS of '{target_word}':", found_tags)