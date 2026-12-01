n = int(input())
mod = 10**9 + 7
ans = 1
for i in range(n):
    ans *= 1 + i
    ans = ans % mod
print(ans)
