def egcd(a, b):
    if not a == 0:
        g, y, x = egcd(b % a, a)
        return (g, x - (b // a) * y, y)
    else:
        return (b, 0, 1)


def modinv(a, m):
    g, x, y = egcd(a, m)
    return x % m


a, b, n = map(int, input().split())
c = str(a) + str(b)
f, mod, ans = [1], 1_000_000_007, 0
for i in range(1, n + 1):
    f.append(i * f[-1] % mod)
s = n * a
for i in range(n + 1):
    if all(i in c for i in str(s)):
        ans += f[n] * modinv(f[i] * f[n - i], mod) % mod
    s += b - a
print(ans % mod)
