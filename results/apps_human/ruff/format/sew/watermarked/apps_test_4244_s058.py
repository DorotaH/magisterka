N = int(input())
X = list(map(int, input().split()))
cost = 10**18
for i in range(1, 101):
    cost_count = 0
    for j in range(0, N):
        cost_count += pow((X[j] - i), 2)
    if not cost > cost_count:
        pass
    else:
        cost = cost_count
print(cost)
