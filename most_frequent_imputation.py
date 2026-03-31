"""
Detailed explanation of this script

Goal:
- Fill missing values using most frequent value for each selected column.

Line-by-line flow:
1) Import pandas, numpy, and SimpleImputer.
2) Define sample data with missing values in numeric and categorical fields.
3) Create DataFrame and print original content.
4) Initialize SimpleImputer with strategy='most_frequent'.
5) Fit and transform Age, Testscore, and Grade columns.
6) Build temporary DataFrame from transformed result.
7) Write imputed values back into original DataFrame columns.
8) Print final DataFrame after imputation.

Input:
- Hardcoded dataset containing NaN values.

Output:
- DataFrame with all selected missing values replaced by mode values.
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

imputer = SimpleImputer(strategy='most_frequent')
df_imputed = pd.DataFrame(imputer.fit_transform(df[['Age', 'Testscore','Grade']]), columns=['Age', 'Testscore','Grade'])
df['Age'] = df_imputed['Age']
df['Testscore'] = df_imputed['Testscore']
df['Grade'] = df_imputed['Grade']

print("\nDataFrame after Most Frequent Imputation:")
print(df)