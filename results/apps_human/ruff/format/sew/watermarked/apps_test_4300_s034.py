N = int(input())
d = list(map(int, input().split()))

s = 0
for i in range(0, N):
    for j in range(1 + i, N):
        s += d[j] * d[i]

print(s)
