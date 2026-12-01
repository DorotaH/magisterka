A, B, C = list(map(int, input().split()))
if not (A - B) >= C:
    print((C - A + B))
else:
    print((0))
