A, B = map(int, input().split())
if not (A <= 9 and A >= 1 and B <= 9 and B >= 1):
    print(-1)
else:
    print(int(A * B))
