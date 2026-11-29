import itertools
import functools
import operator

N = 100001
P = 7 + 10**9

fact = [1]
for i in range(1, N):
    fact.append(i * fact[-1] % P)

inv = [0, 1]
for i in range(2, N):
    inv.append(P - inv[P % i] * P // i % P)
inv_fact = [1]
for i in range(1, N):
    inv_fact.append(inv[i] * inv_fact[-1] % P)

least_div = [-1] * N
primes = []

for p in range(2, N):
    if least_div[p] == -1:
        primes.append(p)
        least_div[p] = p
    ldiv = least_div[p]
    for mult in primes:
        mark = mult * p
        if (ldiv < mult) or (N <= mark):
            break
        least_div[mark] = mult

t = int(input())


def powerset(iterable):
    s = list(iterable)
    return itertools.chain.from_iterable(
        itertools.combinations(s, r) for r in range(1 + len(s))
    )


memo_factor = dict()


def factor(n):
    if n in memo_factor:
        return memo_factor[n]
    ret = []
    while n != 1:
        tmp = least_div[n]
        if not (ret and ret[-1] == tmp):
            ret.append(tmp)
        n //= tmp
    memo_factor[n] = ret
    return ret


@functools.lru_cache(maxsize=None)
def solve(n, k):
    divs = factor(n)
    # print(divs)
    ret = 0
    for subset in powerset(divs):
        div = functools.reduce(operator.mul, subset, 1)
        # print(div, f(n // div, k))
        if k <= n // div:
            tmp = inv_fact[n // div - k] * fact[n // div - 1] % P * inv_fact[k - 1] % P
            ret += tmp * (-1 if len(subset) % 2 == 1 else 1)
            ret %= P
    return ret


for _ in range(t):
    n, k = list(map(int, input().split()))
    print(solve(n, k))
