from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
docs = ["I love apples", "Apples are great", "I hate bananas"]
vec = TfidfVectorizer()
sim = cosine_similarity(vec.fit_transform(docs))
print(sim)
