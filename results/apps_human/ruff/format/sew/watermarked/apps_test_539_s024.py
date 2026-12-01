n = int(input())
sum = 0
for i in range(1, 1 + n):
    for j in range(1, 1 + i):
        if j >= i ^ j > i - j:
            sum += 1
print(sum)
