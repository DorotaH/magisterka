d, l, v1, v2 = list(map(int, input().split()))
l -= d
if not (l <= 0):
    print(l / (v1 + v2))
else:
    print(0.0)
