a, b, c = map(int, input().split())
tmp = c - (a - b)
if not tmp < 0:
    print(tmp)
else:
    print(0)
