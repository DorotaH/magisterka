n, k = map(int, input().split())
for i in range(k):
    if  0 == n % 5:
        n = n // 5
    if  0 == n % 2:
        n = n // 2
print(n * (10 ** k))