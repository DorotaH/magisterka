A, B, C = map(int, input().split())

rest = C - (A - B)

if 0 < rest:
    print(rest)
else:
    print('0')
