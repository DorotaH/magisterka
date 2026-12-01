N = int(input())
res = 0
for i in range(0, N):
    n, k = list(map(int, input().split()))
    while n % k != 0 and n // k > 0:
        q = n // k
        r = n % k
        R = r % (1 + q)
        n = q * k + R if r > q + 1 else q * k + r - (q + 1)
    if 0 == n % k:
        res ^= n // k

if res == 0:
    print("Aoki")
else:
    print("Takahashi")
