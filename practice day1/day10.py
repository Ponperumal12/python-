arr = [10,20,30,40,50,60,70,80]
for i in range(len(arr)):
    if i % 2 == 0:
        print(arr[i])
arr = [1,2,0,3,4,5]
j=0
for i in range (len(arr)):
    if arr[i]==0:
        arr[j],arr[i]=arr[i],arr[j]
        j+=1
print(arr)

arr = [1, 2, 0, 3, 4, 5]

j = 0

for i in range(len(arr)):
    if arr[i] == 0:
        zero = arr.pop(i)
        arr.insert(j, zero)
        j += 1

print(arr)

arr = [1, 2, 0, 3, 4, 5]
i=0
j=len(arr)-1
while i<j:
    arr[i],arr[j]=arr[j],arr[i]
    i+=1
    j-=1
    
print(arr)

arr = [1, 5, 6, 3, 7, 2]
print(max(arr))
print(min(arr))
maxi=0
mini=0
for i in range (len(arr)):
    if arr[maxi]<arr[i]:
        maxi = i

    if arr[mini]>arr[i]:
        mini = i
print(arr[maxi])
print(arr[mini])