"""
Detailed explanation of this script

Goal:
- Demonstrate PolynomialFeatures API usage with a minimal degree setting.

Line-by-line flow:
1) Import pandas and PolynomialFeatures.
2) Create DataFrame with X1 and X2.
3) Print original data.
4) Configure PolynomialFeatures with degree=0 and include_bias=False.
5) Fit and transform input data.
6) Get output feature names.
7) Build and print DataFrame from transformed output.

Note:
- With degree=0 and include_bias=False, output may contain no generated features.

Input:
- Hardcoded values.

Output:
- Demonstrates how changing polynomial degree affects generated features.
"""

import pandas as pd

from sklearn.preprocessing import PolynomialFeatures

data = pd.DataFrame({
    'X1':[2,4,5,3,5],
    'X2':[3,5,7,8,10]
})

print("Original Dataframe :")
print(data)

poly = PolynomialFeatures(degree=0,include_bias=False)
poly_features = poly.fit_transform(data)
features_names = poly.get_feature_names_out(['X1','X2'])
poly_df = pd.DataFrame(poly_features,columns=features_names)
print("\n Polynomial Extraction features : ")
print(poly_df)
