# TEXT CLASSIFICATION


# 1. Bag of words
# we use countvectorization

import numpy as np
import pandas as pd

df = pd.DataFrame({'text':['people watch cridket' , 'player was player' ,
 'people write comment' ,
 'cricket play comment' ] , 'output': [1,1,0,0]})


df

from sklearn. feature_extraction.text import CountVectorizer

cv = CountVectorizer()


bow = cv.fit_transform(df['text'])

# vocab
print(cv.vocabulary_)

print(bow[0].toarray())
print(bow[1].toarray())


cv.transform(["cricket watch and write comment of cricket comment"]).toarray()

# 2.N-grams

v = CountVectorizer(ngram_range=(1, 2))
# v = CountVectorizer(ngram_range=(2, 2))

bow = v.fit_transform(df['text'])

df['text']

# vocab
print(v.vocabulary_)

# TF(Term Frequencey)
# 2. IDF(Inverse Document Frequencey)

# TF(t,d) = (Number of occurences of term t in document d)/
# (Total number of terms in the document d)
# example == >
# d1 = people watch cricket .

# tf(people,d1) = 1/3

# d2 = match was match.
# tf(match, d2) = 2/3

# IDF(t) = Loge(Total number of documents in the corpus)/
# (Number of documents with term t in them)
# here corpus means number of sentences

# Example == >
# d1 = people watch cricket .
# d2 = cricket was cricket .
# Example == >
# d1 = people watch cricket .
# d2 = cricket was cricket .
# d3 = people write comment .
# d4 = cricket write comment .

# idf(cricket) = Log(4/4)
# idf(people) = Log(4/2)


# we can use this by apply feature_extraction method in sklearn

df

from sklearn. feature_extraction. text import TfidfVectorizer

tfidf = TfidfVectorizer()
tfidf.fit_transform(df['text']).toarray()


print(tfidf.idf_)
print(tfidf.get_feature_names_out())