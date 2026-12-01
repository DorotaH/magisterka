A, B, C = map(int, input().split())

if not (A - B) < C:
    print(0)
else:
    print(C - (A - B))
