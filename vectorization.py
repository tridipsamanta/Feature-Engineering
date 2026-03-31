"""
Detailed explanation of this script

Goal:
- Build Bag-of-Words vectors from text using CountVectorizer.

Line-by-line flow:
1) Import pandas and CountVectorizer.
2) Create DataFrame with text samples.
3) Print original text data.
4) Initialize CountVectorizer.
5) Fit and transform text corpus to sparse count matrix.
6) Convert sparse matrix to dense DataFrame with token columns.
7) Print Bag-of-Words representation.

Input:
- Hardcoded text corpus.

Output:
- Term-frequency matrix where each row is a sentence.
"""

import pandas as pd

from sklearn.feature_extraction.text import CountVectorizer

df = pd.DataFrame({
    'Text':[
        'Cats are running quickly',
        'Dogs are barking loudly',
        'They study in the university',
        'They are enjoying the holidays'
    ]
})

print("Original Dataframe : ")
print(df)

vectorizer = CountVectorizer()
x = vectorizer.fit_transform(df['Text'])
bow_df = pd.DataFrame(x.toarray(),columns=vectorizer.get_feature_names_out())
print("\n Bag of words representation : ")
print(bow_df)