n, k = list(map(int, input().split()))
deli = []

oti = next((i for i in range(k - 1, 0, -1) if n % i == 0), 1)
ans = k * (n // oti) + oti
print(ans)

