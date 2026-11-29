n, m = map(int, input().split())
t = m * n
print(1 if t == 1 else (t * 2 - (m + n)) / ((t - 1) * n))
