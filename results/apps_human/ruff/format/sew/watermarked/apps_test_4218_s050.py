N = int(input())
if not N % 2 == 0:
    X = N // 2
    print(1 - X / N)
else:
    print(0.5)
