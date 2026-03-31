"""
Detailed explanation of this script

Goal:
- Generate polynomial and interaction features up to degree 2.

Line-by-line flow:
1) Import pandas.
2) Import PolynomialFeatures from scikit-learn.
3) Create DataFrame with two numeric predictors X1 and X2.
4) Print original feature table.
5) Configure PolynomialFeatures with degree=2 and include_bias=False.
6) Fit and transform input features to expanded feature matrix.
7) Get generated feature names (X1, X2, X1^2, X1 X2, X2^2).
8) Build DataFrame from expanded matrix.
9) Print polynomial/interaction feature DataFrame.

Input:
- Hardcoded numeric feature values.

Output:
- Expanded feature table containing linear, squared, and interaction terms.
"""

import pandas as pd
from sklearn.preprocessing import PolynomialFeatures

data = pd.DataFrame({
    'X1':[2,4,6,3,5],
    'X2':[3,5,7,8,10]
})

print("Original DataFrame ..")
print(data)

poly = PolynomialFeatures(degree=2,include_bias=False)
poly_features = poly.fit_transform(data)
features_names = poly.get_feature_names_out(['X1','X2'])
poly_df = pd.DataFrame(poly_features,columns=features_names)
print("\n Polynomial + Interaction Features..\n")
print(poly_df)
