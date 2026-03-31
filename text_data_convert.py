"""
Detailed explanation of this script

Goal:
- Convert text sentences to Bag-of-Words vectors using CountVectorizer.

Line-by-line flow:
1) Import pandas and CountVectorizer.
2) Create DataFrame with Text corpus.
3) Print original DataFrame.
4) Initialize CountVectorizer.
5) Fit on text and transform corpus into sparse term-frequency matrix.
6) Convert sparse matrix to dense DataFrame with term names as columns.
7) Print Bag-of-Words feature table.

Input:
- Hardcoded corpus of sentences.

Output:
- Numeric term-frequency table for each sentence.
"""

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer

df = pd.DataFrame({
    'Text':[
        'Cats are running quickly',
        'Dogs are barking loudly',
        'They study in university',
        'They are running to reach the target'
    ]
})

print("Original DataFrame.")
print(df)

vectorizer = CountVectorizer()
x = vectorizer.fit_transform(df['Text'])
bow_df = pd.DataFrame(x.toarray(),columns=vectorizer.get_feature_names_out())
print("\n Bag-of-words Representation.")
print(bow_df)