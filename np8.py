import numpy as np
a=np.linspace(0,50,num=5)
print(a)
#multiplcation of vector
v1 = np.array([1,2,3])
v2 = np.array([1,2,3])
result = v1 * v2
print("Vector multiplication:", result)     
result2= np.dot(v1,v2)
print("Dot product:", result2)
angle= np.arccos(np.dot(v1,v2)/(np.linalg.norm(v1)*np.linalg.norm(v2)))
print("Angle between v1 and v2 in radians:", angle)