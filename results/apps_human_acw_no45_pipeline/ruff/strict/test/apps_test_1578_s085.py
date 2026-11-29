N = int(input())
if N % 2 == 0:
    print((N + 1) * (N // 2) - N)
else:
    print((N + 1 - 1) * (N // 2))
