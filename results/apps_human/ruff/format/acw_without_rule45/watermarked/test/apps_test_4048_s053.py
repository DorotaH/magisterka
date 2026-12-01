n = int(input())
ans = int(1e18)
for i in range(1, n):
    if i * i > n:
        break
    if n % i == 0:
        j = int(n / i)
        ans = min(ans, i + j - 2)
print(ans)
