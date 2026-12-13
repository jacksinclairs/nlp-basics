from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
texts = ["I love this", "I hate this"]
labels = [1, 0]
vec = CountVectorizer()
X = vec.fit_transform(texts)
clf = LogisticRegression().fit(X, labels)
print(clf.predict(vec.transform(["I love it"])))
