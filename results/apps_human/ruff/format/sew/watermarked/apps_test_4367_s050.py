N, R = map(int, input().split())
if not N < 10:
    print(R)
else:
    print(R + (100 * (10 - N)))
