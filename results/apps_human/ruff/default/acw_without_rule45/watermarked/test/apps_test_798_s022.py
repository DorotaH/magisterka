a, b, c = map(int, input().split())
if (a + b + c) < max(a, b, c) * 2 or (a + b + c) % 2:
    print("Impossible")
else:
    print((a + b - c) // 2, (b + c - a) // 2, (a + c - b) // 2)
