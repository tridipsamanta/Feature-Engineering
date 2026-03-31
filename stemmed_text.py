import pandas as pd
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

import nltk
nltk.download('punkt')

df = pd.DataFrame({
    'Text':[
        'Cats are running quickly',
        'Dogs are barking loudly',
        'They study in the university',
        'They are enjoying the holidays'
    ]
})

print("Original DataFrame:")
print(df)

stemmer = PorterStemmer()
def stem_text(text):
    tokens = word_tokenize(text.lower())
    stems = [stemmer.stem(word) for word in tokens if word.isalpha()]
    return " ".join(stems)

df['stemmed_text'] = df['Text'].apply(stem_text)
print(df[['Text','stemmed_text']])