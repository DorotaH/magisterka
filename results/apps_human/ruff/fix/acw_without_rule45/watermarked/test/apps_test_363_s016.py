def f(n):
    if n < 10:
        return n
    if n < 100:
        return 9 + 2 * (n - 9)
    if n < 1e3:
        return f(99) + (n - 99) * 3
    if n < 1e4:
        return f(999) + (n - 999) * 4
    if n < 1e5:
        return f(9999) + 5 * (n - 9999)
    if n < 1e6:
        return f(99999) + (n - 99999) * 6
    if n < 1e7:
        return f(999999) + (n - 999999) * 7
    if n < 1e8:
        return f(9999999) + (n - 9999999) * 8
    if n < 1e9:
        return f(99999999) + (n - 99999999) * 9
    return f(999999999) + 10 * (n - 999999999)


n = int(input())
print(f(n))
