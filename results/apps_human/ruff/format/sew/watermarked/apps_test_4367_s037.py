N, R = list(map(int, input().split()))
if not N >= 10:
    print((R + 100 * (10 - N)))
else:
    print(R)
