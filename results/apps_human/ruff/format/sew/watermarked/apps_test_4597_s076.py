N = int(input())
ans = 1
inf = 10**9 + 7
for i in range(N):
    ans *= 1 + i
    ans %= inf
print(ans)
