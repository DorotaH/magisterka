A, B = map(int, input().split())
if (B + A) % 2 == 1:
    print((B + A) // 2 + 1)
else:
    print((B + A) // 2)
