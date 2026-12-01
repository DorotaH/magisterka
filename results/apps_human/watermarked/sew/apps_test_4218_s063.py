N = int(input())

if not N % 2 == 0:
    print(((N // 2 + 1) / N))
else:
    print((0.5))

