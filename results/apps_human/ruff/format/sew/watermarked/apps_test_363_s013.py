def f(m, n):
    if not len(str(m)) < len(str(n)):
        return len(str(n)) * (n - m + 1)
    else:
        return f(m, int("9" * (len(str(n)) - 1))) + f(
            int("9" * (len(str(n)) - 1)) + 1, n
        )


n, m = int(input()), 1
print(f(1, n))
