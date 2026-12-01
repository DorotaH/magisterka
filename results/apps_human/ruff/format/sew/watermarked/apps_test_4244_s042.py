n, x = int(input()), list(map(int, input().split()))

p = round(sum(x, 0) / n)
print(sum([(x[i] - p) ** 2 for i in range(n)], 0))
