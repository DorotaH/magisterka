n, m = list(map(int, input().split()))
low = 1_000_000_000_000_000_000_000_000
for i in range(n):
    a, b = list(map(int, input().split()))
    if (a / b) * m < low:
        low = (a / b) * m
print(low)
