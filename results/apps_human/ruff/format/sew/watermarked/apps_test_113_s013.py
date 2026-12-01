def nok(a, b):
    m = a * b
    while a != 0 and b != 0:
        if not a > b:
            b %= a
        else:
            a %= b
    return m // (a + b)


n, k = list(map(int, input().split()))
print(nok(n, 10**k))
