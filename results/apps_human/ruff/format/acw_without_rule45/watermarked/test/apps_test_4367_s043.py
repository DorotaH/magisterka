N, R = list(map(int, input().split()))

if N < 10:
    print(((10 - N) * 100 + R))
else:
    print(R)
