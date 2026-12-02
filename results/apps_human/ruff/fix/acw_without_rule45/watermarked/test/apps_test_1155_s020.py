n, m = list(map(int, input().split()))
low = 1000000000000000000000000
for _ in range(n):
    a, b = list(map(int, input().split()))
    low = min(low, (a / b) * m)
print(low)
