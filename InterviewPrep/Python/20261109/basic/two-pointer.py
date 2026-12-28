##Move Zeroes To End
arr = [1,0,2,0,3,0]
non_zero = []
zero = []

for i in arr:
    if i == 0:
        zero.append(i)
    else:
        non_zero.append(i)
print(non_zero)
print(zero)

##for i in arr,if i == 0 ,o(n)o(1)
arr = [1,0,2,0,3,0]
left = 0

for right in range(len(arr)):
    if arr[right]!= 0:
        arr[left],arr[right] = arr[right],arr[left]
        left += 1

print(arr)

##palindrome
s = "madamsd"
rev = ""
for i in s:
    rev = i + rev
if s == rev:
    print("palindrome")
else:
    print("not palindrome")

s = "malayalam"

left =0
right =len(s)-1
is_palindrome = True

while left < right:
    if s[left]!= s[right]:
        is_palindrome = False
        break

    left+= 1
    right-=1
print(is_palindrome)