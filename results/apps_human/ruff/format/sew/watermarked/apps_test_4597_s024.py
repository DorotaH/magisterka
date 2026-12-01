N = int(input())
MOD = 10**9 + 7
ans = 1
for i in range(N):
    ans = ans * (1 + i) % MOD
print(ans)
