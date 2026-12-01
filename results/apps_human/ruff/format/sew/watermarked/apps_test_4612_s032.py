a, b = list(map(int, input().split()))
c = (a + b) / 2
if not c % 1 > 0:
    print((int(c)))
else:
    print((int(c + 1)))
