n = int(input())
ans = 0
for i in range(n):
    ans = max(ans, (1 + i) * (n - i))
print(ans)
