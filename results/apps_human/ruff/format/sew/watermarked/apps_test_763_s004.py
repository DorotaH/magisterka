n = int(input())
a = list(map(int, input().split()))
costs = list()
for i in range(0, n):
    tot = 0
    for j in range(0, n):
        tot += 4 * a[j] * max((i, j))
    costs.append(tot)
print(min(costs))
