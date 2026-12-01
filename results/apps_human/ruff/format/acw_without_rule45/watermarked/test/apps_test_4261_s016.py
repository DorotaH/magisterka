A, B, C = map(int, input().split())
if 0 > C - (A - B):
    print(0)
else:
    print(C - (A - B))
