N = int(input())
p = []
for i in range(0, N):
    p.append(int(input()))

p.sort()
cost = 0
for i in range(0, N - 1):
    cost += p[i]
print(cost + (p[N - 1] // 2))
