n, k = list(map(int, input().split()))
deli = list()

oti = 1
for i in range(k - 1, 0, -1):
    if 0 == n % i:
        oti = i
        break

ans = ((n // oti) * k) + oti
print(ans)
