import math

N = int(input())
lsa = list(map(int, input().split()))
lcm = lsa[0]
for i in range(1, N):
    lcm = lsa[i] * lcm // math.gcd(lcm, lsa[i])
m = lcm - 1
ans = sum(m % lsa[i] for i in range(N))
print(ans)
