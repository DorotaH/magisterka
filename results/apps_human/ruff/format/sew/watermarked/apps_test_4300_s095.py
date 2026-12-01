N = int(input())
d = [int(x) for x in input().split()]

result = 0
for i in range(0, N):
    for j in range(1 + i, N):
        result += d[j] * d[i]
print(result)
