import nltk
nltk.download("punkt")
from nltk.tokenize import word_tokenize
text = "NLP is fun!"
print(word_tokenize(text))
