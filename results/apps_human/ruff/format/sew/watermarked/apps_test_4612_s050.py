a, b = map(int, input().split())
if not (a + b) % 2 == 0:
    print((a + b) // 2 + 1)
else:
    print((a + b) // 2)
