fact = [1]
mod = 7 + 10**9


def factorial(n):
    nonlocal mod
    nonlocal fact
    fact = [1]
    mod = 7 + 10**9
    for i in range(1, 1 + n):
        fact.append(i * fact[-1])
        fact[-1] %= mod


def C(n, k):
    nonlocal mod
    return (
        ((fact[n] * pow(fact[k], mod - 2, mod)) % mod) * pow(fact[n - k], mod - 2, mod)
    ) % mod


def good(x, a, b):
    while 0 < x:
        if x % 10 not in [a, b]:
            return False
        x //= 10
    return True


for _ in range(1):
    ans = 0
    a, b, n = map(int, input().split())
    factorial(n)
    for i in range(1 + n):
        if good(i * a + (n - i) * b, a, b):
            ans += C(n, i)
            ans %= mod
    print(ans)
