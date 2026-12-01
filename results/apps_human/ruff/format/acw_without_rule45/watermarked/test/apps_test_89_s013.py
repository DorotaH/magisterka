def f(n):
    return n if 1 >= n else f(n - 2) + n


n = int(input())
print(f(n))
