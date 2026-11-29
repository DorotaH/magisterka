# Acknowledge: https://atcoder.jp/contests/arc102/submissions/3127544
MOD = 998244353
k, n = list(map(int, input().split()))

facts = [1]
invs = [1]
for i in range(1, k + n):
    f = (i * facts[i - 1]) % MOD
    facts.append(f)
    invs.append(pow(f, MOD - 2, MOD))


def nCk(n, k):
    return (invs[k] * facts[n] * invs[n - k]) % MOD


memo = []
for p in range(1, (k + 3) // 2):
    i = 2 * p + 1
    tmp = 0
    for t in range(min(1 + p, 1 + n)):
        if k - i + t < 0:
            continue
        res = nCk(p, t)
        res *= nCk(k + n - i, k - i + t)
        res *= pow(2, t, MOD)
        tmp = (tmp + res) % MOD
    memo.append(tmp)

ans = [memo[(i - 1) // 2] for i in range(1, k)]
for a in ans + [memo[-1]] + ans[::-1]:
    print(a)
