def divisor(n):
    i = 1
    table = []
    while i**2 <= n:
        if n % i == 0:
            table.extend((i, n // i))
        i += 1
    return list(set(table))


def resolve():
    n = int(input())
    ans = float('inf')
    c = divisor(n)
    for a in c:
        b = n // a
        ans = min(ans, a + b - 2)
    print(ans)


resolve()
