##Missing Number##

arr = [1,1,2,3,5,6]
actual = 0
expected = 0

for i in arr:
    actual += i

for i in range(min(arr),max(arr)+1):
    expected += i

mn = expected - actual
print("missing num :",mn)

d = {}

for i in arr:
    d[i] = 1
print(d)
for i in range(min(arr),max(arr)+1):
    if i not in d:
        print(i)

#######Anagram###

s1 = "listens"
s2 = "silent"
d={}
d2 = {}
for i in s1:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1
print(d)
for i in s2:
    if i in d2:
        d2[i] += 1
    else:
        d2[i] = 1
print(d2)

if d == d2:
    print("anagram")
else:
    print("not anagram")

## Time complexity for i in d o(n),if i in d o(1) ==> o(n)
##space complexity o(n)

###########Merge Dictionariy

d1 = {"a":10,"b":20}
d2 = {"b":30,"c":40}

for k,v in d2.items():
    if k in d1:
        d1[k] += v
    else:
        d1[k] = v
print(d1)

d3={}
for k,v in d1.items():
    d3[k]=v

for k,v in d2.items():
    if k in d3:
        d3[k] += v
    else:
        d3[k] = v
print(d3)

###Find duplicate elements

arr = [1,2,3,3,4,4,2,5]

dup = []
exp = []

for i in arr:
    if i in exp:
        dup.append(i)
    else:
        exp.append(i)

print(exp)
print(dup)

##Time complexity for i in arr,if i in exp,o(n),o(n)==>o(n)
##space complexity -->dup[],exp[]--> o(n)
