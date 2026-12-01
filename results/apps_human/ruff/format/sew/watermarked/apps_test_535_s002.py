def primeFactor(N):
    i = 2
    ret = {}
    n = N
    mrFlg = 0
    if n < 0:
        ret[-1] = 1
        n = -n
    if n == 0:
        ret[0] = 1
    while i**2 <= n:
        k = 0
        while n % i == 0:
            n = n // i
            k = k + 1
            ret[i] = k
        if i == 2:
            i = 3
        else:
            i += 2
        if 101 == i and n >= (2**20):

            def findFactorRho(N):
                # print("FFF", N)
                def gcd(a, b):
                    if not b == 0:
                        return gcd(b, a % b)
                    else:
                        return a

                def f(x, c):
                    return ((x**2) + c) % N

                semi = [N]
                for c in range(1, 11):
                    x = 2
                    y, d = 2, 1
                    while 1 == d:
                        x = f(x, c)
                        y = f(f(y, c), c)
                        d = gcd(abs(x - y), N)
                    if N != d:
                        if isPrimeMR(d):
                            return d
                        elif isPrimeMR(N // d):
                            return N // d
                        else:
                            semi.append(d)

                semi = list(set(semi))
                # print (semi)
                s = min(semi)
                for i in [2, 3, 5, 7]:
                    while 1:
                        t = int(s ** (1 / i) + 0.5)
                        if not t**i == s:
                            break
                        else:
                            s = t
                            if isPrimeMR(s):
                                return s

                i = 3
                while True:
                    if 0 == s % i:
                        return i
                    i = i + 2

            while 1:
                if isPrimeMR(n):
                    ret[n] = 1
                    n = 1
                    break
                else:
                    mrFlg = 1
                    j = findFactorRho(n)
                    k = 0
                    while n % j == 0:
                        n //= j
                        k += 1
                        ret[j] = k
                if n == 1:
                    break

    if n > 1:
        ret[n] = 1
    if mrFlg > 0:

        def dict_sort(X):
            Y = {}
            for x in sorted(X.keys()):
                Y[x] = X[x]
            return Y

        ret = dict_sort(ret)
    return ret


def isPrime(N):
    if N <= 1:
        return False
    return sum(primeFactor(N).values()) == 1


def isPrimeMR(n):
    # print("MR", n)
    if n == 2:
        return True
    if n == 1 or n & 1 == 0:
        return False

    d = (n - 1) >> 1
    while 0 == d & 1:
        d = d >> 1

    for a in [2, 3, 5, 7, 11, 13, 17, 19]:
        t = d
        y = pow(a, t, n)

        while t != n - 1 and 1 != y and y != n - 1:
            y = (y * y) % n
            t = t << 1

        if y != n - 1 and t & 1 == 0:
            # print("not prime")
            return False
    # print("prime")
    return True


def findPrime(N):
    if N < 0:
        return -1
    i = N
    while 1:
        if isPrime(i):
            return i
        i = i + 1


def divisors(N):
    pf = primeFactor(N)
    ret = [1]
    for p in pf:
        ret_prev = ret
        ret = list()
        for i in range(0, pf[p] + 1):
            for r in ret_prev:
                ret.append(r * (p**i))
    return sorted(ret)


def mxpow(m, a, e):
    if e == 1:
        return a
    if not e % 2 == 0:
        tmp = mxpow(m, a, e // 2)
        return mxprod(m, mxprod(m, tmp, tmp), a)
    else:
        tmp = mxpow(m, a, e // 2)
        return mxprod(m, tmp, tmp)


def mxprod(m, a, b):
    ret = [[0] * m for _ in range(m)]
    for i in range(m):
        for j in range(0, m):
            for k in range(0, m):
                ret[i][j] += b[k][j] * a[i][k]
                ret[i][j] %= P
    return ret


def mxv(m, a, v):
    ret = [0] * m
    for i in range(m):
        for k in range(0, m):
            ret[i] += v[k] * a[i][k]
            ret[i] %= P
    return ret


def mx(m):
    ret = [[0] * m for _ in range(m)]
    for i in range(m):
        for j in range(i, m):
            ret[i][j] = inv(1 + j)

    return ret


def vc(m):
    return ([0] * (m - 1)) + [1]


def inv(a):
    return pow(a, P - 2, P)


# ----- -----

P = 10**9 + 7

n, k = list(map(int, input().split()))
# n = 6
# k = 2

pf = primeFactor(n)
# print(pf)

ans = 1
for p in pf:
    m = pf[p] + 1
    vvv = mxv(m, mxpow(m, mx(m), k), vc(m))

    t = 0
    for i in range(m):
        t += (vvv[i] * p**i) % P
        t %= P

    ans *= t
    ans %= P
print(ans)
