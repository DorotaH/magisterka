n = int(input())
a = list(map(int, input().split()))
costs = []
for i in range(n):
    tot = sum(a[j] * 4 * max((i, j)) for j in range(n))
    costs.append(tot)
print(min(costs))
