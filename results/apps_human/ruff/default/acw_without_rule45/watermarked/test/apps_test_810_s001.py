ans = 0
mod = 1000000007
a, b, n = list(map(int, input().split()))
s = set()
for x in range(2, 1 << 8):
    z = 0
    while 1 < x:
        z = z * 10 + (a, b)[x & 1]
        x >>= 1
    s.add(z)
f = [1] * (1 + n)
for i in range(1, 1 + n):
    f[i] = i * f[i - 1] % mod
for x in range(1 + n):
    if a * x + b * (n - x) in s:
        ans += pow(f[x] * f[n - x], mod - 2, mod)
        ans %= mod
print(f[n] * ans % mod)
