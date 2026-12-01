MOD = 998244353
k, n = list(map(int, input().split()))

facts = [1]
invs = [1]
pow2 = [1]
for i in range(1, k + n):
    f = i * facts[i - 1] % MOD
    facts.append(f)
    invs.append(pow(f, MOD - 2, MOD))
    pow2.append(2**i % MOD)


def nCk(n, k):
    return (invs[k] * facts[n] * invs[n - k]) % MOD


def nHk(n, k):
    return nCk(k + n - 1, n - 1)


ans = []
for i in range(2, 2 + k):
    p = i // 2
    ans_i = 0
    for q in range(min(1 + p, 1 + n)):
        if k - i + q < 0:
            continue
        if i % 2 > 0:  # odd
            ans_i = ans[-1]
            break
            # ans_iq = pow2[q]*nCk(p, q)*nHk(k-(i-1)+q, n-q)%MOD
        else:  # even
            ans_iq = 0
            if q > 0 and k - i + q > 0:
                ans_iq = (
                    ans_iq
                    + nCk(p - 1, q - 1)
                    * pow2[q - 1]
                    * nHk(k - (i - 1) + (q - 1), n - q)
                ) % MOD
            if q < p:
                ans_iq = (
                    ans_iq + nCk(p - 1, q) * pow2[q] * nHk(k - (i - 1) + q, n - q)
                ) % MOD
            # print(ans_iq)
        ans_i = (ans_iq + ans_i) % MOD
    ans.append(ans_i)

for a in ans[-2::-1] + ans:
    print(a)
