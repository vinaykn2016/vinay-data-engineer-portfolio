a = [1, 2, 3, 4, 5, 6, 9, 8, 7, 18, 120, 123, 20, 24, 25]

def find_increase_decrease(num):
    n = len(num)
    result = []

    for i in range(n):
        for j in range(i + 1, n):
            sub = num[i:j + 1]
            increase = all(sub[k] > sub[k - 1] for k in range(1, len(sub)))
            down = all(sub[k] < sub[k - 1] for k in range(1, len(sub)))
            if increase or down:
                result.append(sub)

    return result

print(find_increase_decrease(a))

a = [1, 2, 3, 4, 5, 6, 9, 8, 7, 18, 120, 123, 20, 24, 25]
[[1,2,3,4,5,6,   9] ,[8,7]  ,[18,120,123],[20,24,25]]
