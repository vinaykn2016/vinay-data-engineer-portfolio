def two_sum(num,target):
    m = {}

    for i in range(len(num)):
        diff = target - num[i]
        if diff in m:
            return [m[diff] , i]
        m[num[i]] = i
print(two_sum([1,2,3,4],3))

def two_sum_values(num,target):
    m= []
    for i in range(len(num)):
        diff = target-num[i]
        if diff in m:
            return [diff,i]
        elif diff in num:
            m.append(diff)

print(two_sum_values([3,4,5,3],9))

###Count how many times each character appears
def cntChar(a):
    cnt = {}
    for ch in a:
        if ch in cnt:
            cnt[ch] +=1
        else:
            cnt[ch]=1
    return cnt

a = 'aaaavvvb'
print(cntChar(a))

a = 'aabbccfeeg'

cnt = {}

for i in a:
    if i in cnt:
        cnt[i] += 1
    else:
        cnt[i] = 1
for i in a:
    if cnt[i] == 1:
        print(i)

###Reverse a String
a='aaabffg'
rev = ""
for i in a:
    rev = i + rev
if a == rev:
    print("palindrome")
else:
    print("non palindrome")

def anagram(s,t):
    if len(s) != len(t):
        return False

    freq = {}

    for i in s:
        freq[i] = freq.get(i,0) +1

    for ch in t:
        if ch not in freq:
            return False
        if freq[ch] < 0:
            return False
        freq[ch]-=1
        return True

print(anagram('silents','listens'))


def anagram_1(s,t):
    if len(s) != len(t):
        return False
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch,0) + 1

    for ch in t:
        if ch not in freq:
            return False

        if freq[ch] < 0:
            return False
        freq[ch]-=1
        return True

print(anagram_1('sas','ass'))


##Nth largest element

a = [10,20,30,5,50]

max = a[0]

for i in a:
    if i >= max:
        max = i
print(max)



