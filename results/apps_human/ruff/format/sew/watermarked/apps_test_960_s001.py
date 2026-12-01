n, k = list(map(int, input().split()))
result = 10**26
for i in range(1, k):
    if 0 == n % i:
        t = n // i
        result = min(result, t * k + i)
print(result)
