from gensim.models import Word2Vec
sentences = [["i", "love", "nlp"], ["nlp", "is", "fun"]]
model = Word2Vec(sentences, vector_size=50, window=3, min_count=1)
print(model.wv["nlp"])
