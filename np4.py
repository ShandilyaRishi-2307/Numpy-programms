import numpy as np

# INDEXING AND SLICING 

arr = np.array([1,2,3,4,5,6,7,8,9,10])
print("Original array:", arr)
print("basic slicing : ", arr[2:7])
print("with step ; ",arr[1:5:2])
print("negative indexing : ", arr[-5])
print("\n")
print("\n")
print("\n")

arr_2d = np.array([[1,2,3],
                   [4,5,6],
                   [7,8,9]])
print("specific eleement : ",arr_2d[1,2]) #row 1 col 2
print("\n")
print("specific row : ",arr_2d[1]) #row 1 all
print("\n")
print("specific col : ",arr_2d[:,1]) #all row col 1
print("\n")