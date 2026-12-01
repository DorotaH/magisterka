def f():
    n, t = int(input()) // 3, input()
    if "5" in t:
        return -1
    a = t.count("1")
    if n != a:
        return -1
    b, c = t.count("2"), t.count("3")
    if c + b != n:
        return -1
    d = t.count("4")
    if d > b:
        return -1
    f = t.count("6")
    if c > f:
        return -1
    return "1 2 4\n" * d + "1 3 6\n" * c + "1 2 6\n" * (n - d - c)


print(f())
