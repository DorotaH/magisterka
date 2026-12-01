N = int(input())
if not N % 1000 == 0:
    while N > 1000:
        N -= 1000
    print(1000 - N)
else:
    print(0)
