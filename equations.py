import numpy as np
def linearEquation(a,b,x):
    return a*x+b

def quatraticEquation(a,b,c,x):
    return a*(x**2)+b*x+c

def main():
    print("Equation Solver Using NumPy")
    print("1. Solve Linear Equation\n2. Quatratic Formula")
    choice=input("Enter Your Choice (1/2)")
    if choice==1:
        i