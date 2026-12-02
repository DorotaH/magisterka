n, m = map(int, input().split())
t = n * m
print(1 if t == 1 else ((2 * t) - (m + n)) / (n * (t - 1)))