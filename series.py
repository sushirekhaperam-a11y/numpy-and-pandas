#Pandas - high performance data manipulation and data analysis tool
# introduced in the year 2008 by Mckinnely
#data frame object
#series - One dimensional labeled homogeneous array , size is immutable
#Data frames - two dimensional labeled ,size is mutable tabular structure with potentially heterogeneously
#Create the series of Out of list
import pandas as pd
data = ['sunil','20','male','4']
df = pd.Series(data,index=['name','age','gender','rating'])
print(df)
# Create the series of custom index
a = [100,200,300]
df = pd.Series(a,index=['a','b','c'])
print(df)
# create the series of the dictionary
a = {'a':1,'b':2,'c':3}
df = pd.Series(a)
print(df)
#create an numpy array
import numpy as np
arr =np.array([5,10,15])
a = pd.Series(arr)
print(a)

#Create an empty series
a = pd.Series(dtype=float)
print(a)