A, B, C = map(int, input().split())

if not (B + C) - A >= 0:
    print("0")
else:
    print((B + C) - A)
