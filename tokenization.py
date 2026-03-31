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