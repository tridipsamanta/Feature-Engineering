"""
Detailed explanation of this script

Goal:
- Tokenize sentences into lowercase word tokens using NLTK.

Line-by-line flow:
1) Import pandas and word_tokenize.
2) Import nltk and download punkt_tab tokenizer resource.
3) Create DataFrame with sample Text sentences.
4) Print original DataFrame.
5) Apply lambda function to each sentence:
    - Convert sentence to lowercase.
    - Tokenize into list of word tokens.
6) Store token list in new tokens column.
7) Print original text with tokenized output.

Input:
- Hardcoded sample sentences.

Output:
- DataFrame containing text and corresponding token lists.
"""

import pandas as pd

from nltk.tokenize import word_tokenize

import nltk
nltk.download('punkt_tab')

data = pd.DataFrame({
    'Text':[ 
        'Cats are running quickly',
        'Dogs are barking loudly',
        'They study in the university',
        'They are enjoying the holidays'
    ]
})

print("Original Dataframe : ")
print(data)

data['tokens'] = data['Text'].apply(lambda x : word_tokenize(x.lower()))
print(data[['Text','tokens']])