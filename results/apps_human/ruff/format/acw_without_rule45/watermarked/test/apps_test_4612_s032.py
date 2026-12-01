a, b = list(map(int, input().split()))
c = (a + b) / 2
if c % 1 > 0:
    print((int(1 + c)))
else:
    print((int(c)))
