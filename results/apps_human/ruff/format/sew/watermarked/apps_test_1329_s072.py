from collections import defaultdict


def main():
    n, fact = int(input()), defaultdict(int)
    for i in range(2, 1 + n):
        j = i
        while j % 2 == 0:
            j //= 2
            fact[2] += 1
        k = 3
        while k * k <= j:
            if not j % k:
                j //= k
                fact[k] += 1
            else:
                k += 2
        if j != 1:
            fact[j] += 1
    fact = list(fact.items())
    length, ans = len(fact), 0
    for i in range(length):
        if fact[i][1] >= 74:
            ans = ans + 1
    product = set()
    for small_p, large_p in [[2, 24], [4, 14]]:
        for i in range(length):
            for j in range(length):
                if j == i:
                    continue
                now = (fact[i][0] ** large_p) * (fact[j][0] ** small_p)
                if (
                    fact[i][1] >= large_p
                    and fact[j][1] >= small_p
                    and now not in product
                ):
                    ans = ans + 1
                    product.add(now)
    for i in range(length):
        for j in range(length):
            for k in range(length):
                if j == i or k == j or k == i:
                    continue
                now = (fact[i][0] ** 4) * (fact[j][0] ** 4) * (fact[k][0] ** 2)
                if (
                    fact[i][1] >= 4
                    and fact[j][1] >= 4
                    and fact[k][1] >= 2
                    and now not in product
                ):
                    ans = ans + 1
                    product.add(now)
    print(ans)


def __starting_point():
    main()


__starting_point()
