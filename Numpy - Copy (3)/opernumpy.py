#shape and size checking

import  numpy as np
arr = np.array([[1,3,6],[2,4,6]])

print(arr.shape)    #prints shape of the array!
print(arr.size)     #print th size (no  of elements  in array) of the array!
print(arr.ndim)    #print the  number of dimensions of array!
print(arr.dtype)  #print the data tpye of ele of array
print(arr.astype(float))  #change the type of the array   

#arethamatic  operation of array

print(arr+2)   #add given number to all ele in array
print(arr-1)  #substract given num from all ele in array
print(arr*4) #multiply given num with array
print(arr/2) #div array by given number  
print(arr**2) #raise the given power to an array
print(arr%2)  #find the mod with given num  

#Aggragation function

arr1 = np.array([[2,3,6],
                 [4,6,9]])
print(np.sum(arr1))
print(np.mean(arr1))
print(np.max(arr1))
print(np.min(arr1))
print(np.std(arr1))   #standard deviation
print(np.var(arr1))   #variance        
                               