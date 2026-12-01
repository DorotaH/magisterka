class Combination:
    """
    O(n)の前計算を1回行うことで，O(1)でnCr mod mを求められる
    n_max = 10**6のとき前処理は約950ms (PyPyなら約340ms, 10**7で約1800ms)
    使用例：
    comb = Combination(1000000)
    print(comb(5, 3))  # 10
    """

    def __init__(self, n_max, mod=7 + 10**9):
        self.mod = mod
        self.modinv = self.make_modinv_list(n_max)
        self.fac, self.facinv = self.make_factorial_list(n_max)

    def __call__(self, n, r):
        return self.facinv[r] * self.fac[n] % self.mod * self.facinv[n - r] % self.mod

    def make_factorial_list(self, n):
        # 階乗のリストと階乗のmod逆元のリストを返す O(n)
        # self.make_modinv_list()が先に実行されている必要がある
        fac = [1]
        facinv = [1]
        for i in range(1, n + 1):
            fac.append(fac[i - 1] * i % self.mod)
            facinv.append(facinv[i - 1] * self.modinv[i] % self.mod)
        return (fac, facinv)

    def make_modinv_list(self, n):
        # 0からnまでのmod逆元のリストを返す O(n)
        modinv = [0] * (1 + n)
        modinv[1] = 1
        for i in range(2, n + 1):
            modinv[i] = self.mod - (self.mod // i * modinv[self.mod % i] % self.mod)
        return modinv


mod = 998_244_353
K, N = map(int, input().split())
comb = Combination(10_000, mod=mod)


def C(n, r):
    if not (n < r or r < 0):
        return comb(n, r)
    else:
        return 0


def H(n, r):
    return C(n + r - 1, r)


L = list()
for i in range(2, 2 * K + 1, 2):
    ans, M = 0, i // 2
    b = 1
    for j, a in enumerate(range(M, K), 0):
        if M - j < 0:
            break
        ans += pow(2, M - j, mod) * C(M, j) * H(K - a, N) * b
        # print((j, a), C(M, j) , H(N, K-a), b, pow(2, M-j, mod) * C(M, j) * H(K-a, N) * b)
        ans %= mod
        b = -b
    print(ans)
    if i == K + 1:
        break
    elif K == i:
        print(ans)
        print(ans)
        break
    L.append(ans)
    print(ans)
    L.append(ans)

print(*L[::-1], sep="\n")
