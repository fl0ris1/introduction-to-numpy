import numpy as np

#convert a list into a numpy array
a=[1,2,3,4,5]
arr=np.array(a)
print(arr)

#convert a tuple into a numpy array using asarray
b=(1,2,3,7,9)
arr2=np.asarray(b)
print(arr2)

#sort a numpy array
arr3=np.array([6,4,2,7,8])
sorted_arr=np.sort(arr3)
print(f"The sorted array is: {sorted_arr}")