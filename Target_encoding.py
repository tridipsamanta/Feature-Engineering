"""
Detailed explanation of this script

Goal:
- Demonstrate target encoding for categorical features using category_encoders.

Line-by-line flow:
1) Import pandas to build and display tabular data.
2) Import TargetEncoder to convert categories into target-aware numeric values.
3) Define a small dictionary with two categorical input columns: Fruit and Color.
4) Build a DataFrame named df from the dictionary.
5) Print the original dataset so before/after comparison is clear.
6) Create TargetEncoder configured to encode Fruit and Color.
7) Copy df into df_target_encoded to keep the original unchanged.
8) Fit encoder using df[['Fruit', 'Color']] as features and df['Fruit'] as target,
   then transform both feature columns into encoded numeric values.
9) Store encoded values into output columns and print the transformed dataset.

Input:
- No keyboard/file input.
- Hardcoded sample categorical data.

Output:
- Original DataFrame.
- Target-encoded DataFrame with numeric representations for categories.
"""

import pandas as pd
from category_encoders import TargetEncoder

data = {
    'Fruit': ['Apple','Banana','Orange','Apple','Banana'],
    'Color': ['Red','Yellow','Orange','Green','yellow']
}

df = pd.DataFrame(data)
print("Original DataSet : \n", df)
target_encoder = TargetEncoder(cols=['Fruit', 'Color'])
df_target_encoded = df.copy()
df_target_encoded[['fruit','Color']] = target_encoder.fit_transform(df[['Fruit','Color']], df['Fruit'])

print("\nAfter Target Encoding : ")
print(df_target_encoded)
