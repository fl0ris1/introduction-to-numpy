import numpy as np

list1=[1,2,3]
list2=[4,5,6]
list3=[7,8,9]
#create multidimensional array
arr1=np.array([list1,
               list2,
               list3])

print(f"Multidimensional array: \n{arr1}")


#find the shape of the multidimensional array
arr2=np.array([[11,12,13],
               [14,15,16],
               [17,18,19]])

print(f"The shape of the array: {arr2.shape}")


#array indexing
arr3=np.array([1,2,3,4,5])
print(arr3[2])
print(arr3[-2])

arr4=np.array([[21,22,23],
               [24,25,26],
               [27,28,29]])

print(arr4[1,2])

print(arr4[2,1])