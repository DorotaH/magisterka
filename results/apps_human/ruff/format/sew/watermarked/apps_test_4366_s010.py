A, B = list(map(int, input().split()))
if not A + B < 24:
    print((A + B - 24))
else:
    print((A + B))
