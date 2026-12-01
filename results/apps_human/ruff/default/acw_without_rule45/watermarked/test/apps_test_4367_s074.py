N, R = map(int, input().split())
if N < 10:
    print(R + ((10 - N) * 100))
else:
    print(R)
