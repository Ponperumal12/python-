"""s = "Ponperumal"
print(s[::-1])"""

"""s = input("Enter a String:")
r = s[::-1]
if s == r:
    print("palindrome")
else:
    print("not")"""


"""s = input("Enter a String:")
s =s.lower()
count  = 0
for i in s:
    if i in "aeiou":
        count +=1
print("Vowels:", count)
print("consonent:",len(s)-count)"""

"""nums = list(map(int,input("Enter the numbers:").split()))
s = sorted(set())
print(s[-2])

s = sorted(set(nums))
print(s)
 
"""

m = [1,2,3,2,1,4,3]
new = []

for i in m:
    if i not in new:
        new.append(i)
print(new)