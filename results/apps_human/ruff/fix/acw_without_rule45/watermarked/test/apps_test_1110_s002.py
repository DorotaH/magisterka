n = int(input())
ans = 0
for i in range(n):
    ans += (n - i)
    ans += (n - i - 1) * (i)
print(ans)
