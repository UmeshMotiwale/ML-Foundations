import numpy as np

#ALl zeros
a = np.zeros((2,3))      # 4,5 is shape
#print(a)

#All Ones
b = np.ones((2,3))
#print(b)

#ALL any number
c = np.full((2,3), 99)   # shape and value
#print(c)

a = np.array([[1,2], [2,3]])
#print(a)

z = np.full_like(a,4)     #(shape like a and value)
#print(z)

#random decimal values
d = np.random.rand(2,3)   #random value between 0 and 1
#print(d)

e = np.random.random_sample(b.shape)
#print(e)

#random integer values
g = np.random.randint(0,2,a.shape)
#print(g)

f = np.identity(5)
#print(f)

arr = np.array([[1,2,3]])
o = np.repeat(arr,3, axis = 0)
#print(o)


#Example
q = np.ones((5,5))
#print(q)
w = np.zeros((3,3))
w[1,1] = 9
#print(w)
q[1:4,1:4] = w
#print(q)


#### BE CAREFUL WHILE COPYING ARRAY! 
a = np.array([2,3,4])
b = a.copy()                         #Otherwise numpy assume b is pointing to a
b[0] = 5
#print(b)