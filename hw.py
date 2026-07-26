import numpy as np

list1=[1,2,3,4,5,6,7,8,9,10]
arr1=np.array(list1)

for i in range(len(list1)):
    list1[i]+=5

print(list1)
arr1=np.add(arr1,5)

print(arr1)
arr1=np.multiply(arr1,3)

print(arr1)
arr1=np.subtract(arr1,2)
print(arr1)