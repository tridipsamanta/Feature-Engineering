"""
Detailed explanation of this script

Goal:
- Apply Min-Max scaling on 2D feature vectors using scikit-learn.

Line-by-line flow:
1) Import MinMaxScaler.
2) Define 2D data where each row is a sample and each column is a feature.
3) Create scaler instance.
4) Fit scaler on data and print fitted scaler object.
5) Print per-feature maximum values learned by scaler.
6) Print per-feature minimum values learned by scaler.
7) Transform original data into [0, 1] range per feature and print result.

Input:
- Hardcoded 2D numeric data.

Output:
- Scaler info, min/max statistics, and normalized 2D array.
"""

from sklearn.preprocessing import MinMaxScaler

data = [[3,2],[15,6],[0,10],[1,18]]

scaler = MinMaxScaler()

print(scaler.fit(data))
print(scaler.data_max_)
print(scaler.data_min_)
print(scaler.transform(data))