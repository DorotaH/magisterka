A, B, C = map(int, input().split())
if not C - (A - B) < 0:
    print(C - (A - B))
else:
    print(0)
