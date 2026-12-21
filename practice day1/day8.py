import numpy as np

'''marks = np.array([85,72,90,65,95])

print("AVERAGE MARKS :",marks.mean())
print("MAXIMUM MARKS :",marks.max())
print("MINIMUM MARKS :", marks.min())
print("HIGHEST MARKS POSITION :",marks.argmax()+1)
result = marks[marks>80]
print(result)'''

'''salary = np.array([20000,35000,45000,25000,60000,30000])
high_Salary = salary[salary>30000]
print(high_Salary)
res = salary[(salary >= 25000) & (salary <= 45000)]
print(res)
inc = salary*0.1
print(salary+inc)
rep = np.where(salary<30000,30000,salary)
print(rep)'''


'''sales = np.array([
    [1000, 2000, 1500],
    [3000, 2500, 2000],
    [4000, 3500, 3000],
    [1500, 2000, 2500]
])

print("TOTAL SALES : ",np.sum(sales))
product = np.sum(sales,axis=0)
print("PRODUCT WISE SALES :", product)
day = np.sum(sales,axis=1)
print("DAY WISE SALES :",day )
print(np.argmax(day)+1)
print(np.mean(sales,axis = 0))'''



'''data = np.array([
    [10, 20, 30],
    [40, np.nan, 60],
    [70, 80, np.nan]
])

missing = np.isnan(data)
print(missing)
print(np.sum(missing))

cm = np.nanmean(data,axis =0)
print(cm)

c = np.mean(data,axis =0)
print(c)


cd = np.where(np.isnan(data),cm,data)
print(cd)


data[np.isnan(data)] = np.nanmean(data)
print(data)'''

X = np.array([[1,2],[3,4],[5,6]])
W = np.array([[0.5,0.2],[0.3,0.8]])
B = np.array([0.1,0.2])

result = np.dot(X,W)
print(result)
output = result + B
print(output)
f_out = np.maximum(0,output)
print(f_out)

