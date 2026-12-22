from nltk.stem import LancasterStemmer, PorterStemmer, SnowballStemmer

words = ["playing", "played", "plays", "studies", "studying", "happiness"]

print(f"{'Word':12} | {'Porter':10} | {'Snowball':10} | {'Lancaster':10}")
print("-"*50)

for w in words:
    p = PorterStemmer().stem(w)
    s = SnowballStemmer("english").stem(w)
    l = LancasterStemmer().stem(w)
    print(f"{w:12} | {p:10} | {s:10} | {l:10}")