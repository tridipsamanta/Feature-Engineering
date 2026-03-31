"""
Detailed explanation of this script

Goal:
- Convert text sentences into TF-IDF feature vectors.

Line-by-line flow:
1) Import pandas.
2) Import TfidfVectorizer from scikit-learn.
3) Create DataFrame with a Text column containing sample sentences.
4) Print original DataFrame.
5) Create TfidfVectorizer object.
6) Fit vectorizer on Text and transform text into sparse TF-IDF matrix x.
7) Convert x to dense array and create DataFrame with feature names as columns.
8) Print TF-IDF feature table (labeled as bag-of-words in output text).

Input:
- Hardcoded text corpus.

Output:
- Numeric matrix where each token receives TF-IDF weight per sentence.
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

print("Original Dataframe : ")
print(df)

vectorizer = TfidfVectorizer()
x = vectorizer.fit_transform(df['Text'])
bow_df = pd.DataFrame(x.toarray(),columns=vectorizer.get_feature_names_out())
print("\n Bag of words representation : ")
print(bow_df)