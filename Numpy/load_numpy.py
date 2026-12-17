import numpy as np

a = np.array([1,2,3], dtype = 'int32')
#print(a)

b = np.array([[1,2,3],[5,3,4]])
#print(b)

#print(b.ndim)                   #get dimension
#print(b.shape)                  #get shape
#print(a.dtype)                  #get type
#print(a.itemsize)
#print(b.size)                   #total_size = itemsize*size
#print(a.nbytes)                 #total_size