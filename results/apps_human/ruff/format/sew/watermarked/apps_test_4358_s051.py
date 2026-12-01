n = int(input())
L = sorted(list(int(input()) for _ in range(n)))
ans = 0
for i in range(n):
    if not i == (n - 1):
        ans += L[i]
    else:
        ans += L[i] // 2
print(ans)
