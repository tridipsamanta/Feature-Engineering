"""
Detailed explanation of this script

Goal:
- Convert categorical labels into integer codes using LabelEncoder.

Line-by-line flow:
1) Import pandas.
2) Import LabelEncoder from scikit-learn.
3) Create dictionary with Fruit and Color categorical columns.
4) Build DataFrame and print original dataset.
5) Create LabelEncoder instance.
6) Copy original DataFrame for transformed output.
7) Fit/transform Fruit to integer labels.
8) Fit/transform Color to integer labels.
9) Print encoded DataFrame.

Input:
- Hardcoded categories only.

Output:
- Numeric label-encoded version of categorical columns.
"""

# level encoding to handle categorical data 
import pandas as pd

from sklearn.preprocessing import LabelEncoder

data = {
    'Fruit': [ 'Apple','Banana','Orange','Apple','Banana'],
    'Color':[ 'Red','Yellow','Orange','Green','yellow']
}

df = pd.DataFrame(data)
print("Original DataSet : \n",df)

label_encoder = LabelEncoder()
df_label_encoded = df.copy()
df_label_encoded['Fruit'] = label_encoder.fit_transform(df['Fruit'])
df_label_encoded['Color'] = label_encoder.fit_transform(df['Color'])

print("\n After Label Encoding : ")
print(df_label_encoded)
