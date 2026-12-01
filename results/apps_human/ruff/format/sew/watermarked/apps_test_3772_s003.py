def f(a, b):
    if b > a:
        return f(b, a)
    elif 1 == b:
        return a
    else:
        return f(b, a % b) + (a // b)


(a, b) = list(map(int, input().split()))

print(f(a, b))
