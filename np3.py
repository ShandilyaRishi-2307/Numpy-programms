import numpy as np

# vector matrix and tensor 
vector = np.array([1, 2, 3])
print("Vector:\n", vector)


matrix = np.array([[1, 2, 3],
                   [4, 5, 6]])
print("Matrix:\n", matrix)


tensor = np.array([[[1, 2],
                    [3, 4]]])
print("Tensor:\n", tensor)


# proprties of array [takes similar but you can put different type of data]
arr=np.array([[1, 2, 3], [4, 5, 6]])


# shape -->FOR ROW AND COL
print("Shape of array:", arr.shape)


# size --> total number of element
print("Size of array:", arr.size)


# ndim --> number of dimension
print("Number of dimensions:", arr.ndim)


# dtype --> data type of element
print("Data type of array elements:", arr.dtype)


# array reshaping 
arr=np.arange(12)
print("Original array:", arr)


reshaped_arr=arr.reshape((3, 4)) #make 3 row 4 col
print("Reshaped array (3x4):\n", reshaped_arr)


flattened_arr=reshaped_arr.flatten() #make 1d return a copy
print("Flattened array:", flattened_arr)


raveled_arr = reshaped_arr.ravel() #return view instead of copy
print("Raveled array:", raveled_arr)


# transspose of array 
transposed_arr=reshaped_arr.T
print("Transposed array:\n", transposed_arr)

