"""
Detailed explanation of this script

Goal:
- Compute z-score normalization manually for a numeric array.

Line-by-line flow:
1) Import numpy.
2) Create numeric array data.
3) Compute mean of data.
4) Compute standard deviation of data.
5) Apply z-score formula: (x - mean) / std_dev for each value.
6) Print original data.
7) Print computed mean.
8) Print computed standard deviation.
9) Print z-score values.

Input:
- Hardcoded numeric sequence.

Output:
- Standardized values centered around 0 with unit variance.
"""

import numpy as np

data = np.array([200,300,400,600,1000])

mean = np.mean(data)
std_dev = np.std(data)

z_scores = (data  - mean)/std_dev

print("Original Data : ",data)
print("Mean : ",mean)
print("Standard Deviation : ",std_dev)

print("Z- scores : ",z_scores)