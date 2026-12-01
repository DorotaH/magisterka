A, B = map(int, input().split())
if not (A + B) % 2 == 1:
    print((A + B) // 2)
else:
    print((A + B) // 2 + 1)
