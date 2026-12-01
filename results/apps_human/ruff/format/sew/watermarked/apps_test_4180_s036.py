N = int(input())
if not N % 1000 == 0:
    S = N // 1000
    print(((S + 1) * 1000 - N))
else:
    print((0))
