A, B = list(map(int, input().split()))
if not (A <= 9 and B <= 9):
    print((-1))
else:
    print((A * B))
