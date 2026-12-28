## Reverse a String
##Brute force
s= "vinay"
a = ""

for i in s:
    a = i + a
print(a)

"""Dry run
v -> v
i -> iv
n -> niv

For every run it creates a new string concatenated with it,n,n-1,n-2 
so time complexit is o(n^2)
Space complexity is o(n) 
"""
##Optimized approach

s= "vinay"
arr = list(s)
left = 0
right = len(arr) -1

while left < right:
    arr[left],arr[right] = arr[right],arr[left]

    left += 1
    right -= 1
print("".join(arr))

###2 First Non Repeating Character
s = "appropriate"
d = {}

for i in s:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

for i in s:
    if d[i] == 1:
        print(i)

####2 a again
s = "aabbccddefggh"
print(s)

d = {}
for i in s:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1
for i in s:
    if d[i] == 1:
        print(i)
        break

##3rd One Frequency count

arr = [1,2,2,3,3,3,4]

d = {}

for i in arr:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

##time complexity for i in arr o(n)
##space complexity {dict arrays keep growing in size if input is differe} o(n)

##4th One Top N Frequent Elements

arr = [1,1,1,2,2,3,4,4,4,4]
d = {}
for i in arr:
    if i in d:
      d[i] += 1
    else:
        d[i] = 1

a = []
for k,v in d.items():
    a.append((k,v))

a.sort(key = lambda x:x[1],reverse=True)
print(a[:2])

###time complexity for i in arr o(n),if i in d o(1),a.sort() o(k log k) n * 1 * o(nlogn)
##space complext o(n)

##Q5 Remove Duplicates (Preserve Order)

arr = [1,3,2,1,5,2,9]

uorder = []
dup = []

for i in arr:
    if i in uorder:
        dup.append(i)
    else:
        uorder.append(i)

print(uorder)
print(dup)
##time for i in arr ,if in uorder ,o(n),o(1) o(n)
##space is o(n)