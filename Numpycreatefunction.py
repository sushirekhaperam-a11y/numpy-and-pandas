'''
    Using numpy.array() Function
    Using numpy.zeros() Function
    Using numpy.ones() Function
    Using numpy.arange() Function
    Using numpy.linspace() Function
    Using numpy.random.rand() Function
    Using numpy.empty() Function
    Using numpy.full() Function
'''
# Using the numpy.zeros() function filled with zeros
#The default value datatype is float
import numpy as np
a= np.zeros(5)
print(a)
a1 = np.zeros((3,4))
print(a1)
#Using the numpy.ones() function
a3 = np.ones(3)
print(a3)
a4 = np.ones((3,4))
print(a4)
#This numpy.arange() creates an array by generating the sequence of numbers based on the
#It is similar to the python built in range function
# using the numpy.arange() function
r = np.arange(1,10,2)
print(r)

#Using numpy.linspace() Function
#Linespace() is used to generate the evenly spaced numbers over a specified interval
# In endpoint is false the number is excluded
l = np.linspace(1,10,num=5,endpoint=True)
print(l)
l1 = np.linspace(1,10,num=5,endpoint=False)
print(l1)
#Using numpy.random.rand() Function
#generate an array of specified shape with random values between 0 and 1
# If no argument is provided , it will return the single random float value
random1= np.random.rand(5)
print(random1)
random2 =np.random.rand(3,4)
print(random2)
random3 =np.random.rand(2,3,4)
print(random3)
# Using numpy.empty() Function
# This function initializes an array without initializing its elements
#The content of the array is arbitary and may vary
e = np.empty(5)
print(e)
e1 = np.empty((3,4))
print(e1)
#Using numpy.full() Function
# filled entirely with tha 3 values
f1 = np.full(4,3)
print(f1)
f2 = np.full([2,3],5)
print(f2)
#numpy.eye()
# This is used to create the ones on the diagonal and zeroes and the other position
identity_matrix = np.eye(3)
print(identity_matrix)
#numpy.identity() - This is used to generate the square  identity matrix
identity_matrix = np.identity(5)
print(identity_matrix)
#numpy.diag() - This is used to extract the diagonal elements
matrix = np.array([[10,20,30],[40,50,60],[70,80,90]])
print("Original matrix",matrix)
diagonal_elements = np.diag(matrix)
print(diagonal_elements)
