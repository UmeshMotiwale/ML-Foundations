import numpy as np

a = np.array([[1,2,3,4],[5,6,7,8]])
#print(a)

b = a.reshape((2,2,2))
#print(b)

#Vertically stacking vectors
v1 = np.array([1,2,3,4])
v2 = np.array([5,6,7,8])
#print(np.vstack([v1,v2,v1,v2]))

#Horizontal stacking vectors
print(np.hstack([v1,v2]))