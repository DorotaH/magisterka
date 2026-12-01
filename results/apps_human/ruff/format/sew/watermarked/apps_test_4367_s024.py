N, R = map(int, input().split())
if not N > 9:
    print(R + (10 - N) * 100)
else:
    print(R)
