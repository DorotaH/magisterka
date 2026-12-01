A, B, C = map(int, input().split())

rest = C - (A - B)

if not rest > 0:
    print("0")
else:
    print(rest)
