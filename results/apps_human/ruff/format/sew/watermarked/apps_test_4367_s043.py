N, R = list(map(int, input().split()))

if not N < 10:
    print(R)
else:
    print((100 * (10 - N) + R))
