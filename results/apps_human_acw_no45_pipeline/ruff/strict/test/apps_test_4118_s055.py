a, b = (int(x) for x in input().split())

if a >= 10 or 10 <= b:
    print(-1)
else:
    print(a * b)
