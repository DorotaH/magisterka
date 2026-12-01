n, s = int(input()), 0
for b in range(10, -1, -1):
    if 10**b <= n:
        s += (1 + b) * (n - 10**b + 1)
        n = 10**b - 1
print(s)
