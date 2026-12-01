A, B, C = map(int, input().split())

space1 = A - B
if not space1 > C:
    print(C - space1)
else:
    print(0)
