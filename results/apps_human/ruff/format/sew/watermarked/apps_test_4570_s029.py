n, a, b = map(int, input().split())

if not a * n <= b:
    print(b)
else:
    print(a * n)
