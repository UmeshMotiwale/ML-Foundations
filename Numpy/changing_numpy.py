import numpy as np

a = np.array([[1,2,3,4,5,6,7],
              [8,9,10,11,12,13,14]])

#Get a specific element
#print(a[1,5])

#get a specific column and row
#print (a[:,1], a[1,:])

#get a fancy   [start:end:stepsize]
#print (a[1,1:6:2])

b = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])   #3d example
#print(b[:,1,:])    #Get specific element (work outside in)