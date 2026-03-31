"""
Detailed explanation of this script

Goal:
- Encode categorical columns using one-hot encoding.

Line-by-line flow:
1) Import pandas and OneHotEncoder.
2) Create dictionary with Fruit and Color categorical columns.
3) Convert dictionary to DataFrame and print original table.
4) Initialize OneHotEncoder with sparse_output=False to get dense array.
5) Fit encoder on whole DataFrame and transform categories to one-hot vectors.
6) Convert encoded matrix to DataFrame with generated feature names.
7) Print one-hot encoded DataFrame.

Input:
- Hardcoded categorical data.

Output:
- Numeric binary columns representing each category value.
"""

import pandas as pd
from sklearn.preprocessing import OneHotEncoder
data = {
    'Fruit':['Apple','Banana','Orange','Apple','Banana'],
    'Color':['Red','Yellow','Orange','Green','Yellow']
}

df = pd.DataFrame(data)
print('original dataframe : ')
print(df)

encoder = OneHotEncoder(sparse_output=False)
encoded = encoder.fit_transform(df)

df_encoded = pd.DataFrame(encoded,columns=encoder.get_feature_names_out())
print(df_encoded)