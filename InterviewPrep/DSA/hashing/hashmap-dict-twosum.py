# Topic 1: Arrays & Hashing.
from xxsubtype import bench

# The core idea behind Hashing in coding interviews is simple: trade a little extra memory (dict or set)
# so you don't have to scan the array again and again. Instead of searching through a
# list one item at a time, a hash table lets you check if something exists in average $O(1)$ time.

# Step 1: How to Think Before Writing CodeAsk yourself three questions when you
# see an array or string problem:What am I looking for? Usually a pair,
# a duplicate, a frequency count, or items that share a pattern.What is the slow way?
# Checking every pair or every character against every other character.
# That usually takes $O(n^2)$ time.What can I remember as I walk once through the data?
# Store past values, counts, or indices in a dictionary ({}) or set (set()).

# 1.Excercise two sum
nums = [2, 11, 7, 15]
target = 26

def two_sum(nums:list[int],target:int)-> list[int]:
    d = {}

    for idx,val in enumerate(nums):
        diff = target - val
        if diff in d:
            return [d[diff] , idx]
        else:
            d[val] = idx
# Time: O(n) average for a single pass with O(1) dict lookups; Space: O(n) for the seen dictionary
d = two_sum(nums,target)
print(d)

#Excercise anagram
val1 = 'ate'
val2 = 'eat'

from collections import Counter

def check_anagram(val1:str,val2:str)->bool:

    if len(val1)!= len(val2):
        return False

    d={}
    d2 = {}
    for i in val1:
        if i in d:
            d[i]+=1
        else:
            d[i]=1

    for j in val2:
        if j in d2:
            d2[j]+=1
        else:
            d2[j]=1

    return d == d2


print(check_anagram(val1,val2))

# 3 Group Anagrams

def grp_anagram(strs:list[str])->list[list[str]]:
    groups = {}
    for s in strs:
        key = "".join(sorted(s))
        groups.setdefault(key,[]).append(s)

    return list(groups.values())

a = grp_anagram(strs=["ate","eat","tan","ant","tie","ties"])
print(a)

# 4. is having valid parenthesis

def is_parenthesis(val):
    stack = []
    pairs = {"[","]","(",")","{","}"}
    for ch in val:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
            else:
                stack.append(ch)
    return len(stack) == 0

val = "{)][])}{"
print(is_parenthesis(val))

#5 Non-repetitive or unique character

def non_rep(s:str):
    d = {}
    for i in s:
        if i in d:
            d[i]+= 1
        else:
            d[i] = 1

    for i,v in enumerate(s):
        if d[v] == 1:
            return v

    return -1

d = non_rep("abcdkeabf")
print(d)


#5.Longest sliding window,with streak

def long_streak(s:str):
    d = {}
    left = 0
    best = 0

    for right,ch in enumerate(s):
        if ch in d:
            if d[ch] >= left:
                left = d[ch] + 1
            else:
                pass
        else:
            pass

        d[ch] = right
        current_len = right - left +1
        if current_len > best:
            best = current_len

    return best

## even
nums = [1, 3, 5]

def even(nums):
    d = []
    for i in nums:
        if i % 2 == 0:
            d.append(i)
    print(len(d))
print("even")
even(nums)

## find targe

def find_target_index(num):
    d = {}
    for idx,val in enumerate(num):
        if val == target:
            return idx
        else:
            pass
    return  -1

print("targe")
find_target_index([10, 20, 30])

def count_occ(num):
    d = {}
    for i in num:
        if i in d:
            d[i]+= 1
        else:
            d[i] = 1
print("count")
count_occ([4, 2, 4, 1, 2, 4])

##First repeating index

def first_repeating_indx(s:str):
    seen = {}
    for idx,ch in enumerate(s):
        print(ch)
        print(seen)
        if ch in seen:
            return (idx)
        else:
            seen[ch] = idx
    return -1

print("first repateing")
print(first_repeating_indx("abca"))

##longest unique lenth
def longest_unique_len(s:str) -> int:
    seen = {}
    left = 0
    best = 0

    for right,ch in enumerate(s):
        if ch in seen:
            if seen[ch] >= left:
                left = seen[ch]+1
            else:
                pass
        else:
            pass
        seen[ch] = right
        curr_len = right - left + 1
        if curr_len > best:
            best = curr_len
        else:
            pass

        return best

print("long")
print(longest_unique_len("abcdbcdecde"))
##Two sum sorted

def two_sum_left_right(nums,target):
    left = 0
    right = len(nums) - 1

    while left < right:
        currSum = nums[left] + nums[right]

        if currSum == target:
            return nums[left],nums[right]
        elif currSum > target:
            right = right - 1
        else:
            left = left + 1
    return [-1,-1]

print("two_sum_left_right")
print(two_sum_left_right([2,3,4,3],6))

##find lrgest

def largest(nums):
    max = nums[0]
    for i in nums:
        if  i > max:
            max = i
    return max

print("max")
print(largest([10,20,30,15]))
