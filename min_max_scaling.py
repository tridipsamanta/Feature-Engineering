"""
Detailed explanation of this script

Goal:
- Show manual Min-Max scaling formula on a 1D NumPy array.

Line-by-line flow:
1) Import numpy.
2) Define numeric array data.
3) Compute minimum value.
4) Compute maximum value.
5) Apply normalization formula: (x - min) / (max - min).
6) Print original values.
7) Print scaled values in [0, 1].
8) Print shifted values (x - min) to show intermediate step.

Input:
- Hardcoded numeric list.

Output:
- Original array, scaled array, and subtraction intermediate output.
"""

import numpy as np

data = np.array([200,300,400,600,1000])

min_val = np.min(data)
max_val = np.max(data)

scaled_data = (data - min_val)/(max_val  - min_val)

print("Original Data : ",data)
print("Scaled Data : ",scaled_data)
print(data-min_val)