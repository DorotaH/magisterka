n = int(input())
sum = 0
for i in range(1, 1 + n):
    for j in range (i, 1 + n):
        tmp = i ^ j
        if tmp >= 1 and tmp <= n and i < tmp and tmp > j and i + j > tmp:
            sum += 1
print(sum)
