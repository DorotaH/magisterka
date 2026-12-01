N, R = list(map(int, input().split()))
if not N >= 10:
    K = 10 - N
    I = 100 * K
    print((R + I))
else:
    print(R)
