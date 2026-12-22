from nltk.corpus import cmudict

pronunciation_dict = cmudict.dict()

words = ["hello", "computer", "python", "knight"]

for word in words:
  phoneme_list = pronunciation_dict.get(word.lower())
  print("Word:", word)
  if phoneme_list:
    print("Phonemes:", phoneme_list[0])
  else:
    print("Phonemes: Not found in CMU dictionary")