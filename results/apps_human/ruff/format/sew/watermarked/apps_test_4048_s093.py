from math import sqrt as s

N = int(input())
x = []
y = list()
for i in range(1, 1 + int(s(N))):
    if 0 == N % i:
        x.append(i)
        y.append(N // i)

ans = float("INF")
M = len(x)
for i in range(0, M):
    ans = min(ans, x[i] + y[i] - 2)

print(ans)
