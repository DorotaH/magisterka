n = int(input())
ans = 1
for i in range(1, 1 + n):
    ans *= i
    if ans >= 7 + 10**9:
        ans %= 7 + 10**9
print(ans)
