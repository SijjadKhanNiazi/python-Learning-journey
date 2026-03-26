import numpy as np

# 1D array
arr = np.array([10, 20, 30, 40, 50])
print(arr[0])      # Output: 10
print(arr[1:4])    # Output: [20 30 40]

# 2D array
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(arr_2d)
# Output:
# [[1 2 3]
#  [4 5 6]
#  [7 8 9]]

# Accessing an element: [row, column]
print(arr_2d[0, 0])  # Output: 1 (first row, first column)
print(arr_2d[1, 2])  # Output: 6 (second row, third column)

# Slicing rows
print(arr_2d[0:2, :]) # First two rows, all columns
# Output:
# [[1 2 3]
#  [4 5 6]]

# Slicing columns
print(arr_2d[:, 1])  # All rows, second column
# Output: [2 5 8]

# Slicing both
print(arr_2d[1:3, 0:2]) # Rows 1 and 2, columns 0 and 1
# Output:
# [[4 5]
#  [7 8]]