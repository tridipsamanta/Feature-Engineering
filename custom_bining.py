"""
Detailed explanation of this script

Goal:
- Demonstrate custom binning (manual intervals) using pandas cut.

Line-by-line flow:
1) Import pandas for DataFrame operations.
2) Create DataFrame df with one numeric column Value.
3) Print original values.
4) Define custom bin edges [0, 40, 70, 100].
5) Define readable labels ['Low', 'Medium', 'High'] for each interval.
6) Use pd.cut to assign each Value into one labeled custom bin.
7) Print DataFrame with the new Custom_Bin column.

Input:
- No external input.
- Hardcoded numeric values and bin boundaries.

Output:
- Table showing Value and its corresponding custom category.
"""

import pandas as pd

df = pd.DataFrame({
    'Value':[5,12,18,25,32,45,55,63,75,89]
})

print(df)
bins = [0,40,70,100]
labels = ['Low','Medium','High']
df['Custom_Bin'] = pd.cut(df['Value'],bins=bins,labels=labels)
print(df)