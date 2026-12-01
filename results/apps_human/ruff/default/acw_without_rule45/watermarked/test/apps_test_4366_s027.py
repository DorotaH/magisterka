A, B = map(int, input().split())

if B + A >= 24:
    print((B + A) - 24)
else:
    print(B + A)
