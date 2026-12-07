from nltk.stem import PorterStemmer
ps = PorterStemmer()
words = ["running", "runs", "runner"]
print([ps.stem(w) for w in words])
