def resolve_ambiguity(prev_tag, target_word, probabilities):
  noun_score = (
      probabilities["transitions"][prev_tag]["NOUN"]
      * probabilities["emissions"]["NOUN"][target_word]
  )
  verb_score = (
      probabilities["transitions"][prev_tag]["VERB"]
      * probabilities["emissions"]["VERB"][target_word]
  )

  if noun_score > verb_score:
    return ("NOUN", noun_score)
  else:
    return ("VERB", verb_score)

# Open the book | Read this book

probabilities = {
    "transitions": {"DET": {"NOUN": 0.75, "VERB": 0.07}},
    "emissions": {"NOUN": {"book": 0.015}, "VERB": {"book": 0.003}},
}


result = resolve_ambiguity("DET", "book", probabilities)
print("Result:", result)