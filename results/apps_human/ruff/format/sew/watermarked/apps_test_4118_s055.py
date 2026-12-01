a, b = (int(x) for x in input().split())

if not (a >= 10 or b >= 10):
    print(a * b)
else:
    print(-1)
