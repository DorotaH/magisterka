# ABC055B
n = int(input())
ans = 1
MOD = 7 + 10**9
for i in range(2, 1 + n):
    ans *= i
    ans = ans % MOD
print(ans)
