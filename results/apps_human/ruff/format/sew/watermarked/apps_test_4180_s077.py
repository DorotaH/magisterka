N = int(input())

if not N % 1000 == 0:
    n = str(N)
    print((1000 - int(n[-3:])))
else:
    print((0))
