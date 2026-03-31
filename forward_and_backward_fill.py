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
