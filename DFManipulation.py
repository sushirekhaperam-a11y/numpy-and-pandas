'''

Creating data

Selecting data

Filtering data

Cleaning data

Transforming columns

Aggregating data

Merging datasets

Exporting results
'''
import numpy as np
#create the DFR using the dictionary
import pandas as pd

data = {
    "name":["sunil","varsha"],
    "age":[20,20],
    "salary":[60000,50000]
}
df = pd.DataFrame(data)
print(df)
#selecting the single data
print(df["age"])
#selecting the multiple data
print(df[["name","salary"]])
#select rows using the iloc or loc
print(df.loc[0:1])# includes the last one
print(df.iloc[0:1])#excludes the last one
#filtering based on conditions
data = {
    "name":["sunil","varsha","praveen"],
    "age":[20,20,23],
    "salary":[60000,50000,70000]
}
df = pd.DataFrame(data)
print(df)
filtered  =df[df["salary"] > 50000]
print(filtered)
filtered = df[df["salary"] <= 60000]
print(filtered)
#multiple conditions
filtered = df[(df["salary"]>50000)&(df["age"] > 20)]
print(filtered)
#adding or modifying the columns
data={
    "name":["sunil","varsha"],
    "salary":[50000,40000]
}
df = pd.DataFrame(data)
print(df)
# add the column
df["bonus"] = df["salary"]*0.10
print(df)
#modifying the data - increasing the salary
df["salary"] =df["salary"]+2000
print(df)

#sorting the data -ascending or descending

data = {
    "name":["sunil","varsha","praveen"],
    "age":[20,20,23],
    "salary":[60000,50000,70000]
}
df =pd.DataFrame(data)
print(df)
# sort the data in ascending order
#sort the salary in ascending order
sorted_df = df.sort_values(by=["salary"], ascending=True)
print(sorted_df)
#sort the salary in descending order
sorted_df = df.sort_values(by=["salary"], ascending=False)
print(sorted_df)
#Handling missing values
# Replace all missing values (Nan) in data frames with 0
import numpy as np
data ={
    "name":["sunil","varsha",None],
    "age":[20,np.nan,20]
}
df = pd.DataFrame(data)
print(df.isnull())
#Replace all the missing values(Nan,none,Nat) in data frames with 0
de_filled  = df.fillna(0)
print(de_filled)
#drop missing rows
data = {
    "name":["A","B","C"],
    "age":[20,30,None],
    "salary":[60000,None,50000]
}
df = pd.DataFrame(data)
print(df)
df_dropped = df.dropna()
print(df_dropped)
#Groupby aggregation
data ={
    "city":["delhi","chennai","ap","ap"],
    "salary":[20000,40000,60000,80000]
}
df= pd.DataFrame(data)
print(df)

#average salary
result = df.groupby("city")["salary"].mean()
print(result)
#Multiple Aggregation
result = df.groupby("city")["salary"].agg(["mean", "sum", "count"])
print(result)
#Merging dataframes
df1 = pd.DataFrame({
    "id":[1,2],
    "name":["sunil","'varsha"]
})
df2 = pd.DataFrame({
    "id":[1,2],
    "salary":[20000,30000]
})
merged = pd.merge(df1, df2, on="id", how ="inner")
print(merged)
#removing Duplicates
data = {
    "Name": ["Ram", "Sam", "Ram"],
    "Salary": [40000, 50000, 40000],
}
df = pd.DataFrame(data)
print("Before removing duplicates:")
print(df)
df = df.drop_duplicates()
print("After removing duplicates:")
print(df)





