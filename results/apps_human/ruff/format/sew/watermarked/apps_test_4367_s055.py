N, R = map(int, input().split())

if not N >= 10:
    x = R + (100 * (10 - N))
    print(str(x))
else:
    print(str(R))
