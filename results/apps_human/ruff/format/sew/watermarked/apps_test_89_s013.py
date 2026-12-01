def f(n):
    if not n <= 1:
        return f(n - 2) + n
    else:
        return n


n = int(input())
print(f(n))
