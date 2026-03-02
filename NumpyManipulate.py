import numpy as np
#reshape()
arr = np.arange(1,7)
print(arr)
reshaped = arr.reshape(2,3)
print(reshaped)
#flat() - returns the 1D iterator over the array
arr = np.array([[1,2],[3,4]])
for x in arr.flat:
    print(x)
#flatten() - Returns the copy of the array collapsed into the one dimensional
arr = np.array([[1,2],[3,4]])
print(arr)
flatten = arr.flatten()
print(flatten)
#ravel() - returns the flatten
arr = np.array([[1,2],[3,4]])
print(arr)
ravel = arr.ravel()
print(ravel)
#pad() - Returns the padded array with shape increased according to pad width
arr = np.array([1,2,3,4])
padded = np.pad(arr,3,'constant')
print(padded)

''' Transpose operations
1   transpose
Permutes the dimensions of an array
2   ndarray.T
 as self.transpose()
3   rollaxis
Rolls the specified axis backwards
4   swapaxes
Interchanges the two axes of an array
5   moveaxis()
Move axes of an array to new positions
'''

#1  transpose
# reorders the dimensions of an array.
# rows will become the columns

arr = np.array([[1,2,3],[4,5,6]])
print(arr)
transpose = arr.transpose()
print(transpose)

#2 ndarray.T
arr = np.array([[1,2,3],[4,5,6]])
print(arr)
transpose = arr.T
print(transpose)

#rollaxis - Rolls the specified axis backwards

arr = np.zeros((2,3,4))
print(arr)

# 2 is the blocks - axis 0
# 3 - rows - axis 1
# 4 columns - axis 2

#(0,1 ,2) - (2,3,4)
#(2,0,1) - (4,2,3)

#arr[block][row][column]

new_arr = np.rollaxis(arr, 2)
print(new_arr)

#swapaxes() - Interchanges two axes of an array.
#$Axis 0 and Axis 2 swapped.
arr = np.zeros((2,3,4))
print(arr)

new_arr = np.swapaxes(arr, 0 , 2)
print(new_arr)
# (4 3, 2)

#moveaxis() - Moves specified axes to new positions.
arr = np.zeros((2,3,4))
print(arr)
new_arr = np.moveaxis(arr, 0, -1)
print(new_arr)
# (3 ,4 2)
# Joining the 2 arrays
a = np.array([[1,2],[3,4]])
b = np.array([[5,6],[7,8]])
print(np.concatenate((a,b),axis =0))
print(np.concatenate((a,b),axis =1))
#Stack() - join the arrays along the new axis
#add the new dimension
#all arrays must have same shape
a = np.array([[1,2],[3,4]])
b = np.array([[5,6],[7,8]])
print(np.stack((a,b),axis =0))
print(np.concatenate((a,b),axis =1))
#hstack() - Stack arrays horizontally(Column wise)
a = np.array([[1,2,3],[4,5,6]])
b =np.array([[7,8,9],[2,3,4]])
print(np.hstack((a,b)))
#vstack()-stack arrays vertically(row-wise)
a = np.array([[1,2,3],[4,5,6]])
b =np.array([[7,8,9],[2,3,4]])
print(np.vstack((a,b)))
#column_stack() - stack 1D arrays as columns into 2D arrays
a = np.array([[1,2,3],[4,5,6]])
b =np.array([[7,8,9],[2,3,4]])
print(np.column_stack((a,b)))
# row_stack is same as the vstack
#spliting of arrays
#split() - split the array into the multiple sub arrays based on axis
#array must be equally divisible
arr =np.array([1,2,3,4,5,6])
r = np.split(arr,3)
print(r)
#hsplit- split column wise
arr =np.array([[1,2,3,4],[5,6,7,8]])
r =np.hsplit(arr,2)
print(r)
#vsplit  - split row wise
arr = np.array([[1,2],[3,4],[5,6],[7,8]])
r = np.vsplit(arr,2)
print(r)
# array_split() - split into the sub arrays not based on the axis
a = np.array([1,2,3,4,5])
r = np.array_split(a,3)
print(r)
#Adding/removing the elements
#resize() - Returns a new array with specified shape
arr = np.array([[1,2,3,4]])
r = np.resize(arr,(2,3))
print(r)
#append()- add the values at the end of the array
arr = np.array([1,2,3,4])
r = np.append(arr,(4,5))
print(r)
#2D array
arr = np.array([[1,2],[3,4],[5,6]])
a = np.array([[7,8]])
r = np.append(arr,a,axis=0)
print(r)
#Delete() - delete the values at the specific index
arr = np.array([1,2,3,4,5,6])
r = np.delete(arr,4)
print(r)
#unique() - it gives the unique elements
arr = np.array([1,2,3,3,2,4,5,4,3])
print(np.unique(arr))
#Repeating elements
#repeat() - repeat the each element of the array a specified number of times
#Each element is repeated thrice
arr = np.array([1,2,3])
print(np.repeat(arr,3))
# Different repeat for each elements
arr = np.array([1,2,3])
print(np.repeat(arr,[1,2,3]))
#Repeat the 2D array
arr = np.array([[1,2],[3,4]])
print(np.repeat(arr,2,axis=0))
#tile()-the input array that will be repeated
arr = np.array([1,2,3,4,5,6])
r = np.tile(arr,3)
print("Original array",arr)
print("titled_array",r)

#Rearranging the elements
#flip() - reverse the order of the elements  along the given axis
#axis = none ,reverse the entire flatten
#axis =0 reverse along the rows
#axis =1 reverse along the columns
arr = np.array([1,2,3,4,5,6])
print(np.flip(arr))
#2D array
arr1 = np.array([[1,2],
                 [3,5]])
print(np.flip(arr1))
print(np.flip(arr1,axis=0))
print(np.flip(arr1,axis=1))
#fliplr() - flip left to right(axis=1)
arr2 = np.array([[1,2,3],[4,5,6]])
print(np.fliplr(arr2))
#flipud() - flip up and down (axis=0)
print(np.flipud(arr2))
#roll() - rotates the elements along the axis
arr3 =np.array([[1,2,3],[4,5,6]])
print(np.roll(arr3,2,axis=None))

#Sorting and Searching
#sort() - Returns the sorted copy of the array
arr = np.array([1,5,6,8,4,3,9])
print(np.sort(arr))
#argsort() - Returns the indicies that would sort the array return the index position
arr =np.array([1,3,6,2,8,4,9])
print(np.sort(arr))
print(np.argsort(arr))
#lexsort() - Used for sorting for multiple columns(like sorting lastname then first name)
#sort by a first
#sort b by then
#sorting happens from right to left
a = np.array([1,0,1,0])
b=np.array([0,1,0,1])
result = np.lexsort((b,a))
print(result)