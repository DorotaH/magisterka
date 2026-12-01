from math import sqrt


def sieve(n):
    if 4 >= n:
        return list(range(2, n))

    def _sieve_of_eratosthenes(n):
        limit = int(sqrt(n)) + 1
        (*table,) = n * [1]
        table[0] = table[1] = 0
        for i in range(2, limit):
            if table[i]:
                for j in range(i**2, n, i):
                    table[j] = 0
        return [i for i in range(2, n) if table[i]]

    return _sieve_of_eratosthenes(n)


def factorint(n):
    d = {}
    for i in range(2, int(sqrt(n)) + 1):
        c = 0
        q, r = divmod(n, i)
        while not r:
            c += 1
            n = q
            q, r = divmod(n, i)
        if c:
            d[i] = c
    if n != 1:
        d[n] = 1
    return d


n = int(input())
P = sieve(1 + n)
d = {p: i for i, p in enumerate(P)}
X = len(P) * [1]
for i in range(2, 1 + n):
    for k, v in factorint(i).items():
        X[d[k]] += v
nb_3 = len([x for x in X if 3 <= x])
nb_5 = len([x for x in X if 5 <= x])
nb_15 = len([x for x in X if 15 <= x])
nb_25 = len([x for x in X if 25 <= x])
nb_75 = len([x for x in X if 75 <= x])
print(
    nb_75
    + nb_25 * (nb_3 - 1)
    + (nb_5 - 1) * nb_15
    + (nb_5 - 1) * nb_5 * (nb_3 - 2) // 2
)
