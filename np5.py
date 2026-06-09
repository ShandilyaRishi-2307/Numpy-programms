import numpy as np

# sorting for 1d

unsorted_arr = np.array([3, 1, 4, 1, 5, 9, 2, 6, 5])
sorted_arr = np.sort(unsorted_arr)
print(sorted_arr)
print("\n")

# sorting for 2d 
unsorted_2d_array = np.array([[3,1],[1,2],[2,3]])
print("Original array :\n", unsorted_2d_array)
print("\n")
print("sorted by col :", np.sort(unsorted_2d_array, axis=0)) #sort by col
print("\n")
print("sorted by row :", np.sort(unsorted_2d_array, axis=1)) #sort by row
print("\n")
print("sort first row : ", np.sort(unsorted_2d_array[0])) #sort first row
print("\n")
print("sort first col : ", np.sort(unsorted_2d_array[:,0])) #sort first col


# filtering array 
num=np.array([1,2,3,4,5,6,7,8,9,10])
filtering=num[num%2==0] #filter even number 
print("Filtered even number :", filtering)
print("\n")

# filter with mask 
mask=num>3
print("numbrer greater than 3 are : ",num[mask])
print("\n")


# fancy indexing vs np.where 
indices=[1,3,5]
print(num[indices])
print("\n")

where_result = np.where(num > 3)
print(where_result)
print("\n")
print(num[where_result])
print("\n")

condition_arr = np.where(num>5, num*2,num)
print(condition_arr)
print("\n")

# like conditional statement
# if(num>5)
#      num*2
# else 
#       num
n=np.array([37])
result = np.where(n>35, "Pass", "Fail")
print(result)