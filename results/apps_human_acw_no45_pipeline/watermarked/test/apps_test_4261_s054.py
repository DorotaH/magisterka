A, B, C = map(int, input().split())
if 0 < C - (A - B):
    print(C - (A - B))
else:
    print(0)
