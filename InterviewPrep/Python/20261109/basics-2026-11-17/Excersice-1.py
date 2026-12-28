##Iterable
nums = [1,2,3]

for i in nums:
    print(i)

##iterator

it = iter(nums)
print(next(it))

nums = [1,2,3]
it = iter(nums)

def nums():
    return [1,2,3]


arr = [1,2,3,2,4,5,1]
seen = []
dup = []

for i in arr:
    if i in seen:
        dup.append(i)
    else:
        seen.append(i)
print(seen)
print(dup)

i = [2,3,4,6,7,8]

def two_sum(num,target):
    mp = {}
    for i ,num in enumerate(num):
        diff = target - num
        if diff in mp:
            return [mp[diff],i]
        mp[num] = i

a,b = two_sum(i,10)
print(a,b)

def two_sum(num,target):
    mp = {}
    for i ,num in enumerate(num):
        diff = target - num
        if diff in mp:
            return [diff,num]
        mp[num] = True

a,b = two_sum(i,10)
print(a,b)

