"""nums = (1,2,3,4,5)
l,*m,f =nums
print(l)
print(m)
print(f)"""

"""num = (3,10,4,10,5,10,6,10)
print(num.count(10))"""

"""detail = ("ponperumal",19,"Python")
name,age,course = detail
print(detail)
print(name)
print(age)
print(course)"""

"""num = [1,23,5,3,1,2,4,2,1,2]
print(set(num))

a = {1,2,3,4,5}
b = {4,5,6,7,8}

print(a|b)
print(a&b)
print(a-b)
print(b-a)
print(a^b)"""

det = {1: "pon",2 : 19,3: "Python",4:90}
print(det.keys())
print(det.values())
print(det.items())
det["city"] = "chennai"
det[2] = 20
print(det.keys())
print(det.values())
print(det.items())


word = input("Enter the word:").lower()

fre = {}
for ch in word:
    if ch in fre:
        fre[ch] += 1
    else:
        fre[ch] = 1
print(fre)