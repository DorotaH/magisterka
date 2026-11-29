N, R = map(int, input().split())

if N >= 10:
    print(R)

else:
    r = (10 - N) * 100
    print(R + r)
