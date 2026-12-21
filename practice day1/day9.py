import pandas as pd
import numpy as np
'''
Tasks:
1. Display the first three rows.
2. Find the total number of rows and columns.
3. Display only Name and Marks.
4. Find the average marks.
5. Find the student with the highest marks.
6. Find the average marks of each department.
Concepts: DataFrame, selection, describe, groupby.
data = {
    "Name": ["Arun", "Priya", "Kumar", "Ravi", "Divya"],
    "Age": [20, 21, 22, 20, 23],
    "Marks": [85, 90, 65, 75, 95],
    "Department": ["CSE", "IT", "ECE", "CSE", "IT"]
}

df = pd.DataFrame(data)
print(df.iloc[0:3])

row,column = df.shape
print(df.shape)
print("Total Rows:",row)
print("Total Columns:",column)
print(df.shape[0])
print(df.shape[1])

print(df[["Name","Marks"]])

avg = df["Marks"].mean()
print(avg)

high_mark = df["Marks"].max()
print("Highest Marks:",high_mark)

high =df["Marks"]==df["Marks"].max()
print(df[high])

avg_dept = df.groupby("Department")["Marks"].mean()
print(avg_dept)
'''
'''Tasks:
1. Find missing values in every column.
2. Count missing values.
3. Fill missing Age using mean.
4. Fill missing Salary using median.
5. Fill missing City using mode.
6. Remove duplicate records.
7. Verify whether any missing values remain.
data = {
    "Name": ["Arun", "Priya", "Kumar", "Ravi", "Arun"],
    "Age": [20, np.nan, 22, 21, 20],
    "Salary": [25000, 30000, np.nan, 35000, 25000],
    "City": ["Chennai", "Madurai", "Chennai", np.nan, "Chennai"]
}

df = pd.DataFrame(data)

miss = df.isnull()
print(miss)
count_miss = miss.sum()
print(count_miss)
total_mis =count_miss.sum()
print(total_mis)
df["Age"] = df["Age"].fillna(df["Age"].mean())
print(df["Age"])
df["Salary"] = df["Salary"].fillna(df["Salary"].median())
print(df["Salary"])
df["City"] = df["City"].fillna(df["City"].mode()[0])
print(df["City"])
dup = df.drop_duplicates()
print(dup)
print(df.isnull().values.any())'''

import pandas as pd

data = {
    "Employee_ID": [101, 102, 103, 104, 105],
    "Name": ["Arun", "Priya", "Kumar", "Divya", "Ravi"],
    "Department": ["IT", "HR", "Finance", "IT", "Marketing"],
    "Salary": [25000, 50000, 55000, 60000, 48000],
    "Experience": [2, 5, 7, 3, 4]
}

df = pd.DataFrame(data)

find = df["Salary"]>30000
print(df[find])

exp = df["Experience"]>3
print(df[exp])

avg_sal =df.groupby("Department")["Salary"].mean()
print(avg_sal)

high_sal = df.groupby("Department")["Salary"].max()
print(high_sal)
srt =df.sort_values("Salary",ascending=False)
print(srt)

df["Annual_salary"]=df["Salary"]*12
print(df)