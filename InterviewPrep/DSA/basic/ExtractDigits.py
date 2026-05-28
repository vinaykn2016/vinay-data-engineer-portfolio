# This is a time complexity and space complexity prblms
from pandas.io.formats.format import return_docstring

# 1.Count the number of digits

n=54328
num = n
count = 0

while num > 0:
    count+= 1
    num = num // 10
print("n size is :" ,count)

# TC = Olog10(n)
# Sc = o(1)
# 2.Check Palindrome

n = 12343
num = n
res =0

while num > 0:
    dig = num % 10
    res = res * 10 + dig
    num = num // 10

print("reverse the number :" ,res)

# TC = O log10(n)
# SC = O (1)

# if it is for negative number
n= -54321
res1 = 0

sign = -1 if n <0 else 1
num = abs(n)

while num > 0:
    digit = num % 10
    res1 = res1 * 10 + digit
    num = num // 10
print ("reverse the negative number ", sign * res1)

if num == res1:
    print("palindrome")
else:
    print("not palindrome")

# Check if number is armstrong number

n= 345343
total = 0
nod = len(str(n))
num = n

while num>0:
    digit = num % 10
    total += digit**nod
    num = num // 10
print("armstron number ",total)
if n == total:
    print("its armstrong number")
else:
    print("not an armstron number")

# Time complexity will O log10(n)
# Space Complexity will O(1)

# 4.Print all the factorial numbers that are divisible
from math import sqrt

num = 36
res = []
# Brute force method

for i in range(1,num+1):
    if num % i == 0:
        res.append(i)
print("brute",res)

# Better Solution
bres = []
for i in range(1,int(num/2) + 1):
    if num % i == 0:
        bres.append(i)
bres.append(num)
print("better",bres)

# Optimal Solution
ores = []
for i in range(1,int(sqrt(num) + 1)):
    if num % i == 0:
        ores.append(i)
    if num % i != i:
        ores.append(int(num//i))
print("ores",ores.sort())

# Tc :-o(sqrt(n) + o n log n)
# Sc :- o(k)

# 5: Store the frequ in dictionary

nums = [5,5,3,5,3,51,3,1,4,3,5]
resdict = {}

for i in nums:
    if i in resdict:
        resdict[i]+= 1
    else:
        resdict[i] = 1
print("frequency map", resdict)

# Tc = O(n)
# Sc = O(n)

hashmap = dict()

for i in nums:
    hashmap[i] = hashmap.get(i,0)+1
print("hashmap",hashmap)

