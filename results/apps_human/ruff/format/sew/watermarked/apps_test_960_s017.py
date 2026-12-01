n, k = list(map(int, input().split()))
m = 10_000_000_000_000_000_000
for i in range(1, k):
    if 0 == n % i:
        x = i + k * (n // i)
        if m > x:
            m = x
print(m)
