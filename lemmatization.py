"""
Detailed explanation of this script

Goal:
- Normalize words to lemma forms using NLTK WordNetLemmatizer.

Line-by-line flow:
1) Import pandas for table handling.
2) Import WordNetLemmatizer and word_tokenize from NLTK.
3) Import nltk module for dataset downloads.
4) Download required tokenization and lexical resources.
5) Create sample DataFrame with Text sentences.
6) Print original text data.
7) Initialize lemmatizer.
8) Define lemmatize_text function:
    - Lowercase sentence.
    - Tokenize into words.
    - Keep alphabetic tokens only.
    - Lemmatize each token.
    - Join tokens back to normalized sentence.
9) Apply function to Text column and save as Lemmatized_Text.
10) Print original and lemmatized columns.

Input:
- Hardcoded sample sentences.

Output:
- DataFrame with original text and corresponding lemmatized text.
"""

import pandas as pd
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import nltk

# Download required nltk resources
nltk.download('punkt')
nltk.download('punkt_tab')  # <-- New required resource
nltk.download('wordnet')
nltk.download('omw-1.4')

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

lemmatizer = WordNetLemmatizer()

def lemmatize_text(text):
    tokens = word_tokenize(text.lower())
    lemmas = [lemmatizer.lemmatize(word) for word in tokens if word.isalpha()]
    return " ".join(lemmas)

df["Lemmatized_Text"] = df["Text"].apply(lemmatize_text)

print("\nAfter Lemmatization:")
print(df[['Text', 'Lemmatized_Text']])
