import numpy as np

arr1=np.array([1,2,3,4,5])
arr1+=2
print(arr1)

arr2=np.array([1,2,3,4,5])
arr3=np.array([6,7,8,9,10])

print(arr2+arr3)
print(arr2-arr3)
print(arr2*arr3)
print(arr2/arr3)

A=np.array([[1,2,3],[4,5,6],[7,8,9]])
B=np.array([[10,11,12],[13,14,15],[16,17,18]])
matrix_add=A+B
print(matrix_add)

matrix_sub=A-B
print(matrix_sub)

matrix_mul=A*B
print(matrix_mul)

matrix_div=A//B
print(matrix_div)

add_func=np.add(A,B)
print(add_func)