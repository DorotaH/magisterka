N = int(input())
X = list(map(int, input().split()))
cost = 10**18
for i in range(1, 101):
    cost_count = sum((X[j] - i) ** 2 for j in range(N))
    if cost_count < cost:
        cost = cost_count
    else:
        pass
print(cost)
