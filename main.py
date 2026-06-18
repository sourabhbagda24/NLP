import numpy as np
import pandas as pd
import re
import string

df=pd.read_csv(r"D:\NLP\NLP_DAY1\IMDB Dataset - IMDB Dataset.csv")
df["review"][3]

# If I want to convert all movies review into Lowercase then

df['review'] = df['review'].str. lower()


print(df)

#remove html tags


def remove_html_tags(text):
  pattern = re.compile('<.*?>')
  return pattern.sub(r'' , text)


text = "<html><body><p> Movie1 </p><p> Click here to <a href = 'http://google.com'>download</a></p> "

print("total =", remove_html_tags(text))
# now we remove tags from IMDB Datasets
df['review' ] = df['review' ]. apply(remove_html_tags)

# print(df.head(4))


#Remove punctuation
print(string.punctuation)

exclude=string.punctuation

def remove_punc(text):
   for char in exclude:
    text = text.replace(char,'')
   return text

text1="string.with.punctuation?"

remove_punc(text1)


df["review"]=df["review"].apply(remove_punc)

print(text1)