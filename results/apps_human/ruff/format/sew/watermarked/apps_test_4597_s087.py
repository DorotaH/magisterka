n = int(input())
ans = 1
for i in range(1, n + 1):
    ans *= i
    if ans >= 7 + 10**9:
        ans %= 7 + 10**9
print(ans)
