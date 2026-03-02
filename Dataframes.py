#create data frames from list of dictionaries
import pandas as pd
data = [
    {'name':'sunil','age':20},
    {'name':'varsha','age':20}
]
df = pd.DataFrame(data)
print(df)
#create the dataframe from the dictionary of series
s1 = pd.Series([1,2,3])
s2 = pd.Series([4,5,6])
df = pd.DataFrame({'A':s1,'B':s2})
print(df)
#create the dataframe from numpy array
import numpy as np
arr =np.array([[1,2],[3,4],[5,6]])
df = pd.DataFrame(arr,columns=['A','B'])
print(df)
# create the Excel file
df = pd.read_excel('Details.xlsx')
print(df)
#create the dataframe of the custom index
data ={
    "Name":['sunil','varsha'],
    "age":[20,20]
}
df = pd.DataFrame(data,index=["emp1",'emp2'])
print(df)