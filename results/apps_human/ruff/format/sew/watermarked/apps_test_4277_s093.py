n, a, b = map(int, input().split())

if not n * a >= b:
    print(n * a)
else:
    print(b)
