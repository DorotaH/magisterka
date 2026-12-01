N = int(input())
if not N % 2 == 0:
    print((float(1 - (N - 1) / 2 / N)))
else:
    print((float(1 / 2)))
