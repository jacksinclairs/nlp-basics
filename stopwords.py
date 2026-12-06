import nltk
from nltk.corpus import stopwords
nltk.download("stopwords")
text = "This is a simple example"
words = [w for w in text.split() if w.lower() not in stopwords.words("english")]
print(words)
