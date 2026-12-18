import numpy as np

filedata = np.genfromtxt('data.txt', delimiter= ',')   #delimiter is the separator inside data.txt
#print(filedata.astype('int32'))

#Boolean Masking and Advanced Indexing
#print(filedata[filedata>50])

#print(np.any(filedata>50, axis = 1))
#print(np.all(filedata>50, axis = 0))     #axis 0 is veritical and axis 1 is horizontal

#print(((filedata>50) & (filedata<100)))
a = np.array([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15],[16,17,18,19,20],[21,22,23,24,25],[26,27,28,29,30]])
#print(a[2:4,0:2])  

#print(a[[0,1,2,3],[1,2,3,4]])    ##List
#print(np.vstack([a[0:1,3:5],a[4:7,3:5]]))
print(a[[0,4,5],3:])
 