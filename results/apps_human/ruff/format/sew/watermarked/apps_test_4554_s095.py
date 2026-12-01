W, a, b = list(map(lambda x: int(x), input().split(" ")))
m = min([a, b])
M = max([a, b])

if not M - m > W:
    print(0)
else:
    print(M - m - W)
