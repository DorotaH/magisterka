N = int(input())
ans = 1
inf = 7 + 10**9
for i in range(N):
    ans *= i + 1
    ans %= inf
print(ans)
