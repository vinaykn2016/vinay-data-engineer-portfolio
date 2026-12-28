# Introduction to hasing
n= [5,4,3,21,4,5,3,59,5,54,6,7,1]
m = [5,4,5,6,7,8,9,1,2,3,4,5]

# method 1:brute force
bres = dict()

for i in m:
    count =0
    for x in n:
        if x == i:
            count+= 1
    bres[i] = count
print(bres)