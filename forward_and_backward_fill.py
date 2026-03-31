"""
Detailed explanation of this script

Goal:
- Demonstrate missing value imputation using forward fill and backward fill.

Line-by-line flow:
1) Import pandas and numpy.
2) Import SimpleImputer (not used in this script, but commonly related to imputation).
3) Create dictionary with NaN values in numeric and categorical columns.
4) Build DataFrame df and print original data with missing entries.
5) Apply forward fill: each NaN takes previous non-null value in the same column.
6) Apply backward fill on forward-filled result: remaining NaN takes next non-null value.
7) Print DataFrame after forward fill.
8) Print DataFrame after backward fill step.

Input:
- No external input.
- Missing values are pre-defined in code.

Output:
- Original DataFrame, forward-filled DataFrame, and forward+backward filled DataFrame.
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

df_f = df.fillna(method='ffill')
df_fb = df_f.fillna(method='bfill')
print("\nDataFrame after Forward and Backward Fill Imputation:")
print(df_f)
print("\nDataFrame after Backward Fill Imputation:")
print(df_fb)
