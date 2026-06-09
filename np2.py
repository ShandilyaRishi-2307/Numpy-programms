import numpy as np

# zeros array
zeros_array = np.zeros((3, 4))
print("Zeros Array:\n", zeros_array)

# ones array 
ones_array = np.ones((2, 5))
print("Ones Array:\n", ones_array)

# full array 
full_array = np.full((3, 3), 7) #first dimension then value
print("Full Array:\n", full_array)

# random array 
random = np.random.random((2, 2))
print("Random Array:\n", random)

# sequence array 
sequence = np.arange(10, 21, 2) #start, stop, step
print("Sequence Array:\n", sequence)