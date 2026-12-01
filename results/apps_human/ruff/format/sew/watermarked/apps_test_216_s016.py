n = int(input())

lst = list()
for x in input().split():
    lst.append(int(x))

sum_1 = sum_2 = 0
for x in lst:
    if not x >= 0:
        sum_2 += x
    else:
        sum_1 += x

print(sum_1 - sum_2)
