import numpy as np
import time
# to indicate an array operations
a=np.array([1, 2, 3])
b=np.array([4, 5, 6])


# these are example of original array in python 
print("Array a:", a)
print("Array b:", b)
print("Addition of a and b:", a + b)  # element-wise addition
print("Subtraction of a and b:", a - b)  # element-wise subtraction
print("Multiplication of a and b:", a * b)  # element-wise multiplication
print("Multiplication of a and b:", b * 5)  # element-wise multiplication



# now representing 2d array 
a2d=np.array([[1, 2, 3], [4, 5, 6]])
b2d=np.array([[7, 8, 9], [10, 11, 12]])
print("2D Array a2d:\n", a2d)   
print("2D Array b2d:\n", b2d)




# for taking 1000 element in array by arange function 
start=time.time()
large_array = np.arange(1000)*2
print("Time taken to create multiply array:", time.time() - start)


# in list this is as 
start=time.time()
large_list = [i*2 for i in range(1000)]
print("Time taken to create multiply list:", time.time() - start)