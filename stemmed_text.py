"""
Detailed explanation of this script

Goal:
- Apply stemming to text using NLTK PorterStemmer.

Line-by-line flow:
1) Import pandas, PorterStemmer, and word_tokenize.
2) Import nltk and download punkt tokenizer data.
3) Create sample DataFrame with sentences in Text column.
4) Print original DataFrame.
5) Initialize PorterStemmer.
6) Define stem_text function:
    - Lowercase text.
    - Tokenize into words.
    - Keep alphabetic tokens only.
    - Stem each token.
    - Join tokens back into one string.
7) Apply stem_text to each row and store in stemmed_text column.
8) Print original text and stemmed output side by side.

Input:
- Hardcoded text examples.

Output:
- DataFrame containing original text and stemmed representation.
"""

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