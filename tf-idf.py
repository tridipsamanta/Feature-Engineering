"""
Detailed explanation of this script

Goal:
- Create TF-IDF features from text using TfidfVectorizer.

Line-by-line flow:
1) Import pandas and TfidfVectorizer.
2) Build DataFrame containing sample text sentences.
3) Print original text DataFrame.
4) Create TfidfVectorizer instance.
5) Fit and transform Text column into sparse TF-IDF matrix.
6) Convert sparse matrix to dense DataFrame using learned vocabulary names.
7) Print TF-IDF representation.

Input:
- Hardcoded text samples.

Output:
- DataFrame where columns are terms and values are TF-IDF weights.
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

df = pd.DataFrame({
    'Text':[
        'Cats are running quickly',
        'Dogs are barking loudly',
        'They study in the university',
        'They are enjoying the holidays'
    ]
})

print("Original DataFrame.")
print(df)

tfidf = TfidfVectorizer()
x = tfidf.fit_transform(df['Text'])

tfidf_df = pd.DataFrame(x.toarray(),columns=tfidf.get_feature_names_out())
print("\n TF_IDF Representation..")
print(tfidf_df)

