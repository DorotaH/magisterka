N, R = [int(x) for x in input().split()]
if N >= 10:
    print(R)
else:
    print((10 - N) * 100 + R)
