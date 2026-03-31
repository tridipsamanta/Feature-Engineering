"""
Detailed explanation of this script

Goal:
- Fill missing numeric values using mean imputation.

Line-by-line flow:
1) Import pandas, numpy, and SimpleImputer.
2) Create sample dataset with missing values in Age and Testscore.
3) Build DataFrame and print original table.
4) Create SimpleImputer with strategy='mean'.
5) Fit imputer on numeric columns Age and Testscore, then transform them.
6) Wrap transformed output into a temporary DataFrame.
7) Replace original Age and Testscore with imputed values.
8) Print DataFrame after mean imputation.

Input:
- Hardcoded demo data with NaN values.

Output:
- DataFrame where numeric missing values are replaced by column means.
"""

import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer

data = {
    'Age': [35, np.nan, 31, 67,59],
    'Testscore': [85,90, np.nan,78,92],
    'Grade':[ 'A', 'B', np.nan, 'C','A']
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)   


imputer = SimpleImputer(strategy='mean')
df_imputed = pd.DataFrame(imputer.fit_transform(df[['Age', 'Testscore']]), columns=['Age', 'Testscore'])
df['Age'] = df_imputed['Age']
df['Testscore'] = df_imputed['Testscore']


print("\nDataFrame after Mean Imputation:")
print(df)