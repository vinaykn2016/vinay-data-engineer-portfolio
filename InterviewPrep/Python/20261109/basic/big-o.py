"""Understanding Big O
O(1)

Constant time.

Python
arr = [10,20,30]
print(arr[1])

No matter if array has 10 elements or 10 million.

Plain Text
Time = O(1)
O(n)

Linear.

Python
for i in arr:
print(i)

If data doubles, work doubles.

Plain Text
10 items -> 10 operations
100 items -> 100 operations
O(n²)

Nested loops.

Python
for i in arr:
for j in arr:
print(i,j)
Plain Text
10 -> 100
100 -> 10000
1000 -> 1000000

Interviewers hate unnecessary O(n²).

O(log n)

Binary Search.

Python
1,2,3,4,5,6,7,8

Every step cuts data in half.

Plain Text
8 -> 4
4 -> 2
2 -> 1

Very efficient.

Space Complexity

Measures extra memory used.

Example:

O(1) Space
Python
sum = 0
 
for i in arr:
sum += i

Only one variable.

O(n) Space
Python
new_arr = []
 
for i in arr:
new_arr.append(i)

New array grows with input size.

Interview Cheat Sheet
Operation	TimeDictionary Lookup	O(1)
Set Lookup	O(1)
List Append	O(1)
String Traversal	O(n)
List Traversal	O(n)
Sorting	O(n log n)
Nested Loop	O(n²)

Memorize this table.

Let's do the next one interactively."""
