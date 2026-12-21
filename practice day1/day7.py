'''name = input("Enter Your Name:")
age = int(input("Enter Your Age:"))
collage = input("Enter Your Collage:")
cgpa = float(input("Enter Your CGPA:"))
print(f"""My Name is {name} i am {age} years old My collage is {collage} and MY CGPA is {cgpa}""")
'''

'''num1 = int(input("Enter the first number:"))
num2 = int(input("Enter the second number:"))

num1,num2 = num2,num1

print(num1,num2)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

a = a + b
b = a - b
a = a - b

print("After swapping:")
print("a =", a)
print("b =", b)'''


'''num = "250"
add = int(num) + 50
print(add)
print(int(num)+50)

'''
'''
dec = float(input("Enter Decimal Number:"))
print(int(dec))
print(str(dec))
print(float(dec))'''
'''
tamil = input("Enter the mark:")
english = input("Enter the mark:")
math = input("Enter the mark:")
science = input("Enter the mark:")
social =input("Enter the mark:")


tamil = int(tamil)
english = int(english)
math = int(math)
science = int(science)
social = int(social)

total = tamil + english + math + science + social

print("Average:",total/5)'''

'''num1 = int(input("Enter the first number:"))
num2 = int(input("Enter the second number:"))

print("Add:",num1+num2)
print("sub:",num1-num2)
print("muul:",num1*num2)
print("dic:",num1/num2)
print("fldiv:",num1//num2)
print("mod:",num1%num2)
print("exp:",num1**num2)'''
'''
length = int(input("Enter the length:"))
breadth = int(input("Enter the width:"))
print("Area:",length*breadth)
print("perimeter:",2*(length+breadth))'''
'''
num1 = int(input("Enter the number:"))
check = num1%5==0 and num1%11==0
print(check)'''

'''num = int(input("Enter a number: "))

result = num % 5 == 0 and num % 11 == 0

print("Divisible by both 5 and 11" * result +
      "Not divisible by both 5 and 11" * (not result))'''

'''
a = int(input("Enter number:"))
b = int(input("Enter number:"))
c = int(input("Enter number:"))

if a > b and a > c:
    print(a)
elif b > a and b > c:
    print(b)
else:
    print(c)
'''
'''
for i in range (1,101):
    if i%2==0:
        print(i)
    else:
        continue'''
'''
num = int(input("Enter the number:"))

for i in range(1,11):
    print(i," * ", num , " = ", i*num)'''

'''num = int(input("Enter the number:"))
sum = 0
while num > 0:
    rem =num % 10
    sum =sum *10 + rem
    num = num // 10
print(sum)'''
'''
word = input("Enter the string:")
vowels = 0
con = 0
digit = 0
space = 0
for ch in word:
    if ch.lower() in "aeiou":
        vowels +=1
    elif ch.isalpha():
        con +=1
    elif ch.isdigit():
        digit +=1
    elif ch.isspace():
        space +=1
print(vowels)
print(con)
print(digit)
print(space)
'''
'''s = input("Enter a string: ")

freq = {}

for ch in s:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

for key, value in freq.items():
    print(key, ":", value)
'''

''''s = input("Enter a string: ")

freq = {}

for ch in s:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

print(freq)

s = input("Enter a string: ")

for ch in s:
    print(ch, ":", s.count(ch))'''


'''
nums = list(map(int,input("Enter the numbers:").split()))

largest = nums[0]
second = nums[0]

for num in nums:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num
print(largest)
print(second)'''

nums = list(map(int,input("Enter the numbers:").split()))
nu = []
for num in nums:
    if num not in nu:
        nu.append(num)
    else:
        continue
print(nu)
nu.sort()
print(nu)
