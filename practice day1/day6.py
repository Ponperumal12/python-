#Find the sum of numbers from 1 to N.
'''N = int(input("Enter the Number:"))
tot = 0

for i in range(1,N+1):
    tot += i
print(tot)

tot = sum(range(1,N+1))
print(tot)

tot = N*(N+1)/2
print(tot)
   '''
#Check whether a number is prime.
'''N = int(input("Enter the Number:"))
if N<=1:
    print("Not Prime")
else:
    for i in range(2,N):
        if N%i == 0:
            print("Not Prime")
            break
        else:
            print("prime")
            break

if N > 1 and all(N%i != 0 for i in range(2,N)):
    print("prime")
else:
    print("Not Prime")'''

#Calculate the factorial of a number.


'''N = int(input("Enter the Number:"))
fact = 1
for i in range(N,0,-1):
   fact *= i
print(fact)

import math
print(math.factorial(N))'''

#Reverse an integer.
'''num = input("Enter the Number:")
print(int(num[::-1]))

N = int(num)
rev = 0
while N > 0:
    rem = N%10
    rev = rev*10 +rem
    N = N//10
print(rev)'''

#Check whether an integer is a palindrome.
'''
num = input("Enter the Number:")

a = int(num)
b = int(num[::-1])

if a == b:
    print("palindrome")
else:
    print("not palindrome")
c= a
rev = 0
while a > 0:
    rem = a%10
    rev = rev*10 +rem
    a = a//10
if c == rev:
    print("palindrome")
else:
    print("not palindrome")'''

#1. Find the largest and second-largest elements in a list.

'''nums = list(map(int,input("Enter the numbers").split()))
a=sorted(set(nums))
print(a[-1])
print(a[-2])

largest = max(nums)
nums.remove(largest)
second_largest = max(nums)

print("Largest =", largest)
print("Second Largest =", second_largest)'''

names = list(map(str.upper, input("Enter names: ").split()))
print(names)