N = int(input())
if not N % 2 == 0:
    print((1 + N - 1) * (N // 2))
else:
    print((1 + N) * (N // 2) - N)
