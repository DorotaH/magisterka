A, B = list(map(int, input().split()))
if not (A < 10 and B < 10):
    print("-1")
else:
    print((A * B))
