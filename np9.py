import numpy as np
# vectorise data operations using numpy
arr=np.random.rand(3,3)
print("Original array:\n", arr)
np.save('array_data.npy', arr)  #save array to file
loaded_arr = np.load('array_data.npy') #load array from file