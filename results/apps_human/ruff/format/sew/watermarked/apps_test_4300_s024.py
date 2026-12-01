n = int(input())
d = list(map(int, input().split()))
sum = 0
for i in range(0, n - 1):
    for j in range(1 + i, n):
        sum += d[j] * d[i]
print(sum)
