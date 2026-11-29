n = int(input())

lst = [int(x) for x in input().split()]
sum_1 = 0
sum_2 = 0
for x in lst:
    if 0 <= x:
        sum_1 += x
    else:
        sum_2 += x

print(sum_1 - sum_2)
