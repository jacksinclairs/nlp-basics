from sklearn.feature_extraction.text import TfidfVectorizer
docs = ["I love NLP", "NLP is fun", "I love coding"]
vec = TfidfVectorizer()
X = vec.fit_transform(docs)
print(vec.get_feature_names_out())
print(X.toarray())
