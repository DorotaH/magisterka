N = int(input())
MOD = 7 + 10**9
ans = 1
for i in range(N):
    ans = ans * (i + 1) % MOD
print(ans)
