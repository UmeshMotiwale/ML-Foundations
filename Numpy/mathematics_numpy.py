import numpy as np

d = np.array ([1,2,3,4])
#print(a +2)
#print(np.sin(a))

## Linear_Algebra
a = np.ones((2,3))
b = np.full((3,2) , 2)
c = np.matmul(a,b)
#print(c)


#Find the determinant
s = np.identity(6)
print(np.linalg.det(s))

#Reference doc:  https://numpy.org/doc/stable/reference/routines.linalg.html


