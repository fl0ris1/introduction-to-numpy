'''
Date - Jul 5, 2026
Lesson name - Introduction to NumPY 1
Homework: List vs NumPy Array Comparison
Objective: Understand why NumPy arrays are preferred for numerical computation.

Task:
1. Create a Python list and a NumPy array with numbers from 1 to 10. |
2. Multiply both by 2. |
3. Observe and write down the difference in output.
4. Try adding two lists vs. adding two NumPy arrays.'''

import numpy as np

#creating list/array
python_list=[1,2,3,4,5,6,7,8,9,10]
np_array=np.array(python_list)

#printing list/array *2
print(f"This is a list multiplied by 2: {python_list*2}") #prints the same list twice as one list
print(f"This is an array multiplied by 2: {np_array*2}") #prints the array, but every element is multiplied by 2

#adding two lists/arrays
print(f"\nThis is adding two lists together: {python_list+python_list}") #prints the same list the amount of times added as one list
print(f"This is adding two arrays together: {np_array+np_array}") #prints every corresponding element added with eachother 