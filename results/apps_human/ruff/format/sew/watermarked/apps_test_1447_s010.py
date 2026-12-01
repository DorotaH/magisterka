n, m = map(int, input().split())
t = n * m
print(1 if 1 == t else ((2 * t) - (m + n)) / (n * (t - 1)))
