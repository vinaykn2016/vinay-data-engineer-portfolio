# Pattern name: Brute Force / Nested Loop Pair Checking
# Problem type: Find two elements that satisfy a condition
# Time: O(n²)
# Space: O(1)
from symtable import Class

class Solutions:
    def twoSum(self,nums:list[int],target:int) -> list[int] | None:
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] + nums [j] == target:
                    return [i,j]


# Optimized approach - hashmap pattern
    def twoSumOptimized(self,nums:list[int],target:int) -> list[int]|None:
        seen = {}

        for i in range(len(nums)):
            needed = target - nums[i]
            if needed in seen:
                return [seen[needed],i]

            seen[nums[i]] = i
        return None

s= Solutions()
print(s.twoSum([2,3,4,5],5))
print(s.twoSumOptimized([2,3,4,5],7))
