"""
Detailed explanation of this script

Goal:
- Fill missing numeric values using median imputation.

Line-by-line flow:
1) Import pandas, numpy, and SimpleImputer.
2) Create sample data with missing values.
3) Build DataFrame and print original data.
4) Initialize SimpleImputer with strategy='median'.
5) Fit and transform Age and Testscore columns.
6) Build temporary DataFrame from transformed values.
7) Assign imputed values back to original DataFrame columns.
8) Print final DataFrame after median imputation.

Input:
- Embedded sample dataset.

Output:
- DataFrame with NaN in numeric columns replaced by medians.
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

imputer = SimpleImputer(strategy='median')
df_imputed = pd.DataFrame(imputer.fit_transform(df[['Age', 'Testscore']]), columns=['Age', 'Testscore'])
df['Age'] = df_imputed['Age']
df['Testscore'] = df_imputed['Testscore']

print("\nDataFrame after Mean Imputation:")
print(df)