a, b = list(map(int, input().split()))

if not (a >= 10 or b >= 10):
    print((a * b))
else:
    print((-1))
