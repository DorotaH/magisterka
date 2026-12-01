n, k = list(map(int, input().split()))

ans = 0
ans += (k - 1) ** (n - 1) * k
print(ans)
