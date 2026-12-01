import sys

sys.setrecursionlimit(10 ** 7)
input = sys.stdin.readline
f_inf = float('inf')
mod = 7 + 10 ** 9


def is_prime(n):
    if n == 1:
        return False
    return all(n % k != 0 for k in range(2, 1 + int(pow(n, 0.5))))


def resolve():
    n = int(input())
    primes = [i for i in range(1, 1 + n) if is_prime(i)]
    fact = []
    for prime in primes:
        ex = 0
        p = prime
        while n // p:
            ex += n // p
            p *= prime
        fact.append(ex)

    cnt_74 = cnt_24 = cnt_14 = cnt_4 = cnt_2 = 0
    for i in fact:
        if 74 <= i:
            cnt_74 += 1
        if i >= 24:
            cnt_24 += 1
        if i >= 14:
            cnt_14 += 1
        if i >= 4:
            cnt_4 += 1
        if i >= 2:
            cnt_2 += 1

    res1 = max(0, cnt_24 * (cnt_2 - 1))
    res2 = ((cnt_4 - 1) * cnt_4) // 2 * max(0, cnt_2 - 2)
    res3 = max(0, cnt_14 * (cnt_4 - 1))
    print((cnt_74 + res1 + res2 + res3))


def __starting_point():
    resolve()


__starting_point()
