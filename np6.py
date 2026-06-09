import numpy as np


# adding and removing data 
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
combined = np.concatenate((arr1,arr2)) #pass array as tuple
print("Combined array:", combined)
print("\n")

# array compatibility 
a = np.array([1,2,3])
b = np.array([4,5,6])
c = np.array([7,8,9])
print("compatibility shape :",a.shape==b.shape)
print("\n")

# adding row 
arr=np.array([[1,2,3],[4,5,6]])
new_row=np.array([[7,8,9]])
new_col = np.array([[10],[11]])
with_new_row = np.vstack((arr,new_row))
print("original array:\n", arr)
print("Array with new row:\n", with_new_row)
with_new_col = np.hstack((arr,new_col))
print("Array with new column:\n", with_new_col)
print("\n")

# removing row and col
arr=np.array([1,2,3,4,5,6,7,8,9])
deleted = np.delete(arr,2) #delete index 2
print(deleted) #not deleted element but whole array without index 2
print("\n")


