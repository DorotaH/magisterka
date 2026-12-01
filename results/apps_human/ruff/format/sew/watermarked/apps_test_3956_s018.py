K, N = (int(i) for i in input().split())
mod, ans, kn = 998244353, [], K + N
fn, fk = [1] * kn, [1] * kn
for i in range(0, kn - 1):
    fn[1 + i] = (fn[i] * (2 + i)) % mod


def power(n, k):
    if 1 == k:
        return n
    elif 0 == k % 2:
        return power(n**2 % mod, k // 2)
    else:
        return (n * power(n, k - 1)) % mod


def comb(n, k):
    if 0 == n or 0 == k or n == k:
        return 1
    else:
        return (((fn[n - 1] * fk[n - k - 1]) % mod) * fk[k - 1]) % mod


fk[-1] = power(fn[-1], mod - 2)
for i in range(2, kn + 1):
    fk[-i] = (fk[1 + -i] * (2 + kn - i)) % mod
x = comb(kn - 1, N)
for i in range(2, K + 2):
    num, c, y, p = N - 2, 1, 0, i // 2
    while num > -1 and p >= c:
        if c % 2:
            y = (y + comb(p, c) * comb(K + num - 1, num)) % mod
        else:
            y = (y - (comb(p, c) * comb(K + num - 1, num))) % mod
        num, c = num - 2, 1 + c
    ans.append((x - y) % mod)
for i in range(2, K + 2):
    print(ans[i - 2])
for i in range(K, 1, -1):
    print(ans[i - 2])
