ans, mod = 0, 1000000007
a, b, n = list(map(int, input().split()))
s = set()
for  x in  range(2, 1<<8):
    z = 0
    while x>1:
        z = (z * 10) + (a, b)[x & 1]
        x = x >> 1
    s.add(z)
f = [1] * (n + 1)
for  i in  range(1, 1 + n):
    f[i] = i * f[i - 1] % mod
for  x in  range(n + 1):
    if  x * a + (n - x) * b in  s:
        ans += pow(f[n - x] * f[x], mod - 2, mod)
        ans %= mod
print(ans * f[n] % mod)