A, B, C = map(int, input().split())

if not C >= A - B:
    print(0)
else:
    print(C - (A - B))
