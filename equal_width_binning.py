"""
Detailed explanation of this script

Goal:
- Demonstrate equal-width binning with pandas cut.

Line-by-line flow:
1) Import pandas.
2) Create DataFrame df with numeric Value column.
3) Print original values.
4) Use pd.cut with bins=4 to divide value range into four equal-width intervals.
5) Store interval labels in Equal_Width_Bin.
6) Print DataFrame including the new binned feature.

Input:
- Hardcoded values only.

Output:
- Value column plus equal-width interval for each row.
"""

import pandas as pd

df = pd.DataFrame({
    'Value':[5,12,18,25,32,45,55,63,75,89]
})

print(df)
df['Equal_Width_Bin'] = pd.cut(df['Value'],bins=4)
print(df)