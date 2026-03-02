
import numpy as np
import pandas as pd
#Create a DataFrame containing missing (Non e /NaN) values.
data ={
    "Name":["sunil",None,"varsha"],
    "age":[np.nan,20,20]
}
df = pd.DataFrame(data)
print(data)
drop_na= df.dropna()
print(drop_na)
#Detect missing values using appropriate function.
data ={
    "Name":["sunil",None,"varsha"],
    "age":[np.nan,20,20]
}
df = pd.DataFrame(data)
print(data)
drop_na= df.isnull()
print(drop_na)
#Replace missing values with 0.
data ={
    "Name":["sunil",None,"varsha"],
    "age":[np.nan,20,20]
}
df = pd.DataFrame(data)
df = df.fillna(0)
print(df)
#Drop rows containing missing values.
data ={
    "Name":["sunil",None,"varsha"],
    "age":[np.nan,20,20]
}
df = pd.DataFrame(data)
print(data)
drop_na= df.dropna()
print(drop_na)
#sort the DataFrame by Age in ascending order.
data ={
    "Name":["sunil","praveen","varsha"],
    "age":[20,19,23]
}
df = pd.DataFrame(data)
ascen = df.sort_values(by=["age"],ascending=True)
#Sort the DataFrame by Salary in descending order.
data ={
    "Name":["sunil","praveen","varsha"],
    "age":[20,23,19]
}
df = pd.DataFrame(data)
desc = df.sort_values(by=["age"],ascending=False)
#Perform groupby on Department and find average Salary per department.
data ={
    "Name":["sunil","praveen","varsha"],
    "age":[20,23,19],
    "salary":[40000,60000,50000],
    "department":["ca","eng","eng"]
}
df = pd.DataFrame(data)
group = df.groupby("department")["salary"].mean()
print(group)
#Find total Salary per department using groupby.
data ={
    "Name":["sunil","praveen","varsha"],
    "age":[20,23,19],
    "salary":[40000,60000,50000],
    "department":["ca","eng","eng"]
}
df = pd.DataFrame(data)
group = df.groupby("department")["salary"].sum()
print(group)
#Filter employees where Age > 25 AND City = 'Bangalore'.
data = {
    "city":["bangalore","chennai","bangalore","ap"],
    "age":[25,45,67,45]
}
df = pd.DataFrame(data)
filtered = df[(df["city"]=="bangalore" )& (df["age"] > 25)]
print(filtered)
#Create a new column 'Tax' which is 1 0% of Salary using apply().
data ={
    "Name":["sunil","praveen","varsha"],
    "age":[20,23,19],
    "salary":[40000,60000,50000]
}
df = pd.DataFrame(data)
df["Tax"] =df["salary"] * 0.10
print(df)