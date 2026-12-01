N = int(input())

if not N % 1000 == 0:
    print(((N // 1000 + 1) * 1000 - N))
else:
    print((0))
