import nltk
nltk.download("averaged_perceptron_tagger")
text = "The quick brown fox jumps"
tokens = nltk.word_tokenize(text)
print(nltk.pos_tag(tokens))
