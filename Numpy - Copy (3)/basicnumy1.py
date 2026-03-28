lis=[1,2,3,4,5]
print(lis)    # doesn't store data efficently!

import numpy as np
nparry=np.array([1,2,3,4,5,6])  #store the data efficently
print(nparry)

#array ==> collection of data in organised way
  #creating an array
#syntax==> np.array([ele1,ele2,ele3])
arr = np.array([3,6,9,12,15])
print(arr)
print(arr.dtype)    #dtype ==> show the data type of element in array
# all the elements must be zero in an array 
arr1= np.zeros((2,3))  #remember the inner brackets
print(arr1)         # np.zeros((shape))
# if u want all the elements to be ones 
arr2 = np.ones((3,4,5))  
print(arr2)       #np.ones((shape))
#if u want any array to satrt with specific number 
arr3= np.full((3,4),4)  # np.full((shape),val u wanna start)
print(arr3)
#creating a sequence of number  in array!
arr4=np.arange(1,101,2)
print(arr4)                     
#creating a identity matrics  
arr5 = np.eye(2,3)
print(arr5)



