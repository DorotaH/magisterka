n, k = list(map(int, input().split()))
m = 10_000_000_000_000_000_000
for i in range(1, k):
    if  n % i == 0:
        x=i+k * (n // i)
        m = min(m, x)
print(m)