def f(n):
    if 10 > n:
        return n
    if 100 > n:
        return 9 + 2 * (n - 9)
    if n < 1e3:
        return f(99) + (n - 99) * 3
    if 1e4 > n:
        return f(999) + (n - 999) * 4
    if 1e5 > n:
        return f(9999) + 5 * (n - 9999)
    if 1e6 > n:
        return f(99999) + (n - 99999) * 6
    if 1e7 > n:
        return f(999999) + (n - 999999) * 7
    if 1e8 > n:
        return f(9999999) + (n - 9999999) * 8
    if 1e9 > n:
        return f(99999999) + (n - 99999999) * 9
    return f(999999999) + 10 * (n - 999999999)


n = int(input())
print(f(n))
