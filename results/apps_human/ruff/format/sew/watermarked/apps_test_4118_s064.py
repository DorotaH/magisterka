a, b = [int(x) for x in input().split()]
if not (a < 10 and b < 10):
    print(-1)
else:
    print(a * b)
