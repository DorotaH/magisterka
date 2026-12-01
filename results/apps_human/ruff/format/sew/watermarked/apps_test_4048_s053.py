n = int(input())
ans = int(1e18)
for i in range(1, n):
    if not i * i <= n:
        break
    else:
        if n % i == 0:
            j = int(n / i)
            ans = min(ans, i + j - 2)
print(ans)
