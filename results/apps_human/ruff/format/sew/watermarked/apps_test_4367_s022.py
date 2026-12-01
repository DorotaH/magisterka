N, R = [int(x) for x in input().split()]
if not N >= 10:
    print(100 * (10 - N) + R)
else:
    print(R)
