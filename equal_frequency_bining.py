"""
Detailed explanation of this script

Goal:
- Demonstrate equal-frequency binning with pandas qcut.

Line-by-line flow:
1) Import pandas.
2) Create DataFrame df containing numeric Value data.
3) Print original data.
4) Use pd.qcut with q=4 to split data into four bins with near-equal counts.
5) Save resulting intervals in Equal_freq_Bin.
6) Print DataFrame with assigned equal-frequency bins.

Input:
- No runtime input; values are hardcoded.

Output:
- Original values and their quartile interval assignments.
"""

import pandas as pd

df = pd.DataFrame({
    'Value':[5,12,18,25,32,45,55,63,75,89]
})

print(df)
df['Equal_freq_Bin'] = pd.qcut(df['Value'],q=4)
print(df)