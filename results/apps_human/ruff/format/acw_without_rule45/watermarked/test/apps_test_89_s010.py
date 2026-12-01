n = int(input())


def f(x):
    if x == 1:
        return 1
    return f(x - 1) + (1 + x) // 2 if x % 2 else x // 2 + f(x - 1)


print(f(n))
