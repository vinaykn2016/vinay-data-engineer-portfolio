from heapq import nlargest

n = [10,203,40,45,39,47,-8,-89]

largest = n[0]
nums = n

for i in range(0,len(nums)):
    if nums[i] > largest:
        largest = nums[i]
print(largest)

nlargest = n[0]

for i in range(0,len(nums)):
    nlargest = max(nlargest,nums[i])

print(nlargest)


###########Second largest###############

nums = [1,2,304,5,6,78,590,45,67]

largest = nums[0]
secLargest = 0

for i in range(0,len(nums)):
    largest = max(largest,nums[i])

for i in range(0,len(nums)):
    if nums[i]>secLargest and nums[i]!= largest:
        secLargest = nums[i]

print("largest: ",largest, "second_large:" , secLargest)

# optimal solution
olargest= nums[0]
oSeclargest = nums[0]
othirdlargest = nums[0]
for i in range(0,len(nums)):
    if nums[i] > olargest:
        othirdlargest = oSeclargest
        oSeclargest = olargest
        olargest = nums[i]
    elif nums[i] > oSeclargest and nums[i]!= olargest:
        oSeclargest = nums[i]
    elif nums[i] > othirdlargest and nums[i]!= oSeclargest and  nums[i]!= olargest:
        othirdlargest = nums[i]

print("optimal sol:",olargest , "secon:",oSeclargest,"third:",othirdlargest)


#################sorted array#

nums = [2,3,4,5,6]

def sorted(nums):
    for i in range(0,len(nums)-1):
        if nums[i] > nums[i+1]:
            return False
    return True
print("sorted or not",sorted(nums))