n, a, b = map(int, input().split())

s = int(n * a)

if not s >= b:
    print(s)
else:
    print(b)
