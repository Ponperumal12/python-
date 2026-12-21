"""name = input("Enter Your Name:")
age = int (input("Enter Your Age:"))
mark_percent = float(input("Enter the matk percentage:"))
isstudent = bool(input("Are You Student:"))

print(name)
print(age)
print(mark_percent)
print(isstudent)


print(type(name))
print(type(age))
print(type(mark_percent))
print(type(isstudent))

print(f"Hello {name}, you are {age} years old")"""

"""a,b.c = map(int,input("Enter three numbers:").split())
print(a)"""

"""num1 = int(input("Enter First Number:"))
num2 = int(input("Enter Second Number:"))
num3 = int(input("Enter Third Number:"))
total = num1 + num2 + num3
avg =total/3
print(total)
print(avg)"""

"""a,b,c= map(int,input("Enter the number:").split())
total = a + b + c
avg = total/3
print(total)
print(avg)"""

"""num = "250"
floa = "45.75"
print(int(num))
print(float(floa))
num2 = 100
print(str(num2))

"""
"""
a = 10
b = 3
print(a==b)"""



"""num = int(input("Enter the Number:"))
num = abs(num)
fact = 1

while num > 0:
    fact *= num
    num -= 1
print(fact)"""

"""word = input("Enter the Word:")
print(len(word))
print(word.upper())
print(word.lower())
print(len(word.split()))
print(word[::-1])"""


"""num = [85,72,90,65,88,72]
total = 0
for i in num:
    total += i
avg = total/len(num)
print(total)
print(avg)
print(max(num))
print(min(num))
print(len(num))"""

"""numbers = [4,7,4,2,9,7,10,3,2]
nums = []
for x in numbers:
    if x not in nums:
        nums.append(x)
print(nums)
even = []
odd = []
for i in nums:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(even)
print(odd)
"""

a = {1,2,3,4,5}
b = {4,5,6,7,8}

print("Union:",a|b)
print("intersection:",a&b)
print(a-b)
print(b-a)
print(a^b)
