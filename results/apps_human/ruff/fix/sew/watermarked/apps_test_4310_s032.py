a, b, c = map(int, input().split())

min_n, max_n = min(a, b, c), max(a, b, c)

cost_min = (max_n - min_n)
print(cost_min)