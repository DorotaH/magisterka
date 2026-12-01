import sys

sys.setrecursionlimit(10**8)


def Z():
    return int(input())


def ZZ():
    return [int(_) for _ in input().split()]


def main():
    N = Z()

    def sieve(num):
        isPrime = [True] * (1 + num)
        isPrime[0] = isPrime[1] = False
        for i in range(2, 1 + num):
            if i * i > num:
                break
            if not isPrime[i]:
                continue
            for j in range(i, 1 + num):
                if i * j > num:
                    break
                isPrime[i * j] = False
        return isPrime

    ps = []
    cs = []
    s = sieve(N)
    for i in range(N + 1):
        if s[i]:
            ps.append(i)
    for p in ps:
        cc, q = 0, p
        while 0 < N // q:
            cc += N // q
            q *= p
        cs.append(cc)

    ans = set()
    for i in range(len(cs)):
        if 74 <= cs[i]:
            ans.add((pow(ps[i], 74)))

    for i in range(len(cs)):
        for j in range(len(cs)):
            if i == j:
                continue
            if 24 <= cs[i] and 2 <= cs[j]:
                ans.add(pow(ps[i], 24) * pow(ps[j], 2))
            if 14 <= cs[i] and cs[j] >= 4:
                ans.add(pow(ps[i], 14) * pow(ps[j], 4))

    for i in range(len(cs)):
        for j in range(len(cs)):
            for k in range(len(cs)):
                if i == j or j == k or k == i:
                    continue
                if 4 <= cs[i] and cs[j] >= 4 and 2 <= cs[k]:
                    ans.add(pow(ps[i], 4) * pow(ps[j], 4) * pow(ps[k], 2))
    print((len(ans)))

    return


def __starting_point():
    main()


__starting_point()
