N, R = map(int, input().split())

if N >= 10:
    print(str(R))
else:
    x = R + ((10 - N) * 100)
    print(str(x))
